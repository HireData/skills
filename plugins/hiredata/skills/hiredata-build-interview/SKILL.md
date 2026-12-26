---
name: hiredata-build-interview
description: "Build or adapt a two-event workflow that invites a shortlisted candidate to book with the hiring manager, confirms the verified booking and updates the originating application. Use for interview scheduling from shortlist through confirmed booking."
---

# Build interview scheduling

A shortlist authorizes the invitation under the agreed policy. A confirmed booking supplies the time for application updates and confirmations. Keep the originating application ID across both events.

Check the current HireData library for a template matching this use case and the requested route. Adapt an inactive copy if its trigger, actions, editable engine and dependencies fit. Rebind the destination connection and resources and reread the copy. A confirmation-only template can cover the corresponding notice if its trigger and recipient match. Use a fresh booking flow when there is no complete compatible template.

## Build the invitation

1. Use HireData MCP to inspect the workspace, ATS, existing sends, shortlist and booked stages, hiring-manager relationship, and booking provider. Preserve the baseline for edits. Determine which calendar supplies availability and which system already confirms to each participant. Use the wiring for this use case in the ATS skill of the workspace's ATS (for Carerix: skill `hiredata-ats-carerix`, file `references/interview.md`). Where no such skill or file is available, verify the shortlist and booked stages, the appointment relation and the writable interview time through the MCP.
2. Detect entry into the shortlist, including creation in that stage only if agreed. Repeated updates in the same stage must not send another invitation. Link the intended candidate and hiring manager to the exact application and interview round. Pass an application or invitation reference through verified provider metadata or a linked appointment.
3. Hold ambiguous links and any message requiring pending approval. After approval, recheck application eligibility. Send the agreed candidate invitation using the active sender route and verified personal booking link. A click, suggested time or elapsed delay supplies no booking evidence.

## Handle the booking

1. Listen for confirmed booking or the corresponding linked ATS appointment becoming confirmed. Verify the stable booking ID, application association, interviewer, start time and timezone. Check for stale or replayed events and reread the current booking and application before a write. A withdrawn or advanced match must not move backward.
2. Save the confirmed time and stage on the originating application, or verify what the provider already saved and supply only the missing change. Confirm once per intended participant using existing provider notices where they cover the requirement. Promise a calendar event only if the provider creates it or sends an invitation.
3. After a partial failure, verify current writes and delivery state before retrying only the outstanding action. Handle changed and cancelled events when supported. Hold missing associations and report precisely which part fails if the required booking trigger or writable target cannot be verified.

## Verify and hand over

Preview both routes, save approved changes inactive, and reread trigger, recipient, match and date mappings. Check unrelated shortlist edits, click without booking, two applications for one candidate, reschedule and booking replay. Report what still requires an authorized live booking.
