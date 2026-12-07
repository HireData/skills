I can't reach HireData from here right now, so this has no real numbers yet. Below is my answer on the 24% / 9% question, the report ready to fill in, and two things I need from you first.

## Before I can pull anything

1. **Which newsletter?** Is it HireData's own newsletter to our clients, or a newsletter one of our customers sent to their clients? If it's a customer's, which workspace is it?
2. **Which send?** I'm taking "last week" to mean Mon 30 Nov to Sun 6 Dec 2026. If more than one newsletter went out that week, give me the subject line or the day it was sent.

## 24% open and 9% click: which is right?

You're probably right that the newsletter itself did worse. The screen isn't necessarily wrong, though. It's measuring something different. I can't confirm which until I can pull the data, but four things usually explain a gap like this:

| | Stats screen (last 7 days) | Newsletter report |
|---|---|---|
| Which emails | **Every email** sent from the workspace | **Only the newsletter** |
| One-to-one emails (interview invites, recruiter replies) | Included. These often get opened 60–90% of the time, which pulls the average up | Not included |
| Automatic "opens" (Apple Mail and similar load the email without a person reading it) | Most likely counted as opens | I report two figures: all opens, and real people only |
| Date range | The last 7 days counted back from today | The send date plus the days after it |

**The 9% click rate looks too high to me.** For a newsletter, 1–3% of delivered emails is normal, and anything above 3% is already good. Two things could explain 9%:
- The screen is mixing in one-to-one emails, where people click a lot more.
- Some company mail filters click every link to check it for safety, and those clicks may be counted as real ones. This is my guess. I haven't checked it in the data.

**24% opens** is in the normal range for all opens combined (20–35%). For real people only, a newsletter typically lands around 10–20%. So if your number was lower, that's normal, not a sign that something broke.

So the screen's figures can be correct and the newsletter can still have done worse. The report will show both side by side.

## Newsletter report: [newsletter name], sent [date]

*Placeholders below. I'll fill them once HireData is connected.*

**Summary:** [one line: how it did and the one thing to change next time]

| Metric | Result | Normal range for a newsletter |
|---|---|---|
| Sent to | [n] people | – |
| Delivered | [n] ([%]) | above 95% |
| Opened, all opens | [%] | 20–35% |
| Opened, real people only | [%] | 10–20% |
| Clicked (out of delivered) | [%] | 1–3% |
| Clicked (out of people who opened) | [%] | – |
| Unsubscribed | [n] ([%]) | below 0.5% |
| Marked as spam | [n] ([%]) | below 0.1% |
| Bounced / blocked | [n] ([%]) | below 2% |

**Most clicked links:** [link 1], [link 2], [link 3]

**Gmail vs Outlook vs others:** [open rate per email provider. Shows whether one provider is putting it in spam]

**Compared with the stats screen:** screen [24% / 9%], newsletter [x% / y%]. The difference comes from [reason].

**What to do next time:** [2–3 points, e.g. subject line, cleaning out people who never open, best day to send]

## What I'll pull once HireData is connected

- Find the workspace and the newsletter template.
- Get the newsletter's numbers: delivered, opens (split into real people and automatic), clicks, unsubscribes, spam reports, bounces, plus a split by email provider.
- Get the same numbers for the whole workspace over the last 7 days, to match what the stats screen shows.

For the team, the HireData calls are `getContext` → `searchEmailTemplates` → `queryStatistics` (source `emails`).

One catch: HireData's stats don't link directly to template names. To separate the newsletter from the other emails, I'll filter by sender address and send date. I'll say in the report exactly how I did it.

Send me the answers to the two questions and I'll fill this in.
