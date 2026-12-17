---
name: hiredata-build-client-cv-proposal
description: "Build or adapt a workflow that sends a candidate’s existing CV to the vacancy contact when the application enters the agreed proposal stage. Use for stage-triggered CV proposals to one vacancy contact."
---

# Build candidate CV proposals

Confirm the task first. A one-off proposal or incident review does not imply creating a staged automation. Use the recipient, sender and document checks below for those requests and perform only the approved action. For a build, confirm the proposal stage, client recipient, sender, requested document variant and missing-file policy. Inspect the saved workflow, connection and approved template through HireData MCP. Preserve its baseline for an edit. The originating application supplies both the candidate whose document is used and the vacancy whose contact receives it.

Check the current HireData library for a template matching this use case and the requested route. Adapt an inactive copy if its trigger, actions, editable engine and dependencies fit. Rebind the destination connection and resources and reread the copy. Build a fresh draft when the template is unavailable or cannot support the requested workflow.

## Build the inactive draft

1. Verify the application-stage transition and its scope. Resolve the candidate and vacancy contact by the saved relationships. Hold ambiguous or absent recipients. For Carerix, follow [the ATS reference](references/carerix.md).
2. Look up attachments restricted to the candidate and the agreed CV classification. Confirm whether the customer wants ordinary, branded or anonymized material. If selection depends on the latest matching file or on a tie-break, verify the connector can enforce it. Ordering from an example or the presence of a timestamp does not establish selection behavior.
3. Separate verified absence from ambiguity and lookup errors. If the missing-file policy is unknown, ask whether the email must be held or whether a fileless version is permitted. If the document is required, hold the client email before the send step unless a file is verified. If sending without a file was explicitly agreed for the applicable outcome, use accurate fileless copy. Never fall back from an anonymized file to an identified file. Apply recruiter review if requested.
4. Bind the actual file reference to the template’s attachment input. Verify the recipient, selected brand, sender and reply-to independently, candidate and vacancy context, and rendered text. A body link, filename or attachment record ID does not supply the file.
5. Check replay and re-entry against the originating application, proposal stage and requested resend policy. On uncertain delivery, inspect saved outcomes before retrying. Do not add a fallback task or unrelated ATS write unless requested.

## Verify and hand over

Preview the target, attachment and copy, save within approved scope and reread the inactive draft. Use distinct synthetic cases for a unique file, no file, wrong type, conflicting matches, unreadable file and duplicate stage events. Treat a controlled inbox receipt with the intended attachment as stronger evidence than the provider's email-delivery status.

For an existing run, verify the actual recipient and the file value resolved at the send step. Determine whether the saved path can continue after the specific lookup outcome. Reconcile the original delivery before proposing a controlled correction or replay.
