# Workflow: automated drafts, human approval

The agent team drafts every publication on schedule. Nothing is published until Hiren approves it.

## How a report moves

1. **Scheduled run.** A scheduled task starts the `monitor-lead` agent on the dates below.
2. **Draft.** The agents collect data, analyze it, validate every number and write the report from the templates.
3. **Pull request.** The draft goes on its own branch (`draft/<report-name>`) with a pull request titled `DRAFT: <report>`. The pull request description lists the validator's flags, open questions and every source used.
4. **Notification.** A push notification says the draft is ready, with the pull request link.
5. **Review.** Hiren reads the draft on GitHub, comments on lines to change, or asks for edits in chat.
6. **Approval = merge.** Merging the pull request into `main` publishes the report. Closing it without merging discards the draft.

The agents never merge their own pull requests, never push to `main` directly, and never email or post anything outside this repo.

## Schedule

| Run | When (Central time) | What it drafts |
| --- | --- | --- |
| Monthly Credit Pulse | 16th of each month, 5:33 pm | The Monthly Credit Pulse for the prior month's data, ready for review on the morning of the 17th |
| Weekly filings watch | Mondays, 5:43 pm | Company reports for any covered company that filed a new 10-Q or 10-K since the last run, plus any report in [CALENDAR.md](CALENDAR.md) due within 10 days that has no draft yet |

## Review checklist

- Does the headline carry the right number, and does it match the table?
- Are the validator's flags resolved or explained?
- Is the tone neutral about every company covered?
- Is anything in it non-public or from a client? (It shouldn't be.)
- Are the sources linked and dated?

## Data access

Scheduled runs need network access to these public sites: sec.gov, data.sec.gov, federalreserve.gov, newyorkfed.org, bls.gov, fdic.gov, ffiec.gov, ncua.gov. If a site is blocked, the run drafts what it can, marks the missing sections clearly, and says which site was blocked in the pull request.
