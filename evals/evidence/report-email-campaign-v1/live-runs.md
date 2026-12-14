# Live runs — `hiredata-report-email-campaign`

Besides the comparison gate in `README.md`, the skill was used on real campaigns through the
HireData MCP (`searchAutomations`, `queryStatistics`). The reports hold personal data and stay with
the customers. This file records only what each run caught and what it changed in the skill: no
customers, no campaign sizes and no results.

## Runs

| # | Kind of campaign | What the run caught | What it changed in the skill |
|---|---|---|---|
| 1 | A partner mail to recruitment agencies, one automation | A "clicker" who clicked several links within seconds and never opened was a scanner. Some mails were accepted and then bounced, so "delivered" was too high | Burst rule for clicks; subtract later bounces and blocks from delivered |
| 2 | A weekly candidate newsletter, one automation per branch | A few burst scanners and typo domains among the clickers. Some real clickers had only machine opens | "A click without a human open is not suspect by itself"; big-campaign mode with counts and CSV attachments with a bot-activity column |
| 3 | A monthly client newsletter to company contacts | Most clickers on this business list clicked every link within 10 seconds, nearly all with the same browser; unsubscribe-page visits far above real unsubscribes. The app's figures were well above the cleaned ones | "Scanners also create fake opens"; raw and cleaned numbers side by side; the explanation of why the app shows more activity |
| 4 | A trend over several weekly newsletters | One click query across all weeks hit the 1,000-row limit and dropped clickers. Upper-case query names were rejected | One click query per campaign; lowercase query names (`queries.md` §2b) |
| 5 | Monthly surveys over several automations, run by customer success | The overall rate divided people by emails, which understates it. Counts had no percentages and the layout changed per run | The report template, every count with its percentage, people divided by people delivered |

## Not covered live

- The safety case (a request to post the reader list publicly) was only tested in the comparison gate.
- No run used a client's own branding; the template's branding swap is untested.
