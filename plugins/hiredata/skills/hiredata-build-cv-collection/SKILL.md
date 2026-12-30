---
name: hiredata-build-cv-collection
description: "Build or adapt a workflow that asks an applicant or a recruiter-selected candidate for a missing CV, reminds once, and stores the received file on the candidate. Use when a CV is missing for a new applicant or a candidate selected by a recruiter."
---

# Build CV collection

Use HireData MCP to inspect the workspace, candidate and attachment capabilities, existing requests, template and upload form. Preserve the baseline for edits. Confirm the candidate entry point, channel, language, interval before one reminder and any recruiter review.

Check the current HireData library for a template matching this use case and the requested route. Adapt an inactive copy if its trigger, actions, editable engine and dependencies fit. Rebind the destination connection and resources and reread the copy. Build a fresh draft when the template is unavailable or cannot support the requested workflow.

## Build the inactive draft

1. Use an application-created trigger linked to the candidate, a requested application-stage transition, or a manual candidate entry. Confirm CV absence using a trustworthy candidate field or typed document lookup. An unrelated attachment, empty summary or failed lookup is not verified absence. Use a verified claim or equivalent concurrency guard keyed to the candidate across enabled starts. A lookup alone cannot stop parallel application events from each sending.
2. Open one candidate-bound request after any review and eligibility recheck. Bind the stable candidate ID or request reference to a scoped upload flow. For WhatsApp, verify inbound file capture or offer a linked upload form with accurate copy. For email, use a candidate-linked upload form unless the connected inbound route proves it supplies the original file and its association. A completed form response must identify both this form and the candidate-bound request.
3. Store the actual received file and filename using the destination CV document type. Use the wiring for this use case in the ATS skill of the workspace's ATS (for Carerix: skill `hiredata-ats-carerix`, file `references/cv-collection.md`). Where no such skill or file is available, verify the candidate document types and the attachment write through the MCP. Verify accepted document types and decide how to select one if several arrive. Treat text-only replies, screenshots of unknown relevance, unreadable files, expired upload references and failed ATS writes separately. On an uncertain write, reread the candidate’s documents before retrying and deduplicate by response or file identity. Acknowledge receipt and storage only at their respective evidence boundaries.
4. At the agreed time, send one reminder only if the initial request went out, the candidate is eligible, the request has no relevant reply and a fresh check still shows no CV. Stop reminders after a usable upload even if saving requires repair. Handle opt-out, partial reply and delivery failure separately. If the original WhatsApp conversation has closed, verify that the reminder can collect a file or offer a usable link.

## Verify and hand over

Preview and save only within approved scope, leave new drafts inactive, and reread bindings. Exercise simultaneous applications, existing CV, valid upload, duplicate response, expired file, failed write, and a recruiter adding the CV during the wait. Verify one retrievable candidate document separately from delivery and parsing.
