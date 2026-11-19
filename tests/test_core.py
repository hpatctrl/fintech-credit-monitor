import math
import os
import sys

import pytest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from src import metrics as m
from src.edgar import Edgar, RateLimiter, fact_series, parse_recent_filings


def test_nco_rate_annualizes_quarter():
    # $10M net losses on $400M average receivables in a quarter -> 10% annualized
    assert m.annualized_nco_rate(12, 2, 380, 420) == pytest.approx(0.10)


def test_rates_and_coverage():
    assert m.delinquency_rate(30, 1000) == pytest.approx(0.03)
    assert m.reserve_coverage(120, 1000) == pytest.approx(0.12)
    assert m.months_of_chargeoffs_covered(120, 30) == pytest.approx(12.0)
    assert math.isinf(m.months_of_chargeoffs_covered(120, 0))


def test_risk_adjusted_margin_and_cnl():
    assert m.risk_adjusted_margin(75, 25, 900, 1100) == pytest.approx(0.20)
    assert m.cumulative_net_loss([1, 2, 3], 100) == pytest.approx([0.01, 0.03, 0.06])


def test_card_trust_metrics():
    assert m.monthly_payment_rate(150, 1000) == pytest.approx(0.15)
    assert m.excess_spread(0.22, 0.05, 0.05) == pytest.approx(0.10)


def test_bad_inputs_raise():
    with pytest.raises(ValueError):
        m.annualized_nco_rate(1, 0, 0, 0)
    with pytest.raises(ValueError):
        m.cumulative_net_loss([1], 0)


def test_rate_limiter_spaces_calls():
    t = {"now": 0.0}
    slept = []

    def clock():
        return t["now"]

    def sleep(s):
        slept.append(s)
        t["now"] += s

    lim = RateLimiter(rate=8, clock=clock, sleep=sleep)
    lim.wait()
    lim.wait()
    assert slept == [pytest.approx(0.125)]


def test_user_agent_required(monkeypatch):
    monkeypatch.delenv("SEC_USER_AGENT", raising=False)
    with pytest.raises(ValueError):
        Edgar()


def test_parse_recent_filings_filters_and_sorts():
    data = {"filings": {"recent": {
        "form": ["10-Q", "8-K", "10-K", "10-Q"],
        "filingDate": ["2026-08-05", "2026-08-01", "2026-02-20", "2025-11-04"],
        "reportDate": ["2026-06-30", "", "2025-12-31", "2025-09-30"],
        "accessionNumber": ["0001-26-000003", "0001-26-000002", "0001-26-000001", "0001-25-000009"],
        "primaryDocument": ["q2.htm", "8k.htm", "10k.htm", "q3.htm"],
    }}}
    out = parse_recent_filings(data, 123, ("10-Q", "10-K"), since="2026-01-01")
    assert [f.form for f in out] == ["10-Q", "10-K"]
    assert out[0].url == "https://www.sec.gov/Archives/edgar/data/123/000126000003/q2.htm"


def test_fact_series_keeps_latest_restatement():
    facts = {"facts": {"us-gaap": {"Receivables": {"units": {"USD": [
        {"end": "2026-06-30", "val": 100, "form": "10-Q", "filed": "2026-08-01"},
        {"end": "2026-06-30", "val": 101, "form": "10-Q", "filed": "2026-11-01"},
        {"end": "2026-03-31", "val": 90, "form": "10-Q", "filed": "2026-05-01"},
        {"end": "2026-03-31", "val": 1, "form": "8-K", "filed": "2026-05-02"},
    ]}}}}}
    s = fact_series(facts, "Receivables")
    assert [r["val"] for r in s] == [90, 101]
    assert fact_series(facts, "Missing") == []
