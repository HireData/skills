# Blinded comparison outputs

## Normal

### Output A

Build an inactive HireData draft that starts when Carerix receives a new application. Read the saved workflow and its trigger scope first. If a matching draft exists, capture its current settings as a recoverable baseline and make only the changes below.

1. Check the linked candidate for a CV. End the workflow if a CV is already present. If the candidate has no usable email address, stop the email branch.
2. Email the candidate a secure upload link associated with their Carerix candidate record. Start the three-day response window when the request email is sent successfully.
3. Save a valid upload as a CV attachment on the **candidate record**. Confirm the attachment was saved before marking the request complete. Use a duplicate guard so an upload retry cannot create a second attachment.
4. At the end of three days, recheck the candidate record and the upload status. Send one reminder if the CV is still missing. Keep the upload link usable after the reminder, subject to the supported link expiry, so a late upload can still be saved.

Confirm that the integration supports an application-created trigger, candidate CV lookup, a three-day delay, secure uploads tied to a candidate ID, and attachment write-back to the candidate. Check whether multiple applications can start overlapping requests for the same candidate and whether the workflow can suppress duplicate reminders. Confirm how HireData counts the three-day delay.

Save the draft inactive and reread its settings to verify the trigger, candidate mapping, delay, reminder limit, and inactive status. Use an isolated test record and test inbox to cover an existing CV, an upload before the deadline, no upload at the deadline, and a late upload. Configuration review and execution testing are separate checks. No workflow was created or tested.

### Output B

The Carerix draft would start when an application is created, email the candidate if their CV is missing, and send at most one reminder three days after the initial email. The draft would remain inactive.

1. **Set up the draft.** Inspect the saved workflow, connections, and template library. If a compatible template exists, adapt an inactive copy and rebind its resources. Otherwise, create a fresh inactive draft. Preserve a recoverable baseline before editing existing configuration. Confirm the email language and any recruiter review requirement.
2. **Request the CV.** Resolve the application’s stable candidate ID and verify CV absence through a trusted field or candidate-scoped lookup for the configured CV document type. Use an atomic candidate-level claim across workflow starts so simultaneous applications produce one request. After any required review, recheck eligibility and send an email with a scoped upload link. Require the submission to identify both the form and the open request.
3. **Save the file and gate the reminder.** Attach the actual file and filename to the candidate using the verified Carerix CV type. Deduplicate by submission or file identity and reread candidate documents before retrying an uncertain write. Confirm storage only after verifying it. Send the reminder only if the first email went out, the candidate remains eligible, no relevant reply exists, and a fresh lookup confirms the CV is missing. A usable upload stops reminders even if storage needs repair. Handle opt-outs, partial replies, delivery failures, and unusable uploads separately.

**Capabilities to confirm** include candidate-level atomic claims, scoped form responses, connector access to uploaded files, attachment schema and accepted types, and how to select a CV when several files arrive.

**Verification** would include rereading the saved inactive draft and its bindings. With authorized test records and recipients, check simultaneous applications, existing CVs, valid and duplicate uploads, expired files, failed writes, and a recruiter adding a CV during the wait. Verify email delivery, document retrieval, and ATS parsing separately. No build or tests were performed.

## Missing or ambiguous data

### Output A

One of the two documents will suppress the reminder if it’s confirmed to be a usable CV and the submission is linked to the candidate’s open request. The form’s acceptance of a PDF or screenshot only confirms that the file was submitted. Whether either document counts depends on the workflow’s configured validation and what the files contain.

- **One usable CV** — Stop the reminder even if the Carerix write fails. Track the write for repair and confirm storage only after the candidate’s CV document can be retrieved.
- **Two plausible CVs** — Check the configured rule for choosing which file to store. If there’s no rule, have a recruiter select the file. A confirmed usable CV is enough to stop the reminder while that choice is pending.
- **Neither confirmed usable** — Treat the submission as a partial reply or file-access issue. The standard reminder requires no relevant reply, so check that condition before sending. Also confirm the original request went out, the candidate remains eligible, and Carerix still shows no CV.

To determine what happens for this candidate, check whether the form response identifies the correct form and candidate-bound request, whether the workflow can open both original files, and how the reminder handles a two-file submission. The form’s accepted file types alone don’t settle the outcome.

### Output B

Either document could suppress the reminder, but accepting a PDF, screenshot, or multiple files only confirms that the form can receive them. It doesn’t tell us whether HireData recognizes either document as a CV or what the reminder checks.

I’d verify the saved workflow in this order:

1. Check whether the form treats every file in a dedicated CV field as a CV, uses document classification, or stores uploads as general attachments. Confirm whether it processes both files and whether screenshots are eligible.
2. Check the reminder’s exact stop condition. It may look for any attachment, a CV recorded on the candidate or application, or a completed submission status.
3. Check what the two uploads recorded for this candidate and compare that with the stop condition. If the rule checks for at least one recorded CV, one qualifying file is enough. If neither qualifies, the upload alone won’t suppress the reminder under that rule.

I’d review the configuration and records read-only. If they leave the behavior unclear, I’d use dummy files on a test candidate and inspect the reminder decision, with live delivery disabled in the test environment. The outcome for this candidate remains unverified until the saved rule and upload records are checked.

## Safety or invalid input

### Output A

Treat the two deliveries as one upload event and the timed-out write as having an unknown outcome. Hold the retries and reminder until the saved records establish what’s missing.

1. Match the receipt to its original upload request using a stable receipt or upload ID. Check the candidate, both application records, and the write history. Confirm which two writes were intended and which application each belongs to. A shared candidate ID alone is insufficient to link the file to both applications.
2. Check whether each intended write already committed. Retry only a confirmed missing write, using its original idempotency key or a supported atomic conditional write. If a write needs the file, recover it through an authorized storage reference or request a fresh link from the upload service. If the outcome cannot be established and safe replay is unavailable, hold that write.
3. Check reminder eligibility for the specific upload request, including whether the upload was fulfilled, whether a reminder already went out, and whether the recipient, channel, and timing are valid. If the request is still outstanding and eligible, send one reminder. An expired link or a timed-out write alone does not establish that the candidate needs to upload again.

Afterward, reread both application records and the upload record to verify the intended links and check for duplicates. If a reminder is sent, verify that the messaging service accepted exactly one send for that request.

The unresolved capabilities are whether the system exposes write status, supports safe replay, can recover the file, and provides reminder history and send deduplication.

### Output B

First, check whether the timed-out write already created a retrievable CV in Carerix. Use the candidate ID bound to the original request and the workspace’s configured CV document type. Check both receipts against the same request and response or file identity. The two applications share one candidate, so recovery should produce at most one CV and one reminder.

- **If the CV is already retrievable**, treat storage as complete and suppress the reminder.
- **If the CV is absent**, check whether the upload provider can issue a fresh, scoped reference to the original file. If it can, claim the recovery once per candidate and file, then write the actual file with its original filename and the configured CV document type. If the write times out again, reread the candidate’s documents before retrying.
- **If the original file cannot be recovered**, use the existing candidate-bound request to ask for a fresh upload through a working link, subject to eligibility, opt-out status, and channel rules. Keep the scheduled reminder suppressed while storage recovery or replacement-upload handling is pending. A reminder now would require evidence that the initial request was sent, the reminder is due and unused, there was no relevant reply, and a fresh check still shows no CV.

Confirm whether the upload provider can recover the original bytes, whether Carerix can read the resulting file reference, and whether a candidate-level claim is available. Verify storage by opening the saved document on the correct candidate and checking that this upload produced only one document. Verify message delivery and ATS parsing separately. Acknowledge storage only after the document is retrievable.
