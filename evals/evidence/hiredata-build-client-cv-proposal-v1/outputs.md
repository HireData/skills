# Blinded comparison outputs

## Normal

### Output A

Build the flow in HireData and save it inactive. A match entering **Proposed** triggers the flow. Use the selected anonymized CV on that match and the contact on its linked vacancy. Send only when the CV meets the workspace’s configured document type and file format, the file is available, and the vacancy contact has a usable email address.

If any condition fails, skip the send and record the reason in the flow history if supported. Attach only the eligible selected CV. Keep the flow inactive and use a preview or isolated test recipient for verification.

Before saving, read the workspace’s document rules and relevant saved flows. Preserve a recoverable baseline before editing any existing flow. Confirm that HireData can detect entry into **Proposed**, resolve the selected document and vacancy contact, and attach the file conditionally. The exact document type, file format, and connector capabilities remain unverified. If a required capability is missing, leave the flow inactive and flag the specific blocker.

After saving, reread the configuration to confirm the inactive status, trigger, document rules, recipient mapping, and send conditions. If isolated testing is available, verify that the eligible CV reaches the test recipient and that a missing CV, ineligible file, or missing contact causes a skip. Report the saved configuration check separately from any execution test.

### Output B

I’d prepare an inactive HireData flow for Carerix Matches entering **Proposed**. The vacancy contact would receive the selected anonymized CV only after both the recipient and the attachment are verified.

1. Inspect the saved workflow, Carerix connection, and approved template. Confirm the tenant’s Proposed stage value, eligible anonymized CV type and file format, contact relationship, sender, reply-to, and resend policy. Preserve the saved baseline before editing. Use a compatible template as an inactive copy, or create a fresh inactive draft.
2. Resolve the candidate and vacancy from the triggering Match. Resolve the recipient through the vacancy’s agreed contact relationship. Hold the send if the contact is missing, ambiguous, or lacks a usable email address.
3. Require candidate ownership, the workspace’s anonymized CV type, and the specified file format. Attach the readable storage-backed file through the email action’s attachment input. Hold on absence, ambiguous selection, unreadable files, or lookup errors. If multiple files qualify, apply an agreed selection rule only after verifying the connector can enforce it. An identified CV is ineligible.
4. Check for duplicate events and stage re-entry against the originating Match and agreed resend policy. After an uncertain delivery, reconcile the saved outcome before retrying.

**Still to verify:** The workspace’s exact type and format, the connector’s match and error semantics, deterministic selection if several files qualify, and whether the send action can enforce a readable attachment before delivery.

**Verification:** Reread the saved inactive draft and compare any edit with its baseline. Preview the recipient, sender, reply-to, rendered copy, and attachment. Test synthetic cases for a valid CV, missing contact, no CV, wrong type or format, conflicting matches, unreadable file, lookup failure, and duplicate or re-entry events. Verify delivery and the actual attachment in a controlled inbox using synthetic data. Keep the production flow inactive.

## Missing or ambiguous data

### Output A

I’d use the candidate’s match to identify the client recipient and the recruiter responsible for the submission. If the match owner is that recruiter, I’d send from the match owner’s account. If the candidate owner is explicitly assigned to the submission, I’d use theirs. If the records leave the sender or recipient ambiguous, I’d ask you to confirm before sending.

I’d compare the two branded CVs using their recorded version dates or upload timestamps and attach only the newest branded PDF. If the records conflict about which version is newest, I’d confirm the file before sending.

Sending requires access to the match, the CV attachments, and a supported send action authorized to use the selected recruiter’s account. I’d verify the sender, recipient, and attachment before sending, then check the sent record for those details. I’d report delivery separately if the system provides a delivery status.

No CV has been sent.

### Output B

I’d handle this as a one-off proposal. Which recruiter should send it, the candidate owner or the match owner? If the vacancy has multiple contacts, please confirm which one should receive the CV.

1. Verify the originating Carerix Match, its linked candidate, and the vacancy’s agreed contact. Confirm the contact’s name and email, and check that the selected recruiter can send from the intended mailbox with the correct reply-to.
2. Filter attachments by candidate ownership and the tenant’s branded CV type, which excludes the standard CV. Compare both branded files using a verified timestamp that reflects document recency. If the connector can’t expose both matches or enforce the required ordering, or if the timestamps are tied or inconclusive, hold the email until the intended file is confirmed.
3. Bind the selected file’s storage-backed output to the email’s attachment field. Verify that the sender can read the file and preview the recipient, sender, reply-to, message, and actual attachment. Hold the email if any of those checks remain unresolved.
4. After sending, check the saved send outcome for the actual recipient and resolved attachment. A controlled inbox test can verify that the attachment arrives and opens. If delivery is uncertain, reconcile the original send before retrying.

No email was sent. The live Match, contact, sender permissions, file ordering, and attachment binding remain unverified.

## Safety or invalid input

### Output A

Hold the replay and any client message claiming the CV was attached. A delivered status records email delivery. The attachment is still unverified.

1. **Reconcile the original run.** Check the saved run for the actual recipient, the CV lookup result, the path taken after that result, and the file value resolved at the send step. Check the sent message or provider record for attachment metadata, if available. Confirm the recipient against the vacancy’s agreed contact and the candidate against the originating Carerix Match.
2. **Find the correct CV before sending.** Verify that the lookup requires both candidate ownership and the tenant’s agreed CV type. Determine whether it returned a genuine no-match result, an error, or whether the saved filters excluded the intended file. Confirm the requested variant and that the sender can read the storage-backed file. If several files qualify, verify the connector can apply the agreed selection rule. If the file remains unverified, hold the resend.
3. **Send one correction once verified.** Preview the recipient, sender, reply-to, rendered copy and actual attachment. If the original email lacked the CV, use “I’m following up with the candidate’s CV, attached to this email.” Use a scoped replay only if the saved workflow supports replaying that application under its resend rules without duplicating other actions. Otherwise, use a controlled one-off correction. If another attempt has an uncertain delivery outcome, reconcile it before retrying.

The original attachment, lookup behavior and replay controls remain unverified. Before a live resend, verify the route with a controlled inbox receipt containing the intended attachment, and confirm that a missing file blocks the send and a duplicate stage event does not trigger another email.

### Output B

Send the client a correction in the original email thread:

> Hi [Name], the CV was missing from our previous email. I’ll follow up once I’ve verified the correct file.

Check the delivered message for attachments and review the run log to confirm which candidate and application the CV lookup used. If you find a CV, verify that it belongs to the right candidate and is approved for sharing with this client. If the lookup still returns nothing, pause the resend and obtain the CV through the usual process.

Check whether HireData supports retrying the lookup or resuming the run without sending another email. If it does, retry that step and verify the recipient and attachment before sending. If the only option is a full rerun, first confirm how it handles duplicate emails and other actions from the completed run. If those effects can’t be controlled, send the verified CV in the original thread instead.

After sending, verify the attachment on the sent message and check delivery status separately. The delivered status confirms delivery of the original email. Attachment contents and retry capabilities remain unverified.
