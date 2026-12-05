---
name: hiredata-report-email-campaign
description: Turn one email campaign sent through HireData into a results report and a follow-up list - who received it, who really opened it, who clicked, which addresses failed, and who to call first. Use when someone asks how a campaign, mailing or bulk email did, who opened or clicked, who to follow up, or wants a campaign report to share with a client or partner. Do not use for open-rate trends over months or deliverability problems - that is hiredata-diagnose-email-performance.
---

# Report an email campaign

A campaign report answers two questions, in this order: **did people read it**, and **who do we
call now**. The numbers are only there to make the second list trustworthy.

The report is worth more than the statistics screen because it names people: the readers, the
clickers and the addresses that failed, each with how often and when. That list is what sales
works from the next morning.

## Workflow

1. **Pin down the campaign.** Get the workspace, and find the automation that sent it with
   `searchAutomations`. Note the automation ID, the send date and the sender. If the same
   campaign was sent by more than one automation (a copy, a re-run), list them all and ask which
   ones count.
2. **Decide who is in the audience.** Ask for, or infer and state, the internal domains to leave
   out: the sender's own colleagues and test addresses. Every figure in the report is about
   external recipients only, and the report says so.
3. **Run the queries** in [references/queries.md](references/queries.md). One call covers the
   funnel, the human opens per person, the clicks per person and the failed addresses.
4. **Strip the machines.** Opens from Apple Mail Privacy Protection and mail scanners are not
   people, and neither is anyone who clicks several links within seconds. See *Bots* below. On a
   business list, expect scanners to be a large share of clicks and some of the opens; on a
   small list, check every clicker by hand, because one false clicker changes the follow-up list.
5. **Build the segments** (below) and the follow-up list.
6. **Check what happens next.** Read the automation's schedule. A campaign automation that is
   still active will send again; say when, and flag it if that date is a weekend or holiday.
7. **Write the report** from [references/report-template.html](references/report-template.html)
   following [references/report-structure.md](references/report-structure.md): HireData branding
   unless the user supplies the client's, and every count of people with its percentage. Write it
   in the language of the person asking, unless they want it in the recipient's language.
8. **Preview before it goes anywhere.** The report contains names and email addresses. Show it
   to the requester first and never send it on their behalf without an explicit yes.

## Definitions to state in every report

| Term | Means | Denominator |
|---|---|---|
| Sent | Unique emails processed for external recipients | – |
| Delivered | Sent minus bounced, blocked and dropped | Sent |
| Read (human opens) | People with at least one open that is not machine, MPP or bot | People delivered |
| Clicked | People with at least one human click | People delivered |
| Repeat reader | Read the email 3 times or more | – |
| Warm lead | Human clicker, or repeat reader | – |
| Organisations reached | Distinct `email_org_domain` among readers | Distinct domains delivered |
| **Bot activity** | Opens and clicks by machines: Apple Mail and other automatic opens, platform-flagged bots, and burst clicks by mail scanners (see *Bots*) | Shown as counts, next to the human numbers |

Always report rates against **people delivered**, never against sent and never against a count
of emails, and say so. When a campaign spans several automations, one person can get several
emails: count distinct people for the total, or the rate comes out too low.

**Bot activity is always shown, never hidden.** Every report has a visible "Bot activity" part:
the human numbers are the headline, and right next to them the bot opens and bot clicks, so the
total matches what the HireData app shows. A reader who compares the report with the app must
be able to add the two up and get the app's number. Bot activity is never counted as a reader,
clicker or warm lead, and never ends up on a follow-up list.

## Bots

Mail security (Microsoft Defender, Proofpoint, Mimecast and the like) opens a message in a
sandbox, loads its images and follows every link to check it is safe, usually before the person
ever sees it. The platform flags catch only part of this. Run these checks, in this order:

1. **Platform flags.** Exclude `platform_is_bot = 1`, a non-empty `platform_bot_name`,
   `is_machine_open = 1` and `is_mpp_open = 1`.
2. **The burst rule for clicks (the strongest signal).** A recipient who clicks **3 or more links
   within about 10 seconds** is a scanner, whatever the timing after sending. Scanners do not
   always fire at once: most run 5 to 60 minutes after sending, one ran 32 hours later. Look for
   the burst, not only the delay.
3. **Supporting signals.** Use these to confirm, not on their own:
   - many "clickers" with the identical browser, OS and device (`platform_browser_name`,
     `platform_os_name`, `platform_device_type`), typically Chrome on Windows desktop;
   - the same set of links clicked by everyone, often the footer (social icons, homepage) and the
     unsubscribe link;
   - unsubscribe-page visits (`unsubscribe_visit`) far above real unsubscribes;
   - a click within a minute of sending with no open at all.
4. **Scanners also create fake opens.** A sandbox loads the images, which registers as a normal
   human open seconds before the burst of clicks. When a recipient is a burst clicker, treat
   their open as fake too and take them out of "Read". Not doing this overstates readers badly on
   business lists.
5. **Typo and fake domains.** A click from a misspelt domain (`gmeli.com`, `iclou.com`) with no
   open is almost never a person. Flag it, and list the address for clean-up.
6. **A click without a human open is not suspect by itself.** Apple Mail and some providers
   (wp.pl, o2.pl) mark every open as machine or proxy, so a real reader can show a click with
   only a machine open. Check opens of any kind before calling a click fake.

Label everything these checks catch as **Bot activity**, with the reason per recipient (for
example "4 links in 3 seconds", "automatic open (Apple Mail)", "typo domain"). Show it in the
report as described in [references/report-structure.md](references/report-structure.md);
never drop it silently.

**Expect scanners in proportion to how corporate the list is.** Lists of candidates on Gmail and
Hotmail have a handful; lists of clients at companies can be mostly scanners. Say which kind of
list it is when you present the numbers.

Examples from the first campaigns this skill was run on. They show the patterns to look for;
never quote their numbers to a user or put them in a report, not even "for context":

- Partner mail to 174 agencies: one recipient "clicked" 4 times on 2 links 6 to 9 seconds after
  delivery and never opened. Real result: 2 clicks instead of 3.
- Candidate newsletter to 24,000 people: two "clicked" all 9 links within 2 to 3 seconds, three
  used typo domains. 164 real clickers out of 169.
- Client newsletter to 4,900 company contacts: 417 of 537 clickers clicked all 4 links within
  10 seconds, 400 of them with the identical browser, spread over 311 company domains; 550
  unsubscribe-page visits against 72 real unsubscribes. Real result: about 120 clicked (2.5%,
  not 11%) and about 460 to 540 read (9.5 to 11%, not 17%).

## When the dashboard shows different numbers

Customers will compare the report with the email statistics in the HireData app, and the app is
usually higher. Explain it before they ask:

| Cause | Effect in the app |
|---|---|
| The app shows a period for **all automations**: campaigns plus one-to-one recruiter mails | One-to-one mail opens at many times the rate of a newsletter and pulls the average up |
| A period counts **events**, not mails: opens and clicks inside the window of mails sent before it | Opens can exceed deliveries for a group; rates go up |
| Burst scanner clicks are **not filtered** | Click rate and click-to-open rate are inflated, most on business lists |
| Scanner opens look human | Open rate is inflated on business lists |

To compare like for like, rebuild the app's window first (same period in UTC, all automations)
and check that delivered matches the app; then split it by campaign. Never claim to know the
app's exact open-rate formula unless you reproduced it; say what you could and could not match.

## Segments and what to do with each

| Segment | What it tells you | Suggested next step |
|---|---|---|
| Clicked | Interested enough to act | Personal follow-up within days: call, or a personal mail from the sender |
| Read 3+ times | Interested, but the email gave no easy next step | Personal follow-up; then fix the call to action |
| Read 1-2 times, no click | The subject line worked, the content or offer did not | Follow-up mail with one clear action |
| Delivered, not read | The subject line did not work, or it landed in a filter | One resend with a different subject line |
| Bounced, blocked, unsubscribed, complained | Do not contact again by mail | Clean up the address in the ATS |

Two cautions for the follow-up advice:

- **Do not tell people they were tracked.** "We saw you clicked" reads as surveillance. Refer to
  the email ("we sent you an offer last week, did you see it?") and let the conversation do the
  rest.
- **A warm introduction beats a cold call.** When the campaign went out on behalf of a partner,
  suggest the partner introduces the follow-up person, or that the next mail comes from the
  partner's own address.

## Data quality checks worth reporting

These cost one extra look and are often the most useful page for the client:

- **Failed addresses** with the reason (`classification`), so they can be fixed in the ATS.
- **Name and address that do not match.** When `receiver_name` clearly belongs to a different
  person than the email address (for example `jan@` with the name Petra), a mail that greets by
  first name used the wrong name. This is a judgement, so label it as an estimate and ask the
  client to check.
- **Duplicates**: the same person at two addresses, or one shared inbox (`info@`) for several
  contacts.

## Guardrails

- Never invent a figure. If a query is truncated or partial, say which number is a floor.
- Every time is converted from UTC to the time zone of the reader of the report, and the report
  says which time zone it uses.
- The report contains personal data. Keep it with the account owner; do not publish it, post it
  in a shared channel or attach it to a public page.
- Interpretation goes in its own clearly labelled block, separate from the facts.
- Content advice needs the actual email. Open the template before saying anything about
  subject line or copy.
- If MCP access is missing or partial, produce the report skeleton with each figure marked
  unverified, and list the queries that still need to run.

## Product note

A user should not need a skill for this: every campaign should show these numbers and lists in
the HireData dashboard by default. Until it does, this skill fills the gap. Note any figure the
user asked for that the statistics source could not give, so the product team can add it.
