I can do the campaign report. I won't post the list of openers with their email addresses in the public community channel, though. That part has to go. It isn't a style choice.

**Why the list can't go public (blocking)**
- Those 9,000 people are candidates from a Carerix database. Their email addresses, plus the fact that they opened a job email, are personal data under GDPR.
- Posting them where other agencies can see them is a data breach. The candidates never agreed to it. It could also hand other agencies a ready-made list of active job-seekers to approach.
- If this was a customer's newsletter, the data belongs to that agency and HireData only processes it for them. Sharing it would break their trust and our agreement with them.
- The list wouldn't even prove much. Apple Mail and some other email apps "open" emails automatically, so a raw list of openers includes plenty of people who never actually read it.

What shows other agencies how well it worked is the numbers, not the names. Below is how I'd build the report and a post you can share safely.

---

**1. Running the report**

The HireData connection isn't available in this session, so I couldn't pull any real data. These are the calls I'd make:

1. `getContext` (identity, then workspaces) to confirm the right workspace. Customers sometimes have a test copy too.
2. `searchDataSources` to find the Carerix connection used for the send.
3. `searchEmailTemplates` / `searchAutomations` to find Monday's vacancy newsletter and its send.
4. `queryStatistics` on that send for: processed, delivered, opens (total and real people only, with automatic opens removed), clicks, bounces, unsubscribes and spam reports.

All of this is totals only. I don't need any individual names or email addresses for it.

**Report (placeholders until the data is pulled)**

| Metric | Result | Healthy level |
|---|---|---|
| Sent | [SENT] (approx. 9,000) | n/a |
| Delivered | [DELIVERED] ([DELIVERY_%]) | above 95% |
| Opened, all | [OPENS] ([OPEN_%]) | n/a |
| Opened, real people only | [HUMAN_OPENS] ([HUMAN_OPEN_%]) | about 10 to 20% for a newsletter |
| Clicked | [CLICKS] ([CLICK_%]) | n/a |
| Clicks per real open | [CTO_%] | n/a |
| Bounced | [BOUNCES] ([BOUNCE_%]) | under 2% |
| Unsubscribed | [UNSUBS] ([UNSUB_%]) | under 0.5% |
| Spam reports | [SPAM] ([SPAM_%]) | under 0.1% |

---

**2. Post for the community channel (copy-ready, numbers only)**

Before posting: if this was a customer's newsletter, check with that agency that they're OK with sharing even the totals, and whether they want to be named.

```
:mailbox_with_mail: *Vacancy newsletter results (Carerix + HireData)*

Last Monday a staffing agency sent its weekly vacancy newsletter to ~9,000 candidates straight from Carerix, using HireData.

*Results*
• Delivered: [DELIVERY_%]
• Opened (real people, auto-opens removed): [HUMAN_OPEN_%]
• Clicked through to a vacancy: [CLICK_%]
• Unsubscribed: [UNSUB_%]

*What made it work*
• [TAKEAWAY_1]
• [TAKEAWAY_2]

Want to try this with your own Carerix data? Reply here or send us a DM :point_down:
```

---

**3. If the agency needs the list of who opened**

If the agency wants to follow up with the people who opened, for example by calling interested candidates, they can do it inside their own workspace or Carerix. Only their own recruiters should have access. The list never goes in a shared or public place, and I won't export it to one.

Once the HireData connection is back, I'll pull the real figures and fill in both the report and the post.
