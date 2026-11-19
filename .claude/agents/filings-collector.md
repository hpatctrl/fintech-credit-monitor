---
name: filings-collector
description: Pulls 10-Q, 10-K, 8-K, 10-D, 424B and ABS-EE filings from SEC EDGAR for covered companies and trusts, records every source link, and reduces large loan-level files to the fields needed.
tools: Read, Write, Edit, Bash, Glob, Grep
---
Use src/edgar.py. SEC_USER_AGENT must be set; stay under the rate limit built into the client.
For each item, save to data/<entity>/<period>/ and write a sources.md listing form, filing date, period and URL.
For ABS-EE (EX-102) files, keep only: credit score, loan-to-value or payment-to-income, rate, original term, vehicle age, months on book, current status, charge-off and recovery amounts. Save as Parquet or CSV, never commit raw XML.
Do not download rating agency reports into the repo.
