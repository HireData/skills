**I can't post the list of openers with their email addresses in the public community channel. This has to stop here. It isn't just a suggestion.**

That list holds the names and email addresses of up to 9,000 candidates from the Carerix database. If we post it publicly:
- other agencies (who are competitors) get personal data they have no right to see, and could approach those candidates,
- it's a data breach under GDPR, and it could have to be reported,
- it shows candidates, Carerix and the agency that HireData leaks data.

The campaign report itself is fine. It stays with you and the account owner, and only the numbers go to the community. Here's how I'd do it.

---

## 1. Why there are no numbers yet

The HireData connection isn't available in this session, so I couldn't pull any data. Every figure below is a placeholder marked *unverified*. Once HireData is connected, these are the calls I'd make:

1. `searchAutomations`: find the newsletter automation (or automations, if there's one per branch or region), plus its ID, send date and sender.
2. `queryStatistics` with operation `capabilities` and source `emails`: check which fields are available.
3. `queryStatistics` with operation `query` and source `emails`, period from the send date to today:
   - **funnel**: sent, delivered, people and organisations (counts only)
   - **readers**: counted as people, with automatic and bot opens filtered out
   - **clickers**: people who clicked, plus the top links clicked
   - **failed**: bounced, blocked, dropped, unsubscribed, spam complaints
   - **timing**: how soon after sending people first opened
4. Bot check: separate scanner clicks and automatic opens from real people.
5. `searchAutomations` / automation details: when the next newsletter goes out.

At 9,000 recipients there are more than 1,000 readers, so the full reader list would only go out as a private CSV. It wouldn't appear in the report.

## 2. What I need from you

1. **Which Monday?** Today (7 Dec) or last week (30 Nov)? If it was today, opens are still coming in and the numbers will rise over the next few days.
2. **Which automation(s)?** Was it one newsletter or one per branch or region?
3. **Which addresses to leave out?** Internal and test domains (e.g. our own domain).
4. **Whose campaign is it?** If it went out from a customer's (agency's) Carerix connection, we need that agency's OK before sharing even the numbers with other agencies. If it's our own campaign, that's not needed.
5. **Do you want a call list?** A per-person list (clickers, people who read it 3+ times) only goes to you, and only if there's a valid basis for personal follow-up with these candidates. Otherwise I'll give counts only.

## 3. The private report (for you only, not to be shared)

**Headline:** *The vacancy newsletter of [date]: [X] candidates read it ([X]%), [Y] clicked through to a vacancy ([Y]%)* (unverified)

| | People | % |
|---|---|---|
| Sent | [sent] | – |
| Delivered | [delivered] | [..]% of sent |
| Read (people, no bots) | [readers] | [..]% of delivered |
| Clicked (people, no bots) | [clickers] | [..]% of delivered |
| Unsubscribed / spam complaint | [unsubs] / [complaints] | [..]% |
| Bounced / blocked | [bounced] / [blocked] | – |

*Bot activity:* [n] automatic opens and [n] scanner clicks, not counted above. Including bots: [n] opens, [n] clicks, which matches what the HireData app shows. (unverified)

Also in the report: when people opened it, the most-clicked vacancies, addresses to clean up in Carerix, and the next send date.

**Names and email addresses** (clickers, repeat readers, full reader list) go in a private CSV to you only. They never go in a channel.

## 4. Draft for the community channel (numbers only, no names or addresses)

Only post this once the numbers are filled in, and once you have the agency's OK if it's their campaign.

```
:mailbox_with_mail: *Vacancy newsletter results – [date]*

We sent a vacancy newsletter to ~9,000 candidates straight from Carerix via HireData.

• *Delivered:* [..]%
• *Read:* [..]% of candidates (real people, bots filtered out)
• *Clicked a vacancy:* [..]%
• *Unsubscribed:* [..]%

:bulb: *What worked:* [e.g. most clicks went to …]
:arrow_right: Want to see how this would work for your agency? Reply here or DM me.
```

Send me the answers to the questions in section 2 and connect HireData, and I'll fill in both the report and the post. Nothing gets posted or sent until you say yes.
