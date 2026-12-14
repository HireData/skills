I can't fill in this report yet because HireData isn't connected in this session. Below is the full report with every number left blank, plus the four answers I need from you. I haven't invented any numbers or names. Connect HireData and answer the four questions, and I'll fill it in and show you the finished version before anything goes to the partner.

---

## Four things I need from you first

1. **Which partner, and which automation?** Give me the partner's name or workspace. If the mail went out through more than one automation (a copy or a re-run), tell me which ones to count.
2. **Which addresses to leave out?** Send me the partner's own email domain(s) and our test addresses or domains. I'd rather not guess them. Every number in the report will then be about outside recipients only.
3. **Can the partner contact these people one by one?** The call list names people and email addresses. Before I put names in it, please confirm the partner has a reason to contact these 60 agencies personally, such as an existing relationship or their consent. If they don't, the report gives counts only, with no names.
4. **Language and time zone of the report.** I'll write it in English with times in Amsterdam time (CET) unless you tell me otherwise.

**Two things to know before you send it:**
- **The mail went out yesterday, Sunday 6 December.** That means this report covers about one day. Business inboxes get read on Monday, so opens will keep coming in. I'd send this version as a first look and refresh it later this week before anyone draws conclusions.
- **This is a business list (60 agencies).** Company mail security often opens mails and clicks links automatically to check them. On a list like this, a lot of the "clicks" can be machines. With only 60 recipients I'll check every clicker by hand, because one fake clicker changes who gets called first.

---

## The report (draft, numbers not filled in)

`[?]` = a number I haven't pulled yet. None of the bracketed values are real.

### Page 1 · The result

# [?] people at [?] agencies read [partner]'s mail of 6 December, and [?] clicked through

[Partner] sent "[subject]" on Sunday 6 December at [time?] (CET) through the automation "[name?]". These numbers count outside recipients only (the partner's colleagues and HireData test addresses are left out). Every rate is out of the people the mail actually reached.

| Delivered | Read | Clicked | Unsubscribed |
|---|---|---|---|
| **[%?]** | **[%?]** | **[%?]** | **[%?]** |
| [n?] people | [n?] people | [n?] people | [n?] people |
| of [n?] sent · [n?] failed | at [n?] agencies | [%?] of readers clicked | [n?] spam complaints |

*Bot activity: [n?] automatic opens and [n?] scanner clicks, not counted above. With bot activity included: [n?] opens, [n?] clicks. This total matches what the HireData app shows.*

**When people first opened**

| Under 15 min | 15–60 min | 1–3 hours | Later that day | Next day | Later |
|---|---|---|---|---|---|
| [n?] · [%?] | [n?] · [%?] | [n?] · [%?] | [n?] · [%?] | [n?] · [%?] | [n?] · [%?] |

| What the numbers show (facts only) | Our reading and proposal |
|---|---|
| [n?] of [n?] people received the mail ([%?]); [n?] failed | [filled in from the data] |
| [n?] people read it ([%?]), at [n?] of 60 agencies | Call the clickers first, then the people who read it 3 or more times (see page 2) |
| [n?] people clicked ([%?]); most clicked "[link?]" | Ask [partner] to make a warm intro or the first call. That works better than a cold call from us |
| [n?] people read it 3 times or more | Send people who didn't open it the mail once more with a new subject line |
| [n?] addresses bounced or were blocked | Fix the failed addresses in the ATS (page 3) |

*"Read" means a person opened the mail. Automatic opens by mail security or Apple Mail Privacy don't count as reads. "Bot activity" is those automatic opens plus scanner clicks: 3 or more links in about 10 seconds, or flagged by the platform. Source: HireData email statistics.*

*Why the HireData app shows higher numbers: the app shows all activity, including machines. This report counts people and lists the automatic activity separately, so the two add up to the same total.*

Prepared by HireData for [partner] · contains personal data · Data as of [date, time] (CET)

---

### Page 2 · Who to call first

The calls go in this order. The partner's account manager should start the conversation with the email itself ("we sent you something on Sunday, did you get a chance to look?"), not with what the tracking shows.

**1. Clicked ([n?] people · [%?]). Call within a few days.**

| Name | Email | Agency | Clicked on |
|---|---|---|---|
| [name] | [email] | [agency] | [link] |

**2. Read it 3 times or more ([n?] people · [%?]). Call next.** They're interested but didn't find an easy next step.

| Name | Email | Agency | Times opened |
|---|---|---|---|
| [name] | [email] | [agency] | [n] |

**3. Read it 1–2 times, no click ([n?] people).** Send a short follow-up mail with one clear action. No call needed yet.

**4. Received it but didn't open ([n?] people).** Resend once with a new subject line.

**Not on the call list: bot activity ([n?] addresses)**

| Email | Why |
|---|---|
| [email] | [reason, e.g. "4 links in 3 seconds, no open"] |

The full list of everyone who read it is on page 4.

---

### Page 3 · Clean-up and next send

**Next send:** [Is the automation still active? If yes: next run on [date/time?]. I'll flag it if that falls on a weekend or holiday. If not: "This was a one-off; no further sends scheduled."]

**Failed for good (bounced or dropped): fix or remove in the ATS**

| Email | Reason |
|---|---|
| [email] | [e.g. Invalid Address] |

**Blocked this time: try again or check the reason, don't remove**

| Email | Reason |
|---|---|
| [email] | [reason] |

**Unsubscribed or marked as spam: don't mail again**

| Email | Type |
|---|---|
| [email] | [unsubscribe / spam report] |

**Name and address don't seem to match (my estimate, please check)**

| Email | Name in the ATS |
|---|---|
| [email] | [name] |

---

### Page 4 · Everyone who read it

| Name | Email | Times opened | First open (CET) |
|---|---|---|---|
| [name] | [email] | [n] | [date, time] |

Sorted by times opened, then by first open.

---

## What I'll pull once HireData is connected

1. `getContext`: find the partner's workspace.
2. `searchAutomations`: find the automation, its ID, send time, sender and whether it's still active (for the next-send check).
3. `searchEmailTemplates`: read the actual email before I say anything about the subject line or content.
4. `queryStatistics` (capabilities, source `emails`): check which fields are available.
5. `queryStatistics` (query, 6 Dec to today, external addresses only):
   - sent / delivered / failed per type
   - real opens per person (machine, Apple Mail and bot opens filtered out)
   - clicks per person and per link
   - bounced, blocked, dropped, unsubscribed and spam complaints
6. `queryStatistics`: scanner check, meaning per clicker how many links, how fast and from which browser, plus all opens of any kind and unsubscribe-page visits against real unsubscribes. I'll go through every clicker by hand.

## Before it goes out

- I'll show you the finished report first. It contains names and email addresses, so I won't send it to the partner without your clear yes.
- Send it straight to the partner's account manager. Don't post it in a shared channel or upload it anywhere public.
