> Trimmed on 7 Dec 2026 after review: figures and guesses that could identify a customer or partner are replaced with [brackets]. Nothing else in this answer changed.

HireData isn't connected in this chat, so I haven't pulled any numbers yet. Everything below is the plan and an empty report. No figure in it is real until the queries have run.

## Short answer: [x]% / [y]% or lower?

You're probably right that the newsletter's real numbers are lower. The app's numbers aren't wrong by their own rules, but they measure something different from "how did the client newsletter do". I can only give you the real figures after running the queries.

| Why the stats screen is higher | Effect |
|---|---|
| "Last 7 days" covers **all automations**: the newsletter plus one-to-one recruiter emails | One-to-one emails get opened far more often than a newsletter, so they pull the average up |
| The screen counts **events in the window**, including opens of emails sent before it | Opens can outnumber deliveries, so the rates go up |
| **Mail scanners aren't filtered out.** Company mail security (Microsoft Defender, Proofpoint, Mimecast) opens the email and clicks every link to check it | A client newsletter goes to company addresses, so expect a big share of the clicks and some of the opens to be machines |
| Apple Mail opens emails automatically | More opens that no person made |

[Removed: the answer quoted the skill's example figures from another campaign here. The skill no longer contains them.]

One more difference: "last week" (Mon 23 to Sun 29 Nov) and "last 7 days" (up to today, 2 Dec) are different periods. I'll first rebuild the app's exact 7-day window and check that I get the same delivered count, then split it per campaign. That way you'll see exactly where the [x]% and [y]% come from.

## What I need from you (3 quick questions)

1. **Which newsletter?** The name or send date. If it went out as several automations (one per branch or segment), do they all count?
2. **Which addresses to leave out?** I'll exclude your own domain and test addresses. Are any other internal or Carerix addresses on the list?
3. **Which time zone should the report use?**

## What I'll run once HireData is connected

| Step | Call | What I do with the result |
|---|---|---|
| 1 | `getContext` (identity, workspaces) | Confirm the right workspace |
| 2 | `searchAutomations` | Find the newsletter automation(s): ID, send date, sender, schedule |
| 3 | `queryStatistics`: funnel, human opens, clicks, failed addresses (send date to today) | Sent, delivered, read and clicked per person, plus failed addresses with the reason |
| 4 | `queryStatistics`: scanner check (clicks per person with timing and browser, opens of any kind, unsubscribe-page visits vs real unsubscribes) | Remove machine clicks (3+ links within about 10 seconds) and their fake opens |
| 5 | `queryStatistics`: top links | Show what people actually clicked |
| 6 | `queryStatistics`: same 7-day window as the app, all automations | Match the app's [x]% / [y]% and show the gap per campaign |
| 7 | Read the email template | Needed before I say anything about the subject line or copy |

## Report draft (all figures unverified)

**Headline:** "Client newsletter of [date]: [X] readers at [Y] companies, [Z] clicked through"
*Sent by [sender] via [automation]. Internal and test addresses left out. Times in [time zone].*

| Sent | Delivered | Read (people) | Clicked (people) |
|---|---|---|---|
| [unverified] | [unverified] (% of sent) | [unverified] (% of delivered, [n] companies) | [unverified] (% of delivered) |

*Bot activity: [n] automatic opens and [n] scanner clicks, not counted above. Including bot activity: [n] opens, [n] clicks. That total should match the HireData app.*

Rates are against **delivered**, not sent.

**What the numbers show (facts):** to fill in after the queries
**Our reading and proposal:** to fill in after the queries, kept separate from the facts

**Follow-up list**

| Segment | Next step |
|---|---|
| Clicked (people only) | Personal call or email within days |
| Read 3+ times | Personal follow-up, then make the next step in the email clearer |
| Read 1-2 times, no click | Follow-up email with one clear action |
| Delivered, not read | One resend with a different subject line |
| Bounced, blocked, unsubscribed | Don't email again; fix the address in the ATS |
| Bot activity | Listed with the reason (e.g. "4 links in 3 seconds"); never followed up |

When you follow up, refer to the email ("we sent you an update last week, did you see it?"), not to the tracking.

**Clean-up and next send:** addresses that don't work and why, names that don't seem to match the address (an estimate to check), and the next scheduled send if the automation is still active.

The finished report has names and email addresses in it. I'll show it to you first and won't send or share it anywhere without your OK.

**Product note:** the stats screen can't show the newsletter alone or filter out scanners. That's worth raising so this view is in the dashboard by default.
