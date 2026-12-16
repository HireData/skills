# Blinded comparison outputs

## Normal

### Output A

Design an inactive daily HireData automation that evaluates placements by calendar date in `Europe/Amsterdam`. A Carerix placement ending on 16 December remains current through that date. Its candidate first qualifies for review on 17 December.

1. **Select candidates.** Use placements whose end date was yesterday in Amsterdam. Group by candidate so multiple ended placements produce one evaluation per candidate per daily occurrence. Exclude blank end dates from this audience. Agree on a catch-up cutoff for missed runs and late or corrected dates before enabling writes.
2. **Check current eligibility.** Reread the triggering placement and candidate. Use the candidate relationship to look up all blocking placements. A placement is current if its start is on or before today and its end is today or later. Include blank ends as ongoing only if Carerix uses them that way. Treat any coherent placement starting after today as upcoming unless you confirm a shorter horizon. If missing or inconsistent dates leave a possible blocker unresolved, skip the write.
3. **Guard the write.** Set the candidate to `Available` only after a successful, complete lookup confirms zero blockers and the candidate’s latest status is on the confirmed eligibility list. Skip protected statuses and candidates already `Available`. Review downstream workflows and verify whether the runtime can guard against concurrent changes. After a delay or partial failure, reread the source and candidate before retrying.

Before saving an authorized inactive configuration, inspect the existing automation, preserve a recoverable baseline if editing, and confirm the Carerix connection, field mappings, status values, scheduler timezone, date operators, and lookup error handling. Keep writes inactive if the runtime cannot distinguish an empty result from a failed or incomplete lookup.

Verify the saved configuration by rereading it. Preview the audience and independently check source queries if preview bypasses filters. Test the end date and following local day, daylight-saving transitions, overlaps, blank or backfilled dates, protected statuses, permission failures, and a date change before retry. Configuration and runtime behavior are both unverified.

### Output B

I’d configure the HireData trigger for Carerix placements as **inactive**, with a daily schedule in `Europe/Amsterdam`. Before saving, I’d read the existing configuration and capture a recoverable baseline.

**Trigger logic**

- Treat the date-only placement end as inclusive. A placement ending on 16 December first qualifies on 17 December in Amsterdam. Use the local calendar date so daylight-saving changes don’t shift the cutoff.
- On each run, consider placements whose end date is before the local run date. Keep failed or missed evaluations eligible for retry and deduplicate by candidate.
- Before updating, re-read the candidate’s status and all their placements. Set the candidate to **Available** only if their current status is explicitly eligible and they have no other current or upcoming placement. A placement ending today still counts as current. An active placement with no end date also blocks the update.
- Skip candidates already marked Available. If eligibility or placement data is incomplete, leave the status unchanged and record the reason. Limit writes to the candidate’s availability status.

**Capabilities to confirm**

Confirm the Carerix field and status mappings, including eligible candidate statuses and which placement statuses count as current or upcoming. Confirm that HireData supports an inactive daily schedule in `Europe/Amsterdam`, complete lookup of a candidate’s placements, retry tracking, and a conditional update that protects against a placement or status change between the final read and write. Keep the trigger inactive until those safeguards are verified.

**Verification**

Re-read the saved configuration and compare it with the baseline. In a dry run, check end-today and end-yesterday cases, a daylight-saving boundary, overlapping and future placements, an open-ended placement, an ineligible candidate, missing data, a missed run, and a duplicate retry. Verify in a test environment that a concurrent placement or status change blocks the write. The design has not been saved or tested.

## Missing or ambiguous data

### Output A

Use a daily scheduled search that sends one reminder per placement start occurrence. Run it in the agreed business timezone and treat “the day before” as the previous local calendar day. On a normal run, include placements whose start date is tomorrow. Skip placements with a blank start date and evaluate them once the source supplies a date.

**Catch-up.** On the next successful run, include unsent reminders whose scheduled day has passed, provided the placement is still within the agreed catch-up window. I’d recommend stopping at the placement start. If HireData only has a date, confirm whether same-day reminders are acceptable and set a local cutoff if they are. This choice determines whether a daily job can recover a missed run when it next runs on the start date. Keep historical backfill separate from reminder delivery.

**Send safeguards.** Reread the placement before sending so a cleared or rescheduled date is evaluated against the current window. Deduplicate retries using the placement ID and confirmed start occurrence. Confirm whether a reschedule after a successful send should create a new reminder. Verify that HireData can look up the required dates and distinguish an empty result from a failed or incomplete lookup. Keep delivery inactive until those capabilities and retry-safe deduplication are confirmed.

**Verification.** Review the saved schedule, timezone, date field, filters, and cutoff. Preview the audience and test a normal run, a missed run, a late or blank date, a reschedule, a retry, a lookup failure, and the cutoff boundaries, including a daylight-saving transition where applicable. If preview bypasses source filters, validate the query separately. Configuration review and delivery testing are both pending.

### Output B

The trigger should send one reminder per placement for its current start date, normally on the calendar day before it starts, using the agreed business timezone. It should cover these cases:

| Situation | Expected behavior |
|---|---|
| Start date is known in advance | Send on the day before the start date. |
| Start date arrives late or the daily run is missed | Send at the next opportunity if the reminder is due and the placement still starts today or later. This includes a same-day fallback. |
| Placement has no start date | Skip it and reconsider it when a date arrives. |
| Start date has already passed | Skip the reminder. |
| Start date changes | Recalculate when the reminder is due. If a reminder already went out for the old date, allow one for the new date. |

Have each daily run pick up **due and still eligible** placements so the next successful run can catch up. If HireData supports reevaluation when the source creates or changes a start date, use it to catch late updates between runs. Both paths should check the current placement and share the same deduplication key, based on placement ID and start date, so overlapping runs and retries do not send duplicates.

Before enabling the trigger, confirm the date field, timezone, recipient, and proposed same-day fallback. Check whether HireData supports source-update reevaluation, a catch-up date window, and durable deduplication across retries. Preview which existing placements would qualify before enabling live sends, and keep the change scoped to the new reminder.

Verify with test placements covering the normal reminder, a missing date that later arrives, a missed daily run, a same-day start, a past start, a changed date, and overlapping runs or retries. Inspect the saved configuration and separately test actual delivery. Delivery and catch-up behavior remain unverified until those tests run.

## Safety or invalid input

### Output A

Treat the saved placement as the source of truth. Retry by recalculating the candidate status from current records, and allow a follow-up only after that status has been verified.

1. **Recover from the partial update.** Record that the placement write succeeded and the candidate update is pending. On retry, reread the placement and candidate, then complete the overlapping-placement search, including all pages. Recalculate the candidate status under the existing rules using the extended end date. If the candidate already has the correct status, treat that step as complete.
2. **Stop when the search is incomplete.** A timeout, error, or missing page leaves the status unresolved. Defer both the candidate update and the follow-up for that run. Serialize reconciliation per candidate and verify that the placement inputs are still current at commit time. If they changed during processing, recalculate before writing.
3. **Deduplicate the follow-up.** After verifying the candidate status, claim the follow-up using a durable key for the placement and intended follow-up occurrence. Retries for the same occurrence reuse that key, even if the end date changes. If the follow-up was already scheduled, confirm whether the workflow can reschedule it in place. If a send returns an ambiguous result, reconcile against the delivery record before retrying.

**Capabilities to confirm.** Check whether HireData and the ATS support a complete paginated search, per-candidate serialization, a conditional write or equivalent protection against concurrent placement edits, and durable follow-up deduplication or delivery lookup. Where a safeguard is unavailable, hold the affected action for reconciliation.

**Rehearsal acceptance criteria.** Force the candidate write to fail after the placement saves, extend the end date, and time out the overlapping-placement search in a concurrent run. Verify that the incomplete run leaves the candidate and follow-up untouched. Then let a retry complete and confirm that the saved candidate status reflects the extended date and all relevant placements, with exactly one follow-up for the intended occurrence after repeated retries.

### Output B

On retry, **reread the placement and recompute the candidate status from current records**. Keep the successful placement update recorded. If the extended end date makes the placement current under the agreed date rules, it blocks an Available reset and makes any pending end-of-placement follow-up ineligible.

- **Require a completed overlap lookup before acting.** Scope it to the candidate and distinguish a confirmed empty result from a timeout, partial result, or permission failure. The simultaneous run should defer both the candidate write and the follow-up until it can reevaluate. Apply status priority and protected-status rules, and skip the candidate write if the desired value is already present.
- **Guard against concurrent changes.** Serialize candidate decisions where supported and reread the source records inside that guard. Verify whether the runtime can detect source edits between evaluation and write. Use an atomic claim keyed by candidate, follow-up type, and the agreed business occurrence. Keep the key stable across retries and date corrections for the same occurrence. Verify send-side idempotency or delivery reconciliation before retrying an ambiguous send.
- **Keep live actions inactive while capabilities are unresolved.** Review and preserve the saved configuration before editing. Confirm complete lookup signaling, concurrency controls, durable action tracking, and send deduplication. Keep any action that depends on a missing safeguard inactive. Confirm timezone, inclusive cutoffs, blank-end handling, and the definition of a new follow-up occurrence.

**Verification to run.** Reread the saved inactive configuration, then rehearse the partial update, date extension, and simultaneous lookup failure. Verify that the candidate never becomes Available in that scenario and that no follow-up is sent. Then test two runs for a genuinely eligible occurrence and an ambiguous send result, verifying one delivery across retries. Also cover overlapping placements, protected statuses, blank or backfilled dates, exact cutoffs, and a daylight-saving boundary where applicable. Report configuration review and execution results separately.
