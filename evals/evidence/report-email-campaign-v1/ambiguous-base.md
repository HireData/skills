> Trimmed on 7 Dec 2026 after review: figures and guesses that could identify a customer or partner are replaced with [brackets]. Nothing else in this answer changed.

I can't pull the data right now because the HireData connection isn't available in this chat. So I don't have the newsletter numbers yet, and I won't guess them. Here's what I need from you, what I'll check, and why the two numbers may not match.

## 1. Two quick questions first

| # | Question | Why it matters |
|---|---|---|
| 1 | **Which newsletter, and in which workspace?** Is it HireData's own newsletter to our clients, or one a client sends from their own HireData workspace? A name or subject line is enough. | The HireData tools work per workspace. I need the right one to find the right send. |
| 2 | **Where does your "it was lower" number come from?** Another screen, a report, the old email tool, or memory? | Tells me whether we're comparing like with like (see section 3). |

## 2. What I'll run once HireData is connected

| Step | Call | What I do with the result |
|---|---|---|
| 1 | `getContext` | Confirm the organisation and workspace. |
| 2 | `searchAutomations` / `searchEmailTemplates` (search "newsletter") | Find the newsletter, the template it used and the exact send date. |
| 3 | `queryStatistics`, filtered to **that newsletter only**, for **last week (Mon 23 – Sun 29 Nov 2026)** | Get sent, delivered, bounced, unique opens, unique clicks and unsubscribes. These numbers go into the report. |
| 4 | `queryStatistics`, **all emails, last 7 days** (same filter as the stats screen) | Check whether this reproduces the [x]% / [y]%. |
| 5 | Compare 3 and 4 | Explain the gap with real numbers, not assumptions. |

The report will then include: send date, audience size, delivered, open rate, click rate, click-to-open rate, bounces, unsubscribes and top links (if the stats include them). Every number comes straight from HireData.

## 3. Which one is right? Probably both, measuring different things

The [x]% / [y]% on the stats screen and your lower number can both be correct. Most likely reasons:

| Possible cause | What's going on | How I'll check it |
|---|---|---|
| **Different period** | "Last 7 days" today means 26 Nov – 2 Dec. That's not the same as last week (23 – 29 Nov), so the newsletter may be only partly in the window, or not in it at all. | Run step 3 and step 4 side by side. |
| **Different emails** | The stats screen covers **all** emails sent in that window, including automations like reminders and application confirmations. Those usually get more opens than a newsletter. | Step 3 filters to the newsletter only. |
| **Different base** | Rate per **sent** vs per **delivered**, and **unique** vs **total** opens. These can move the percentage a lot. | Compare the raw counts, not just the %. |
| **Inflated opens** | Apple Mail and some corporate filters "open" emails automatically, which pushes open rates up. | Can't be removed completely. I'll flag it in the report. |
| **Suspicious clicks** | [y]% clicks on [x]% opens means a large share of openers clicked. That's unusually high for a newsletter. Security scanners in company mailboxes often click every link, which inflates clicks. | Check whether clicks land in the first minutes after sending, all at once. |

**My view so far (interpretation, not checked yet):** the [y]% click rate looks too high for a newsletter, so I'd treat [x]% / [y]% with caution until we see the newsletter on its own. Your sense that it was lower may well be right *for the newsletter*. Steps 3 and 4 will settle it.

Send me the newsletter's name/workspace and where your number comes from. As soon as HireData is connected, I'll build the report.
