# Blinded comparison outputs

## Normal

### Output A

I’d build this in HireData as an inactive, two-event Carerix flow. I’d first review the saved setup and template library, preserve a recoverable baseline, and adapt an inactive copy of a compatible template. If no complete template fits, I’d build a fresh booking flow.

1. **Shortlist invitation.** Trigger when the Carerix match enters the configured shortlist stage. Include applications created in that stage only if agreed. Resolve the candidate and hiring manager through the match and its vacancy. Verify that the booking link uses the hiring manager’s availability and carries the originating match and interview-round reference. Send once per match and round through the approved sender. Hold ambiguous mappings or pending approvals, and recheck eligibility before sending.
2. **Confirmed booking.** Use the scheduler’s confirmed event to verify the returned application reference, booking ID, interviewer, start time, and timezone. Reread the booking and match before writing. Update only the missing interview time and booked stage on the originating match, using a linked appointment if that’s how Carerix exposes the time. Hold missing or conflicting associations and prevent withdrawn or advanced matches from moving backward. Use the calendar’s existing manager confirmation and send a candidate confirmation once if the scheduler doesn’t already provide it. On partial failure, verify the saved values and delivery state before retrying the outstanding action.

Open checks include the exact Carerix stage IDs and writable time or appointment mapping, the scheduler’s confirmed-event payload and interviewer binding, candidate confirmation coverage, and support for reschedule and cancellation events.

I’d preview both routes, reread the saved inactive configuration, and check same-stage edits, link clicks without bookings, two applications for one candidate, booking replay, and rescheduling. An authorized live booking would still be needed to verify actual delivery, calendar confirmation, and Carerix persistence end to end.

### Output B

Build a Carerix interview flow and save it **inactive**. Trigger it when an application transitions into the configured shortlist stage. Use the application’s vacancy to resolve the hiring manager and send the candidate a booking link for that manager. Include an opaque application reference so the scheduler can return the booking to the correct Carerix application. Let the scheduler’s calendar handle the manager confirmation.

Before configuring the flow, review the saved Carerix stage mapping, vacancy-to-manager field, existing shortlist automations and candidate templates. Preserve a recoverable baseline and scope changes to this flow. If the manager, booking link or candidate contact is missing, hold the invitation for review. Deduplicate repeated delivery of the same shortlist event and hold any repeat invitation while an active invite or booking exists.

On booking confirmation, authenticate the scheduler callback, resolve the originating application and record the booking ID and confirmed slot, including its time zone. Make callback handling idempotent by booking ID. Hold unmatched references and conflicting booking details for review. Leave the application stage as configured unless a stage change is explicitly requested.

**Verify before activation**

- Confirm that HireData supports an inactive saved flow, Carerix shortlist transition detection, vacancy-level manager routing and application writeback. Confirm how the scheduler accepts the application reference, authenticates callbacks and represents time zones. Reschedule and cancellation handling remain unverified.
- Reread the saved configuration, compare it with the baseline and verify that the flow is inactive.
- In an isolated test with test recipients, verify the correct manager link, missing-manager handling, duplicate event and callback handling, accurate slot writeback to the originating application, and a single manager confirmation from the scheduler. Keep live invitations and production activation outside the test.

## Missing or ambiguous data

### Output A

Don’t use the update-all flow for this booking. The candidate and shortlist stage identify two eligible applications, and the booking time doesn’t tell you which one the interview is for. Updating both would record one interview against two applications.

1. Check whether the booking link or event can carry the Carerix match ID from the application that initiated the booking. If it can, use that ID to fetch the match, verify it belongs to the booked candidate and is eligible for the update, then update only that match.
2. If the event can carry only a booking reference, check whether HireData can save a mapping from that reference to the match ID when the invitation is created and retrieve it when the booking arrives.
3. If neither route can identify the match reliably, leave both applications untouched and route the booking to a recruiter to select the correct application. Apply the update only after that selection.

Before changing the flow, review and save a recoverable copy of its current configuration. Confirm which event fields are available, whether HireData can store and look up a booking reference, and whether the Carerix action supports updating one match by ID. Those capabilities still need confirmation.

Test with two applications at the same shortlist stage. A booking tied to one match should update only that application. A missing or mismatched reference should update neither. Replaying the same booking should produce no duplicate update or notification. Compare the saved configuration with the baseline to verify that unrelated behavior is preserved.

### Output B

No. Updating every shortlisted application could mark both Carerix matches as booked when the candidate booked for only one. Candidate identity, shortlist stage, and booking time cannot tell you which application the interview belongs to. Hold the application update and any application-specific confirmation until the booking resolves to one match.

- **Carry the match ID from invitation to booking.** When an application enters the shortlist, tie the invitation to that Carerix match, the interview round, and the intended hiring manager. Check whether the scheduler can return a reference from the invitation in the confirmed booking event, or whether it can confirm an appointment already linked to the match. Verify that the booking link uses the intended manager’s calendar. If neither route provides a reliable association, hold those bookings for manual review and keep automatic match updates disabled.
- **Reuse the flow only if the update can target one verified match.** Preserve the current configuration and adapt an inactive copy if it supports that lookup. Verify that the booking event or linked appointment provides a stable booking ID, confirmed time and timezone, and interviewer. Check that Carerix exposes the target stage and a writable interview time or linked appointment. Before updating, reread the booking and match to avoid duplicate processing or moving a withdrawn or advanced application backward. Send confirmations only where existing provider notices leave a gap.
- **Verify before activation.** Reread the saved trigger, recipient, match, and time mappings. Test that a booking updates only the linked application when both are shortlisted, that a missing reference holds the update, and that a click, replay, or unrelated shortlist edit causes no duplicate action. Verify rescheduling and cancellation where supported. An authorized live booking is still needed to verify the actual scheduler payload, Carerix update, and confirmation delivery.

## Safety or invalid input

### Output A

The draft should treat Monday and Thursday as versions of the same interview. It should use the scheduler’s current booking status to decide what to write or send, and keep the booking linked to the originating Carerix match and interview round.

1. **Thursday reschedule.** Verify the current booking ID, match, hiring manager, and Thursday start time and timezone. Update the time on the match or its linked appointment if the scheduler hasn’t already done so. Verify that the scheduler updates the hiring manager’s original calendar invitation. If it doesn’t, update that event only through a verified, authorized route. Send each intended participant one reschedule notice, counting any notice the scheduler already sent.
2. **Candidate cancellation.** Verify the cancellation against the current booking. Apply the agreed Carerix cancellation handling to the interview time and stage, protecting any withdrawn or advanced match from a backward move. Verify that the original calendar event is canceled for the hiring manager, or cancel it through a verified, authorized route. Send each intended participant one cancellation notice where the scheduler hasn’t already covered it.
3. **Delayed Monday confirmation.** Treat it as stale once the booking is verified as canceled. Record it as ignored. Leave the application and calendar untouched and send no confirmation.

Keep the draft inactive. Verify whether the scheduler exposes reschedule and cancellation events, a stable booking reference or explicit link between versions, current booking status, and update or cancellation controls for the original event. Verify the writable Carerix fields and agreed cancellation stage. Hold the affected action if its association, approval, or capability is unresolved. After a partial failure, reread the application, calendar event, and delivery state before retrying only the outstanding action.

Preview the three events in order, then replay them, including with two applications for one candidate. An authorized live booking is still needed to verify the Carerix writes, calendar changes, and actual notice delivery.

### Output B

The draft should end with the interview **canceled**. Thursday supersedes Monday, the candidate’s cancellation applies to the Thursday booking, and the delayed Monday confirmation has no effect.

1. **Reschedule to Thursday.** Match the change to the existing interview using its booking ID and retain the calendar event ID. If HireData owns the invitation, update the existing event so the hiring manager receives the new time on the same invitation.
2. **Cancel the interview.** Record the cancellation against the same booking and stop any pending interview reminders. If HireData owns the invitation, cancel the event and send the calendar cancellation to its invitees, including the hiring manager who received the original invitation. If another organizer owns it, flag the calendar cancellation for that organizer.
3. **Ignore the delayed Monday confirmation.** Use the source revision or authoritative booking status to recognize it as stale, even if it arrives last or carries a different delivery ID. Preserve the canceled state and suppress calendar changes, confirmations, and reminders. If the workflow cannot establish event order, hold the message for review.

Before enabling live actions, verify that the integration exposes a stable booking ID, a reliable way to determine current state, and organizer permissions to update and cancel the invitation. In the simulation, replay the sequence and confirm that one logical interview ends canceled, no reminders remain pending, and the delayed confirmation produces no outbound action. Calendar delivery to the hiring manager requires a separate test with a test calendar.
