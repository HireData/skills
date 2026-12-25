---
name: hiredata-create-date-triggers
description: "Build or verify date-relative triggers and scheduled audiences with overlapping related records, missing dates and conflicting writes. Use for placement-based status rules or similarly guarded time windows."
---

# Create date-driven automation triggers

Inspect the saved automation, destination connection and current date/filter capabilities through HireData MCP. Preserve the baseline for an edit. Resolve the date owner, write target, instant versus calendar-day semantics, timezone, inclusive boundaries, empty-date policy and priority when several records qualify. Keep ordinary trigger setup in the shared trigger workflow where available.

## Build a precise audience

1. Choose a date-relative event or scheduled search. Verify which clock and timezone the runtime uses, whether a date-only end includes the whole day, and what happens when a run misses its window or receives a date late. Agree a catch-up cutoff and deduplicate only within the defined occurrence. Keep historical reconciliation distinct from one-time outreach.
2. Express supported source filters in the trigger. Retain a related-record guard where the trigger cannot prove absence or exclusivity. Check actual AND/OR grouping for blank dates; a zero result does not establish that no blanks exist.
3. Calculate the final target value before writing. One ended placement can coexist with a current or future placement for the same candidate. Use mutually exclusive audiences or a prior existence lookup, rather than trusting run order. Check protected statuses and downstream workflows before modifying a value, and skip a write when the intended value is already present. See [placement rules](references/placement-rules.md).
4. Distinguish a successful empty lookup from incomplete results, service failures and access errors. Keep writes inactive if the runtime cannot make that distinction. After a wait or partial write, reread current source records before calculating the remaining action.

## Verify and hand over

Preview the rule and save only authorized inactive edits. Reread timezone, schedule, operators, relationships and target values. Test times before, at and after cutoffs, a local daylight-saving boundary, blank or backfilled dates, overlapping related records, protected statuses, lookup failure and a source date changing after a partial write. Verify source queries independently when a dry run bypasses filters. Report configuration, actual execution and coverage separately.
