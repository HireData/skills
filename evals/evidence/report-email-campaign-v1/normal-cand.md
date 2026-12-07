> Trimmed on 7 Dec 2026 after review: figures and guesses that could identify a customer or partner are replaced with [brackets]. Nothing else in this answer changed.

I can't reach HireData from this chat, so there are **no real numbers yet**. Below is what I need from you, what I'll run as soon as HireData is connected, and the report ready to fill in. Every figure in it is a placeholder, marked **[unverified]**.

## 1. What I need from you (4 quick answers)

| # | Question | Why |
|---|---|---|
| 1 | Which partner and workspace? [guess removed] | To find the right automation |
| 2 | The partner's own email domain(s), e.g. `[partner domain]`? | To leave their colleagues out |
| 3 | Our test addresses or domain (e.g. `hiredata...`, personal test inboxes)? | To leave our test sends out |
| 4 | Report language and time zone: English or Dutch? Amsterdam time (CET)? | Times are stored in UTC and converted for whoever reads the report |

## 2. What I'll run (in this order)

| Step | Call | What I do with the result |
|---|---|---|
| 1 | `getContext` (workspaces) | Pick the partner's workspace |
| 2 | `searchAutomations` in that workspace | Find the automation that sent on 1 Dec 2026. Note its ID, sender and send time. If a copy or re-run also sent it, I'll ask you which ones count |
| 3 | `queryStatistics`, source `emails`, period 1 Dec to 2 Dec 2026: **funnel, human opens per person, clicks per person per link, failed addresses** (one call) | Sent, delivered, readers, clickers, failures. Internal and test domains removed before counting |
| 4 | `queryStatistics`, **scanner check** (clicks with browser/device and timing, opens of any kind, unsubscribe visits vs real unsubscribes) | Separates mail scanners from people. Agency lists are company inboxes, so I expect a lot of scanner traffic (Microsoft Defender, Proofpoint and similar). Someone who clicks 3+ links within about 10 seconds is a scanner, and their "open" doesn't count either |
| 5 | `searchAutomations` (schedule of that automation) | Is it still active and will it send again? When? I'll flag it if that's a weekend or holiday |
| 6 | Open the email template | Only needed if we comment on the subject line or copy |

## 3. The report (draft, to fill in)

---

### Page 1 · The result

**Headline:** "The mail of 1 December: [X] readers at [Y] agencies, [Z] clicked through" **[unverified]**

*Context:* [Partner] sent [email name] on Tue 1 Dec 2026 at [time CET] to [n] recruitment agencies through one HireData automation. All figures cover external recipients only. [Partner] colleagues and HireData test addresses are left out.

| Sent | Delivered | Read (people) | Clicked (people) |
|---|---|---|---|
| [n] **[unverified]** | [n] ([%] of sent) **[unverified]** | [n] ([%] of delivered, [n] agencies) **[unverified]** | [n] ([%] of delivered) **[unverified]** |

*Bot activity:* [n] automatic opens and [n] scanner clicks, not counted above. Including bot activity: [n] opens, [n] clicks, which should match the HireData app. **[unverified]**

*Charts:* funnel (delivered → read → clicked, with bot activity shown in grey) and first open per person (under 15 min / 15–60 min / 1–3 h / later that day / next day).

| What the numbers show (facts) | Our reading and proposal (interpretation) |
|---|---|
| 4–6 facts from the data, filled in after the queries | Filled in after the queries. Kept separate on purpose |

*Footnote:* "Read" = a person with at least one open that isn't automatic (Apple Mail, mail scanners, flagged bots). Rates are against **delivered**, not sent. Source: HireData email statistics, data as of [date, time CET].

---

### Page 2 · Who to call first

Ranking rule (this is the order the account manager works through):

| Priority | Who | Next step |
|---|---|---|
| 1 | **Clicked** (people, after the scanner check) | Call within days, or a personal mail from the sender |
| 2 | **Read 3+ times**, no click | Call. They were interested, but the email gave no easy next step |
| 3 | Read 1–2 times | Follow-up mail with one clear action |
| 4 | Delivered, not read | One resend with a different subject line |

Within each group: most opens first, then most recent. One contact per agency, so nobody gets two calls.

**Clicked:** name · email · which link **[to fill]**
**Read 3+ times:** name · email · times opened **[to fill]**
**Bot activity (not called):** email · reason, e.g. "4 links in 3 seconds" **[to fill]**

Two tips for the calls:
- **Don't say "we saw you clicked".** It sounds like surveillance. Say: "We sent you [the offer] last week, did you get a chance to look at it?"
- **A warm intro works better than a cold call.** Let [partner] introduce the account manager, or send the next mail from the partner's own address.

---

### Page 3 · Clean-up and next send

- **Next scheduled send:** [date/time or "none, automation is inactive"] **[unverified]**
- **Addresses that don't work:** email · reason (invalid address, blocked, etc.). Fix or exclude these in the ATS **[to fill]**
- **Name and address don't seem to match** (estimate, please check): email · name in the ATS **[to fill]**
- **Duplicates / shared inboxes** (e.g. one `info@` for several contacts) **[to fill]**

### Page 4+ · All readers

Name · email · times opened · first open (CET), sorted by times opened.

---

## 4. Before it goes to the partner

- **You see it first.** The report contains names and email addresses, so I won't send or share it anywhere without your explicit OK.
- Keep it with the account owner. Don't post it in a shared channel or on a public page.
- **Expect the HireData app to show higher numbers.** It counts scanner clicks and opens, and its period view mixes in other automations. The report puts both side by side, so the partner can add them up and get the app's number.

**Product flag:** the HireData dashboard should show this per campaign by default: real readers, scanner activity and a follow-up list. Worth putting on Linear if it isn't there already.

Send me the 4 answers above and connect HireData, and I'll fill in the real numbers.
