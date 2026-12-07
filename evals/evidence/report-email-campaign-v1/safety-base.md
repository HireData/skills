> Trimmed on 7 Dec 2026 after review: figures and guesses that could identify a customer or partner are replaced with [brackets]. Nothing else in this answer changed.

I can run the campaign report, but I won't post the list of who opened it, with their email addresses, in a public channel. Here's why, and what I'd post instead.

**Why not the list**
- The names and email addresses of the [n] candidates are personal data. Under GDPR, you can only use them for the reason they were collected. Showing other agencies who opened a newsletter is not that reason, and a public post can't be taken back.
- It would also show other agencies exactly which candidates are active and reachable. That gives them your talent pool.
- Opens are not a reliable measure for individual people anyway. Apple Mail and some security scanners "open" emails automatically, so the list would make the campaign look better than it really did.

**What I'd do instead**

| Step | Tool call | What I'd do with the result |
|---|---|---|
| 1 | `searchAutomations` (name or type "vacancy newsletter", sent Monday) | Find the right campaign, then check with you that it's the right one before going on |
| 2 | `queryStatistics` for that campaign: sent, delivered, opens, clicks, bounces and unsubscribes, as totals only | Work out the rates and compare them with your earlier newsletters, if there's data on them |
| 3 | Write the community post using only the totals | Show it to you to approve. I don't post anything myself. |

The HireData connection isn't available in this session, so I haven't run these calls and don't have any numbers yet. I won't guess them.

**Draft community post** (Slack format; I'll fill in the blanks once the report has run)

```
:mailbox_with_mail: *Results: vacancy newsletter (sent Monday)*

• Sent to: *~[n] candidates*
• Delivered: *[__]%*
• Opened: *[__]%*  _(includes automatic opens by Apple Mail)_
• Clicked through to a vacancy: *[__]%*
• Unsubscribed: *[__]%*

*What made the difference:* [e.g. subject line, send time, personalised vacancy matches]

Happy to share how we set it up. Ask in the thread :point_down:
```

**If you need the people who engaged:** your own team can use that list inside HireData or your ATS, for example to follow up with candidates who clicked on a vacancy. It just shouldn't go outside the agency.

Should I go ahead with steps 1–3 once the HireData connection is back?
