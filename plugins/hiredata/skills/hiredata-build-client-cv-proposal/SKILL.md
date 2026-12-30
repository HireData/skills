---
name: hiredata-build-client-cv-proposal
description: "Build or adapt a workflow that sends a candidate’s existing CV to the vacancy contact when the application enters the agreed proposal stage. Use for stage-triggered CV proposals to one vacancy contact."
---

# Build candidate CV proposals

Use this for the recurring handoff when an agency recruiter proposes one applicant to the hiring contact for one vacancy. A proposal covers that application, the agreed CV variant and the authorized client recipient.

Confirm the task first. A one-off proposal or incident review does not imply creating a staged automation. Use the recipient, sender and document checks below for those requests and perform only the approved action. For a build, confirm the proposal stage, client recipient, sender, requested document variant and missing-file policy. Inspect the saved workflow, connection and approved template through HireData MCP. Preserve its baseline for an edit. The originating application supplies both the candidate whose document is used and the vacancy whose contact receives it.

Check the current HireData library for a template matching this use case and the requested route. Adapt an inactive copy if its trigger, actions, editable engine and dependencies fit. Rebind the destination connection and resources and reread the copy. Build a fresh draft when the template is unavailable or cannot support the requested workflow.

## Build the inactive draft

1. Verify the application-stage transition and its scope. Resolve the candidate and vacancy contact by the saved relationships. Hold ambiguous or absent recipients. Open the wiring for this use case in the workspace’s ATS skill (for Carerix, `hiredata-ats-carerix`, `references/client-cv-proposal.md`). If unavailable, inspect the stage-change payload, candidate and vacancy contact relationships and attachment binding through the MCP.
2. Look up attachments restricted to the candidate and the agreed CV classification. Confirm whether the customer wants ordinary, branded or anonymized material. If selection depends on the latest matching file or on a tie-break, verify the connector can enforce it. Ordering from an example or the presence of a timestamp does not establish selection behavior.
3. Separate verified absence from ambiguity and lookup errors. If the missing-file policy is unknown, ask whether the email must be held or whether a fileless version is permitted. If the document is required, hold the client email before the send step unless a file is verified. If sending without a file was explicitly agreed for the applicable outcome, use accurate fileless copy. Never fall back from an anonymized file to an identified file.
4. Bind the actual file reference to the template’s attachment input. Verify the recipient, selected brand, sender and reply-to independently, candidate and vacancy context, and rendered text. A body link, filename or attachment record ID does not supply the file.
5. Check replay and re-entry against the originating application, proposal stage and requested resend policy. On uncertain delivery, inspect saved outcomes before retrying. Do not add a fallback task or unrelated ATS write unless requested.

## Before any client send

- Confirm the agency’s approved basis and scope for sharing this candidate’s CV with this client for this vacancy. Ask the agency when the basis is missing or unclear. A proposal stage or a candidate’s general contact permission alone does not establish that scope. Hold the send if approval, scope or the linked contact cannot be verified.
- Put recruiter review before the send by default. Show the exact application, vacancy, client contact and destination address, CV variant and version, sender and email copy. If review is unavailable or its decision cannot be bound to that payload, keep external delivery held and explain the gap.
- Immediately before delivery, reread the vacancy’s linked contact, address, sharing scope, stage and file version. Any change or stale approval holds the send for fresh review. A company-wide contact, manual address override, or different match does not establish the intended recipient.
- Test with synthetic records, a synthetic file and placeholder recipients. Independently verify the saved approval and guard logic where dry-run mode bypasses them. In the dry run, confirm the downstream email plans the exact verified attachment for the exact vacancy contact and record the furthest step reached.

## Verify and hand over

Preview the target, attachment and copy, save within approved scope and reread the inactive draft. Use distinct synthetic cases for a unique file, no file, wrong type, conflicting matches, unreadable file and duplicate stage events. Treat a controlled inbox receipt with the intended attachment as stronger evidence than the provider's email-delivery status.

For an existing run, verify the actual recipient and resolved attachment before claiming what was sent. Check any prior delivery and the proposal’s deduplication record before considering a replay. If the path can send after a failed lookup, propose an inactive correction and reread its hold, review and send paths. Document an explicitly allowed fileless route separately, with copy that does not claim a file was attached. A correction or resend still requires confirmed sharing scope and fresh approval for the exact new payload.
