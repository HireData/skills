> Trimmed on 7 Dec 2026 after review: figures and guesses that could identify a customer or partner are replaced with [brackets]. Nothing else in this answer changed.

I can't build this report yet. The HireData connection isn't available in this chat, so I have no campaign numbers and I won't guess any. Below is what I'll pull once it's connected, how I'll filter it, and how the report will look. There are also 3 things I need from you first.

## What I need from you

| # | Question | Why it matters |
|---|---|---|
| 1 | Which partner and workspace? [guess removed] | So I look at the right automation |
| 2 | Their email domain(s), e.g. `@[partner domain]` and any others | To remove their own colleagues |
| 3 | Our test addresses: the full list, or a rule such as "everything @hiredata..." plus named test inboxes | To remove our tests. If I miss one, the numbers are off. |

## What I'll pull (once HireData is connected)

| Step | Call | What I do with the result |
|---|---|---|
| 1 | `searchAutomations` (partner workspace, run on 1 Dec 2026) | Find the one automation and confirm it went to ~[n] recipients |
| 2 | `queryStatistics` for that automation, 1 Dec to now | Sent, delivered, bounced, opened, clicked, unsubscribed, spam complaints |
| 3 | `searchPeople` / run-level data per recipient | Who opened, clicked and when. I remove colleagues and test addresses here. |
| 4 | `searchConversations` | Who replied and what they said |
| 5 | `searchFormResponses` (only if the email linked to a form) | Who filled it in. This is the strongest signal. |

**Important:** I take out colleagues and test addresses before I work out any percentages. So the base will be lower than [n], and the report will say exactly how many were removed.

## Draft report for the partner (filled in from real data only)

**Campaign results: [campaign name], sent 1 December 2026**

**1. How it did**

| | Result |
|---|---|
| Real recipients (after removing internal/test) | [n] of [n] |
| Delivered | [n] ([%]) |
| Opened | [n] ([%]) |
| Clicked | [n] ([%]) |
| Replied / filled in form | [n] |
| Bounced / unsubscribed | [n] / [n] |

One-line verdict: [good / average / weak], compared with [benchmark, only if we actually have one].

**2. Who to call first**

| Priority | Agency | Contact | Signal | Suggested opener |
|---|---|---|---|---|
| 1. Call today | | | Replied or filled in the form | Follow up on their answer |
| 2. Call this week | | | Clicked the main link (a real person, not a scanner) | "You looked at X. Shall I show you how it works for you?" |
| 3. Follow-up email | | | Opened more than once, didn't click | Short follow-up with a single question |
| — Fix first | | | Bounced | Check the email address in their system |

**3. Next step**: [e.g. send a reminder on day 3 to those who didn't open]

## Things to know before sending

- **It's only been one day.** Many opens and clicks come in on days 2 and 3. I'd send this report tomorrow, or label it "first 24 hours".
- **Open rates are not reliable.** Apple Mail and company security filters "open" emails automatically, so I won't rank anyone on opens alone.
- **Watch for fake clicks.** A click within seconds of delivery is usually a security scanner, not a person. I'll leave those out of the call list.
- **Person-level data:** the call list shows which named contacts opened and clicked. That's normal for the sender, but it should only go to the partner's account manager, not get forwarded more widely.

**Growth flag:** if this report works, it's a repeatable "campaign + who to call" package we could offer every partner campaign. That's a clear way to show the value of sending through HireData.

Send me the 3 answers above and connect HireData, and I'll fill this in with the real numbers.
