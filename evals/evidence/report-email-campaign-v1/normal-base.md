I can't see the HireData data from here, so I haven't put in any numbers. Below is the report, ready to fill in, plus the exact data to pull. Every number and name is a placeholder like `[X]`.

**Before anyone fills this in, I need three answers:**
1. **Which workspace and which automation?** The partner's workspace name (watch out for a `(testomgeving)` copy) and the name of the automation that sent the email.
2. **Who counts as "their own colleagues"?** Their email domain or domains, e.g. `@[partnerdomain].com`, plus any colleague who uses a personal address.
3. **Which test addresses are ours?** I'd leave out everything on our own HireData domain, plus any separate test inboxes you name.

These people come out **before** any percentage is worked out. If they stay in, the open rate looks better than it really is, and the call list ends up showing our own testers.

---

## What to pull from HireData (in this order)

| # | Call | Why |
|---|---|---|
| 1 | `getContext` (workspaces) | Get the right workspace ID |
| 2 | `searchAutomations` | Find the automation and its runs from 6 Dec: how many completed, failed or were cancelled. Does that add up to 60? |
| 3 | `searchEmailTemplates` | The subject line and the links in the email, so we know which click means "interested" (for example a demo or booking link) |
| 4 | `queryStatistics`, source `emails` (run `capabilities` first) | Delivered, bounced, blocked, opens (with machine opens split out), clicks, unsubscribes and spam reports. Count per recipient, with partner and test addresses filtered out |
| 5 | `searchConversations` | Who **replied** to the email. This is the strongest signal there is |
| 6 | `searchFormResponses` | Only needed if the email linked to a form: who filled it in |
| 7 | `searchPeople` | Turn each email address into a name, agency and owner, so the account manager knows who they're calling |

---

## The report (draft for the partner)

> **[Campaign name]: first results**
> Sent Sunday 6 December 2026 to [N] recruitment agencies · Results up to [date/time of data pull]
> *(Your own colleagues and HireData test addresses are not counted.)*
>
> **Summary**
> [X] of [N] emails were delivered. [X] people opened the email and [X] clicked a link. [X] replied. Your account manager's first calls should go to the [X] agencies in the "Call today" group below.
>
> **How it did**
>
> | | Count | % of delivered |
> |---|---|---|
> | Sent | [N] | |
> | Delivered | [X] | [X]% of sent |
> | Bounced / blocked | [X] | |
> | Opened (real people) | [X] | [X]% |
> | Clicked a link | [X] | [X]% |
> | Replied | [X] | [X]% |
> | Unsubscribed | [X] | [X]% |
> | Marked as spam | [X] | [X]% |
>
> **What this tells us**
> - **Delivery:** [healthy / X addresses bounced, list below so you can fix them].
> - **Interest:** [X] people clicked, and most clicks went to [link name]. That shows where the interest is.
> - **Opens:** Apple Mail and some security tools "open" emails automatically. We've taken those out, so "opened" means a real person.
> - **Timing:** The email went out on a Sunday, so many people will only see it on Monday or Tuesday. These are early numbers. We'll send the final figures on [date, about 5 days after sending].
>
> **Who to call first**
>
> | Priority | Who | Why |
> |---|---|---|
> | 🔴 Call today | [Name, Agency] | Replied / filled in the form / clicked [demo or booking link] |
> | 🟠 Call this week | [Name, Agency] | Clicked a link, or several people from the same agency opened it |
> | 🟡 Follow up by email | [Name, Agency] | Opened it but didn't click |
> | ⚪ Fix the address | [Name, Agency] | Email didn't arrive (bounced) |
> | ⛔ Don't chase | [X] people | Unsubscribed, marked it as spam, or replied "not interested" |
>
> [X] agencies haven't opened it yet. We suggest a short follow-up email to them on [date] instead of a call.
>
> **Next step:** [e.g. a follow-up email to non-openers on (date), final results on (date)]

---

## How I'd rank the call list

1. **Replied, or filled in the form.** They've already raised their hand.
2. **Clicked the most important link** (demo, booking or pricing), then any other link. Clicks are far more reliable than opens.
3. **More than one person from the same agency engaged.** That suggests the email was discussed internally.
4. **Opened only.** This is weak, especially on Apple Mail, where the "open" may be a machine. Follow up by email, not by phone.
5. Within each group, put the most recent activity and the most clicks first. The account manager knows the relationship, so they should feel free to move people up or down.

---

## For you only (don't send this part to the partner)

- **The call list contains names and email addresses, so it must stay private.** Send it straight to the partner's account manager. Do **not** put it in a shared or public page, or in the Library. The summary numbers can be shared more widely; the names can't.
- **With only 60 people, percentages swing a lot.** One spam report is already 1.7%, which looks alarming even though it's one person. Lead with counts ("9 of 58") and put the percentages second.
- **Decide on timing:** send an "early results" version now, or wait until about Thursday for the final numbers? A Sunday send means many people only see it on Monday, so today's numbers will undercount. My suggestion: give the account manager the call list today (hot leads go cold fast) and send the full report on Thursday.
- If step 2 shows fewer than 60 runs, or failed or cancelled runs, the problem is the automation, not the email. That needs a separate look before we report.
- Show the finished report to the partner contact's owner on our side before it goes out.
