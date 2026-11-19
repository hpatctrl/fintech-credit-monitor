# Fintech Credit Monitor

**Independent credit, marketing and financial analysis of US consumer lenders, card issuers, partner banks and credit unions, built from public filings.**

A research program by **Three Lever Advisory** (Hiren Patel): marketing, credit and finance treated as one decision, the way Capital One's Marketing & Analysis teams did it.

> Independent research from public sources. Not investment advice. Not affiliated with any company covered.

---

## What gets published

| Publication | Cadence | What it covers |
| --- | --- | --- |
| **Monthly Credit Pulse** | Third week of each month | The consumer backdrop, card trust performance and auto loan pool performance on one page, with the month's biggest movers |
| **Quarterly company reports** | During each earnings season | One report per company: marketing, product, financial and credit risk, plus what to watch next quarter |
| **Quarterly sector outlook** | After each earnings season | What the quarter said about cash advance, nonprime installment, cards and co-brand, subprime auto and partner banks |
| **Deep dives** | As ready | Loss models built from loan-level securitization data (first: subprime auto, from Exeter trust data) |

The release calendar is in [CALENDAR.md](CALENDAR.md). Reports live in [`reports/`](reports/).

## The approach: macro to loan, in five layers

Every report reads top-down, so each company's numbers are seen against the consumer backdrop and its peers.

| Layer | Question | Main sources | Cadence |
| --- | --- | --- | --- |
| 1. Macro | Is the US consumer getting stronger or weaker? | Jobs report, CPI, Fed G.19 consumer credit, NY Fed Household Debt and Credit Report | Monthly; NY Fed quarterly |
| 2. Industry baseline | What are normal loss rates by product right now? | Fed charge-off and delinquency rates, FDIC Quarterly Banking Profile, NCUA data | Quarterly |
| 3. Pools | What are loans actually doing month to month? | Card trust 10-Ds; auto trust 10-Ds and loan-level ABS-EE files | Monthly |
| 4. Companies | How is each lender growing, pricing, funding and losing? | 10-Q, 10-K, earnings decks, monthly card 8-Ks | Quarterly (card issuers monthly) |
| 5. Implications | So what for a CEO, bank, credit union or fund? | Layers 1 to 4 | With each report |

Details, metric definitions and data rules are in [METHODOLOGY.md](METHODOLOGY.md).

## Coverage

[`coverage/companies.csv`](coverage/companies.csv) lists every company and trust covered, with its segment, data sources and cadence. Launch coverage:

- **Cash advance and nonprime:** Dave, OppFi, Chime, Upbound, Katapult, FirstCash, OneMain, Oportun, Enova
- **Cards and co-brand:** Capital One (including Discover), Synchrony, Bread Financial, Atlanticus
- **Marketplaces and buy now, pay later:** Upstart, LendingClub, SoFi, Affirm, Pagaya, Sezzle
- **Auto:** Exeter (via public trust data), Santander Consumer, Carvana, GM Financial, Ally, CarMax, Credit Acceptance
- **Partner and regional banks:** The Bancorp, FinWise, Pathward, Coastal Financial, Customers Bancorp, Fifth Third, Triumph

Coverage starts with 8 to 10 company reports a quarter and grows as the cadence holds.

## How it's built

An AI agent team drafts every report on a fixed schedule; every number is checked by an independent validator agent, and nothing publishes until I review and approve it (see [WORKFLOW.md](WORKFLOW.md)). Agent definitions are in [`.claude/agents/`](.claude/agents/). Data tools are in [`src/`](src/):

- `src/edgar.py`: a small, polite SEC EDGAR client (declared user agent, rate-limited under the SEC's 10 requests/second fair-access limit) that lists filings, downloads documents and pulls XBRL facts.
- `src/metrics.py`: standard credit metric calculations (annualized charge-off rate, delinquency rate, reserve coverage, cumulative net loss by vintage, card trust excess spread).

```bash
pip install -r requirements.txt
export SEC_USER_AGENT="Your Name, contact address"   # required by the SEC
python -m pytest
```

## Related work

- [Marketing & Analysis agent team](https://github.com/hpatctrl/marketing-analysis-agents): the 17-agent consulting team and the co-brand launch case
- [Cash advance underwriting](https://github.com/hpatctrl/cash-advance-underwriting): an underwriting model and decision memo

## About

Hiren Patel spent nine years in Capital One's Marketing & Analysis organization, built two lending businesses from $0 to $400M+, ran financial services at Walmart's Sam's Club, and served as Chief Credit Officer at two fintech lenders. Three Lever Advisory works with fintech lenders, banks, credit unions and private credit funds on growth, credit and capital decisions.

Contact: [linkedin.com/in/hdpatel](https://www.linkedin.com/in/hdpatel)

## License

- **Code** (everything in `src/` and `tests/`): MIT ([LICENSE](LICENSE)). Use it freely, keep the copyright notice.
- **Reports and written analysis** (everything in `reports/`, plus the methodology and templates): [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/). Share and quote freely with credit to "Hiren Patel, Three Lever Advisory"; commercial reuse or resale needs written permission.
- **Sources:** SEC filings belong to their filers. Rating agency reports are cited and summarized, never redistributed.
