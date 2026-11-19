# Methodology

How the Fintech Credit Monitor collects data, measures credit, and turns numbers into a point of view. The goal is a reader who can check every number back to a public filing.

## 1. The five layers

| Layer | Question | What we measure | Sources |
| --- | --- | --- | --- |
| 1. Macro | Is the US consumer getting stronger or weaker? | Unemployment, real wage growth, inflation, revolving and non-revolving credit growth, delinquency transition rates | BLS jobs report and CPI; Fed G.19; NY Fed Household Debt and Credit Report |
| 2. Industry baseline | What is a normal loss rate by product right now? | Bank charge-off and delinquency rates for cards, auto and other consumer loans; credit union delinquency | Federal Reserve charge-off and delinquency rates; FDIC Quarterly Banking Profile; FFIEC call reports; NCUA 5300 data |
| 3. Pools | What are loans doing month to month? | Card trusts: charge-offs, 30+/60+/90+ delinquency, monthly payment rate, portfolio yield, excess spread. Auto trusts: delinquency, net loss, cumulative net loss by deal, recovery rate, and loan-level loss by credit score, loan-to-value and term | 10-D distribution reports; ABS-EE asset-level files (auto) |
| 4. Companies | How is each lender growing, pricing, funding and losing? | Originations, receivables, revenue yield, funding cost, risk-adjusted margin, charge-offs, delinquency, reserve coverage, origination-year credit-quality tables, capital and liquidity | 10-Q, 10-K, earnings decks and supplements, monthly card 8-Ks, call reports for bank subsidiaries |
| 5. Implications | So what? | Three specific signals to watch, and the decision each one informs for a CEO, bank, credit union or fund | Layers 1 to 4 |

Layer 5 is the point. Every report ends with what a decision-maker should watch or do, not just what happened.

## 2. Metric definitions

Use these exact definitions in every report so numbers compare across companies and quarters. When a company defines a metric differently, use its number, label it with the company's definition, and say how it differs.

| Metric | Definition |
| --- | --- |
| Net charge-off rate (annualized) | (Gross charge-offs − recoveries) in the period ÷ average receivables in the period × (12 ÷ months in period) |
| 30+ day delinquency rate | Balances 30 or more days past due ÷ period-end receivables |
| Reserve coverage | Allowance for credit losses ÷ period-end receivables; also shown as months of current charge-offs covered |
| Risk-adjusted margin | (Revenue yield − net charge-off rate) on average receivables, annualized |
| Cumulative net loss (CNL) | Cumulative (charge-offs − recoveries) since deal close ÷ original pool balance, tracked by months since close |
| Monthly payment rate (cards) | Principal and finance-charge collections in the month ÷ beginning-of-month receivables |
| Excess spread (cards) | Portfolio yield − charge-off rate − investor coupon − servicing fee, annualized |
| Vintage loss | Cumulative net loss for loans originated in the same period, by months on book |

## 3. Data rules

1. **Primary sources first.** Numbers come from the filing itself (10-Q, 10-K, 10-D, ABS-EE, call report), not from news coverage. Every table cites the filing and its date.
2. **Fair access to SEC data.** All EDGAR requests carry a declared user agent and stay under 10 requests per second, per the SEC's fair-access policy.
3. **Loan-level files are reduced, not republished in full.** ABS-EE files run 100 to 200+ MB a month per trust. We keep the fields needed for analysis and publish summaries and model results, with the code to reproduce them.
4. **Rating agency reports are cited, never redistributed.** KBRA, S&P, Moody's, Fitch and Morningstar DBRS content is summarized in our own words with a link.
5. **Estimates are labeled.** Anything not directly disclosed (for example, a loss rate backed out of a provision) is marked "estimate" with the method in a footnote.
6. **No non-public information.** Nothing from consulting clients, former employers or private conversations appears in these reports.

## 4. Quality control

1. A collection agent pulls the filings and records each source link.
2. An analysis agent calculates the metrics using `src/metrics.py`.
3. An independent validator agent re-derives every number from the source and flags differences over 0.05 percentage points.
4. I review the narrative, the implications and every flagged number before publishing.
5. Corrections are made in a new commit with a dated note at the bottom of the report.

## 5. Tone and independence

Reports describe trends and evidence; they don't predict stock prices or make buy/sell calls. Coverage of a company is not an endorsement or a criticism of its management. Companies are welcome to send corrections, which are noted when made.
