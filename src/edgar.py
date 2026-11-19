"""A small, polite SEC EDGAR client for the Fintech Credit Monitor.

Fair access: the SEC asks every automated client to declare who it is in the
User-Agent header and to stay under 10 requests per second. This client reads
the user agent from the SEC_USER_AGENT environment variable and throttles
itself to 8 requests per second.

Endpoints used (all public):
  https://www.sec.gov/files/company_tickers.json          ticker -> CIK
  https://data.sec.gov/submissions/CIK##########.json      filing index
  https://data.sec.gov/api/xbrl/companyfacts/CIK##########.json   XBRL facts
  https://www.sec.gov/Archives/edgar/data/<cik>/<accession>/<file> documents
"""
from __future__ import annotations

import os
import threading
import time
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable

import requests

MAX_REQUESTS_PER_SECOND = 8  # below the SEC's 10/second limit
TICKERS_URL = "https://www.sec.gov/files/company_tickers.json"
SUBMISSIONS_URL = "https://data.sec.gov/submissions/CIK{cik:010d}.json"
FACTS_URL = "https://data.sec.gov/api/xbrl/companyfacts/CIK{cik:010d}.json"
ARCHIVE_URL = "https://www.sec.gov/Archives/edgar/data/{cik}/{accession}/{document}"


class RateLimiter:
    """Allow at most `rate` calls per second across threads."""

    def __init__(self, rate: float = MAX_REQUESTS_PER_SECOND, clock=time.monotonic, sleep=time.sleep):
        self.min_interval = 1.0 / rate
        self._clock = clock
        self._sleep = sleep
        self._last = None
        self._lock = threading.Lock()

    def wait(self) -> None:
        with self._lock:
            now = self._clock()
            if self._last is not None:
                gap = now - self._last
                if gap < self.min_interval:
                    self._sleep(self.min_interval - gap)
                    now = self._clock()
            self._last = now


@dataclass
class Filing:
    form: str
    filing_date: str
    report_date: str
    accession: str
    primary_document: str
    cik: int

    @property
    def url(self) -> str:
        return ARCHIVE_URL.format(
            cik=self.cik, accession=self.accession.replace("-", ""), document=self.primary_document
        )


class Edgar:
    def __init__(self, user_agent: str | None = None, session: requests.Session | None = None,
                 limiter: RateLimiter | None = None):
        ua = user_agent or os.environ.get("SEC_USER_AGENT")
        if not ua:
            raise ValueError(
                "Set SEC_USER_AGENT to 'Your Name, contact address' as the SEC's fair-access policy requires."
            )
        self.session = session or requests.Session()
        self.session.headers.update({"User-Agent": ua, "Accept-Encoding": "gzip, deflate"})
        self.limiter = limiter or RateLimiter()
        self._tickers: dict[str, int] | None = None

    def _get(self, url: str, **kw) -> requests.Response:
        self.limiter.wait()
        resp = self.session.get(url, timeout=60, **kw)
        resp.raise_for_status()
        return resp

    # --- lookups -----------------------------------------------------------
    def cik_for_ticker(self, ticker: str) -> int:
        if self._tickers is None:
            data = self._get(TICKERS_URL).json()
            self._tickers = {row["ticker"].upper(): int(row["cik_str"]) for row in data.values()}
        try:
            return self._tickers[ticker.upper()]
        except KeyError as exc:
            raise KeyError(f"No CIK found for ticker {ticker!r}") from exc

    def filings(self, cik: int, forms: Iterable[str] = ("10-Q", "10-K"), since: str | None = None) -> list[Filing]:
        """Recent filings of the given form types, newest first."""
        data = self._get(SUBMISSIONS_URL.format(cik=cik)).json()
        return parse_recent_filings(data, cik, forms, since)

    def company_facts(self, cik: int) -> dict:
        return self._get(FACTS_URL.format(cik=cik)).json()

    def download(self, filing: Filing, dest: Path, document: str | None = None) -> Path:
        """Stream a filing document (for example an ABS-EE EX-102 XML) to disk."""
        url = filing.url if document is None else ARCHIVE_URL.format(
            cik=filing.cik, accession=filing.accession.replace("-", ""), document=document)
        dest = Path(dest)
        dest.parent.mkdir(parents=True, exist_ok=True)
        with self._get(url, stream=True) as resp, open(dest, "wb") as fh:
            for chunk in resp.iter_content(chunk_size=1 << 20):
                fh.write(chunk)
        return dest


def parse_recent_filings(data: dict, cik: int, forms: Iterable[str], since: str | None = None) -> list[Filing]:
    recent = data.get("filings", {}).get("recent", {})
    wanted = {f.upper() for f in forms}
    out = []
    for i, form in enumerate(recent.get("form", [])):
        if form.upper() not in wanted:
            continue
        filed = recent["filingDate"][i]
        if since and filed < since:
            continue
        out.append(Filing(
            form=form,
            filing_date=filed,
            report_date=recent.get("reportDate", [""] * (i + 1))[i],
            accession=recent["accessionNumber"][i],
            primary_document=recent["primaryDocument"][i],
            cik=cik,
        ))
    return sorted(out, key=lambda f: f.filing_date, reverse=True)


def fact_series(facts: dict, concept: str, unit: str = "USD", taxonomy: str = "us-gaap",
                forms: Iterable[str] = ("10-Q", "10-K")) -> list[dict]:
    """One XBRL concept as a de-duplicated list of {end, val, form, fy, fp}, oldest first."""
    try:
        rows = facts["facts"][taxonomy][concept]["units"][unit]
    except KeyError:
        return []
    wanted = set(forms)
    seen: dict[tuple, dict] = {}
    for r in rows:
        if r.get("form") not in wanted:
            continue
        key = (r.get("start"), r["end"])
        # keep the latest filing for each period (restatements win)
        if key not in seen or r.get("filed", "") > seen[key].get("filed", ""):
            seen[key] = r
    return sorted(seen.values(), key=lambda r: (r["end"], r.get("start") or ""))
