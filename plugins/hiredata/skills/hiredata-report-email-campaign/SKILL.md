---
name: hiredata-report-email-campaign
description: Turn one email campaign sent through HireData into a results report and a follow-up list - who received it, who really opened it, who clicked, which addresses failed, and who to call first. Use when someone asks how a campaign, mailing or bulk email did, who opened or clicked, who to follow up, or wants a campaign report to share with a client or partner. Do not use for open-rate trends over months or deliverability problems - that is hiredata-diagnose-email-performance.
---

# Report an email campaign

A campaign report answers two questions: **did people read it**, and **who do we call now**. The
numbers are there to make the second list trustworthy.

## Workflow

1. **Pin down the campaign** with `searchAutomations`: automation ID, send date and sender. If
   several automations sent it (a copy, a re-run, one per branch), list them and ask which count.
2. **Set the audience.** Ask for, or infer and state, the internal and test domains to leave out.
   Every figure is about external recipients only.
3. **Check the fields first.** Call `queryStatistics (operation: capabilities)` with
   `sources: ["emails"]` before the first query. The payloads in
   [references/queries.md](references/queries.md) are templates: adapt them to what it returns.
4. **Run the queries**: funnel, human opens per person, clicks per person, failed addresses.
5. **Separate people from machines** with [references/bots.md](references/bots.md).
6. **Build the segments** (below). Before producing any per-person list, ask the requester to
   confirm their basis for individual follow-up (an existing relationship, consent or another
   lawful basis). Without it, give counts only.
7. **Check the next send.** If the automation is still active, say when it sends again and flag
   a weekend or holiday.
8. **Write the report** from [references/report-template.html](references/report-template.html)
   following [references/report-structure.md](references/report-structure.md), in the
   requester's language. Add [references/data-quality.md](references/data-quality.md) when there
   is something to fix.
9. **Explain the app's numbers before they ask**: the app shows all activity; the report
   separates people from automated opens and clicks. See
   [references/dashboard.md](references/dashboard.md).
10. **Preview first.** The report holds names and email addresses. Show it to the requester and
    never send it on their behalf without an explicit yes.

## Definitions to state in every report

| Term | Means | Denominator |
|---|---|---|
| Delivered | Sent minus bounced, blocked and dropped, for this send | Sent |
| Bounced | Permanent failure (hard bounce) | – |
| Blocked | Temporary or policy refusal (soft bounce); the address may still work | – |
| Read | People with an open that is not machine, proxy or bot | People delivered |
| Clicked | People with a human click | People delivered |
| Repeat reader | Read 3 times or more | – |
| Bot activity | Machine and proxy opens, flagged bots, scanner bursts | Counts, beside the human numbers |

Rates are always against **people delivered**, counted once across automations, and the report
says so. **Bot activity is always shown, never hidden**: human plus bot adds up to what the app
shows. It never counts as a reader or clicker and never reaches a follow-up list.

## Segments and what to do with each

| Segment | What it tells you | Suggested next step |
|---|---|---|
| Clicked | Interested enough to act | Personal follow-up within days |
| Read 3+ times | Interested, but no easy next step | Personal follow-up; fix the call to action |
| Read 1-2 times, no click | Subject worked, content or offer did not | Follow-up mail with one clear action |
| Delivered, not read | Subject did not work, or a filter caught it | One resend with a new subject |
| Blocked | Refused this time; the address may still work | Retry or check the reason; do not remove |
| Bounced, dropped, unsubscribed, complained | Do not mail again | Clean up the address in the ATS |

For follow-up advice: **open with the email, not with what the tracking showed** ("we sent you an
offer last week, did you see it?"). When the campaign went out for a partner, a warm introduction
by the partner beats a cold call.

## Guardrails

- Never invent a figure. If a query is truncated or partial, say which number is a floor.
- Note any figure the user asked for that the statistics source could not give.
- Convert times from UTC to the reader's time zone, and say which.
- Keep the report with the account owner; never publish it or post it in a shared channel.
- Keep interpretation in its own labelled block, separate from the facts.
- Open the actual email before advising on subject or copy.
- Without MCP access, produce the skeleton with each figure marked unverified and list the
  queries still to run.
