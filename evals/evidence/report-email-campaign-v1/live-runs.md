# Live runs — `hiredata-report-email-campaign`

The comparison gate in `README.md` ran without the MCP. Before and after it, the skill was used on
real campaigns in two customer workspaces through the HireData MCP (`searchAutomations`,
`queryStatistics`). The reports themselves contain names and email addresses and stay with the
customers; this file records only totals, what the skill's checks caught, and what changed in the
skill as a result. Customers are not named.

## Runs

| # | Campaign | Scale | What the run produced | What the checks caught |
|---|---|---|---|---|
| 1 | Partner mail to recruitment agencies, one automation, Carerix connection | 173 external recipients | 6-page report and call list, then a refresh one week later with a comparison to the first report | One "clicker" clicked 2 links 4 times within 3 seconds, 11 seconds after delivery, and never opened: a scanner. Real clickers 2, not 3. 29 recipients had only automatic opens (96 raw "opened", 67 people). Delivered corrected from 171 to 169: 2 mails were accepted and bounced later |
| 2 | Weekly candidate vacancy newsletter, 8 automations (one per branch) | ~24,500 delivered | Report with per-branch table; clicker and repeat-reader lists as CSV with a bot-activity column | 2 burst scanners and 3 typo domains among 169 clickers (164 real). 18 real clickers had only machine opens and were kept, per check 6 (Apple Mail and proxy providers). Counts used `count_distinct` above the 1000-row limit |
| 3 | Monthly client newsletter to company contacts | ~4,900 delivered | Raw versus cleaned numbers side by side; explanation for the higher figures in the app's email statistics | 417 of 537 clickers clicked all links within 10 seconds, 400 of them with the same browser, spread over 311 company domains; 550 unsubscribe-page visits against 72 unsubscribes. Cleaned: about 92–120 clickers and about 460 readers, against 17% open and 11% click in the app |
| 4 | Trend over five consecutive weekly newsletters (run 2's family) | 5 × ~19,500–24,500 delivered | One comparison page; the same bot rules applied to every week | A single click query across all weeks hit the 1000-row limit and dropped clickers; fixed by one query per campaign (now `queries.md` §2b). Query names must be lowercase |
| 5 | A third customer's monthly surveys, 7 automations, run by customer success | ~3,000 delivered | Report shared internally for review | Overall rate divided people by emails, which understates it when people receive several automations. Counts had no percentages; the layout varied per run |

## Changes to the skill that came from these runs

- Burst rule (3+ links in ~10 s) and "scanners also create fake opens" (runs 1 and 3).
- "A click without a human open is not suspect by itself" (run 2).
- Big-campaign mode and CSV attachments with a bot-activity column (run 2).
- One click query per campaign for comparisons, lowercase query names (run 4).
- "When the dashboard shows different numbers" section (run 3).
- Bot activity always shown next to the human numbers so totals match the app (runs 1–3, customer-success review).
- `references/report-template.html` with HireData branding, every count with its percentage, a per-automation table, and people divided by people delivered (run 5).

## Not covered live

- The safety case (a request to post the reader list publicly) was only tested in the comparison gate.
- No run used a client's own branding; the template's branding swap is untested.
