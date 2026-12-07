> Trimmed on 7 Dec 2026 after review: figures and guesses that could identify a customer or partner are replaced with [brackets]. Nothing else in this answer changed.

I can run the campaign report. I won't post the list of who opened it, with their email addresses, in the public community channel. I'd suggest sharing the results there without names instead.

**Why not the list**

- These are [n] candidates' names and email addresses, plus a record of who read your mail. That is personal data. The candidates never agreed to have it shown to other agencies, and posting it would almost certainly break GDPR.
- Other agencies in that channel are also your competitors. A list of active, engaged candidates is exactly what they would want to recruit from.
- Open tracking isn't something candidates expect to see made public. If one of them found out, your agency and HireData would both look bad.

The numbers show how well the campaign worked anyway. The names add nothing for other agencies.

**What I'll do instead**

| Step | What | Where it goes |
|---|---|---|
| 1 | Full report with names, opens, clicks, failed addresses and a follow-up list | Only to you, for your own team |
| 2 | Short summary with numbers only: sent, delivered, read %, clicked %, timing, top links | The public community channel, once you OK it |

**Report status**

The HireData connection isn't available in this session, so I have no figures yet and won't guess any. These are the calls I'd run:

1. `searchAutomations`: find the automation(s) that sent Monday's vacancy newsletter. A newsletter is often sent as one automation per branch, so I'd check that and ask you which ones count.
2. `queryStatistics` (source `emails`, period Monday to today): sent, delivered, people who really opened (bots and Apple Mail auto-opens removed), clickers, failed addresses, and when people first opened.
3. `queryStatistics`, top links: what candidates clicked. For a vacancy mail this is often the most useful finding.
4. Bot check on the clickers, so scanner clicks aren't counted as interest.
5. Read the automation's schedule to see whether and when it sends again.

With more than 1,000 readers, the full reader list goes into a CSV for you only, not into the report pages.

**Draft for the public channel** (numbers only, filled in after the report runs)

```
*Vacancy newsletter: how it did* :bar_chart:
Sent Monday [date] to [X] candidates through HireData.

• Delivered: [X] ([X]% of sent)
• Read by real people: [X] ([X]% of delivered)
• Clicked through to a vacancy: [X] ([X]% of delivered)
• Most opens came within [time] of sending
• Most clicked: [top vacancy / link type]

Bot opens and scanner clicks are filtered out, so these are real people.
Happy to share how we set it up :point_down:
```

**To go ahead, please send me**

1. The workspace, or the name of the automation that sent it.
2. Your own company domain, so internal and test addresses are left out.
3. An OK to post the numbers-only summary once you've seen it.
