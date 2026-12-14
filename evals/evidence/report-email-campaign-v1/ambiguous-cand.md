# Client newsletter report: draft (no real numbers yet)

I can't connect to HireData from here, so this report has no real numbers in it yet. Below you'll find three quick questions, a short answer on the 24% / 9%, and the report layout with every number left blank.

---

## 1. Three things I need from you

1. **Which newsletter?** Tell me the workspace (whose newsletter: one of our customers' or HireData's own) and the automation name if you know it. I'm reading "last week" as **Mon 30 Nov – Sun 6 Dec 2026**. If it went out through more than one automation (a copy, a re-run, or one per branch), I'll list them and you pick which ones count.
2. **Who should I leave out?** I only count external recipients. Tell me the sender's own email domain and any test addresses to leave out.
3. **Can I name people?** The report can include a call list (who clicked, who read it 3+ times). Please confirm you have a basis for following up with these contacts one by one, such as an existing client relationship or consent. If you don't, the report shows counts only.

---

## 2. 24% open / 9% click, or lower: which is right?

**Short answer:** neither number is wrong. They measure different things, so I can't tell you the newsletter's real rate until the data is pulled.

The **email stats screen** ("last 7 days") shows **all activity**, unfiltered:

- **All automations, not just the newsletter.** That includes one-to-one recruiter emails, which get opened far more often and push the average up.
- **Everything that happened in those 7 days**, including opens and clicks on emails sent earlier. So it doesn't line up with last week's newsletter.
- **Every open and click, including machines.** Mail security tools like Microsoft Defender, Proofpoint and Mimecast open emails and click links to check them, often before a person sees the email. On a list of client contacts at companies, this can be a big share, especially of clicks.

**The report** counts **real people, for this one newsletter only**, and lists machine activity separately. Real people plus machine activity adds up to what the app shows.

So your feeling that it was lower is plausible. On business lists, the cleaned-up click rate often turns out to be a small part of the raw one. A 9% click rate on a client list is worth checking for these security scanners. I won't give you a real figure until the queries have run.

**How I'll check it:** I'll rebuild the app's 7-day window (same dates in UTC, all automations) and make sure the "delivered" count matches the app. Then I'll split out the newsletter and remove machine activity. I'll tell you what matched and what didn't. I won't claim to know exactly how the app calculates its rate unless I can reproduce it.

---

## 3. HireData calls I'd make (in order)

1. `getContext` (identity, workspaces): find the right workspace.
2. `searchAutomations`: find the client newsletter sent 30 Nov – 6 Dec, with its automation ID, send date, sender and any copies or re-runs. Also check whether it's still active and when it sends next.
3. `searchEmailTemplates`: open the actual email (subject, links) before giving any advice on the copy.
4. `queryStatistics` (operation: capabilities, sources: emails): confirm the field names before the first query.
5. `queryStatistics` (query), period from the send date to today (7 Dec), filtered on the automation ID, with internal and test domains left out:
   - **funnel:** sent, delivered, people, organisations
   - **human opens per person:** machine, Apple Mail proxy and bot opens removed
   - **clicks per person per link**
   - **failed addresses:** bounced, blocked, dropped, spam report, unsubscribed
   - **top links:** what people actually clicked
6. `queryStatistics`: **scanner check** (how fast and how many links each "clicker" clicked, their opens of any kind, unsubscribe-page visits vs real unsubscribes). This is a must for a list of client contacts.
7. `queryStatistics`: **the app's 7-day window**, all automations and unfiltered, to reconcile with the 24% / 9%.
8. `searchAutomationTriggers`: the next scheduled send, flagged if it falls on a weekend or holiday.

---

## 4. Report layout (every figure below is a placeholder, unverified)

### Page 1: The result

**Headline:** The client newsletter of [send date]: [readers] people read it at [organisations] companies, [clickers] clicked through

**Context:** Sent by [sender] on [date, time, time zone] through automation [name] (ID [id]). External recipients only; [internal / test domains] left out. All rates are of people delivered.

| Delivered | Read | Clicked | Unsubscribed |
|---|---|---|---|
| **[x]%** | **[x]%** | **[x]%** | **[x]%** |
| [n] people | [n] people | [n] people | [n] people |
| of [n] sent · [n] failed | at [n] organisations | [x]% of readers clicked | [n] spam complaints |

*Bot activity: [n] automatic opens and [n] scanner clicks, not counted above. Including bot activity: [n] opens, [n] clicks (matches the HireData app).*

**When people first opened** (if one automation sent it; if several did, this becomes a table per automation)

| Under 15 min | 15–60 min | 1–3 hours | Later that day | Next day | Later |
|---|---|---|---|---|---|
| [n] · [x]% | [n] · [x]% | [n] · [x]% | [n] · [x]% | [n] · [x]% | [n] · [x]% |

**What the numbers show** (facts only)
- [fact with number and %]
- [fact with number and %]
- [fact with number and %]

**Our reading and proposal** (interpretation, kept separate)
- [interpretation / next step]
- [interpretation / next step]

*Footnote: "Read" = people with an open that isn't from a machine, proxy or bot. "Clicked" = people with a human click. "Bot activity" = machine and proxy opens, flagged bots and scanner bursts (3+ links within about 10 seconds). Rates are against people delivered, each person counted once. Source: HireData email statistics.*

### Page 2: Follow-up list (only after you confirm question 3)

- **Clicked** ([n] people · [x]%): name, email, which link
- **Read 3 times or more** ([n] people · [x]%): name, email, how often
- **Bot activity** ([n] recipients): email and why (for example "4 links in 3 seconds")

| Group | Next step |
|---|---|
| Clicked | Personal follow-up within days |
| Read 3+ times | Personal follow-up, and fix the call to action |
| Read 1–2 times, no click | Follow-up email with one clear action |
| Delivered, not read | One resend with a new subject |

Tip for the calls: open with the email, not with the tracking ("we sent you our newsletter last week, did you see it?").

### Page 3: Clean-up and next send

- **Next scheduled send:** [date, time] [weekend / holiday flag]
- **Failed for good (bounced, dropped):** email and reason, to fix or exclude in the ATS
- **Blocked this time (retry or check):** email and reason. The address may still work, so don't remove it.
- **Name and address don't seem to match:** email and ATS name, an estimate to check

### Page 4 onwards: All readers

Name, email, times opened, first open (local time).

*Footer on every page: Prepared by HireData for [client] · contains personal data | Data as of [date, time] ([time zone]) · source: HireData email statistics*

---

## Before it goes anywhere

- The finished report will hold **names and email addresses**. I'll show it to you first and won't send it to anyone without your explicit yes. Keep it with the account owner and don't put it in a shared Slack channel or the Library.
- Which time zone should I use, yours or the client's? The data comes in UTC and I'll convert it.
- Final format: HireData-branded A4 PDF.
