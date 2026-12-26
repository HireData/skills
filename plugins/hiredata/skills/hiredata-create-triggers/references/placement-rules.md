# Placement status rules

The following predicates illustrate a single priority policy. Use confirmed business choices and current field discovery in the destination ATS.

- Current is start at or before the evaluation time and end at or after it. If a blank end explicitly means ongoing, include the blank within the grouped end predicate.
- Near future is start after the evaluation time and at or before the cutoff, with a coherent date range. A rolling interval and a local calendar-day window are different.
- An ongoing placement wins over a near-future placement; both can block resetting the candidate to available. Verify the customer's scope for future placements beyond the cutoff and candidates with no placement history.
- Scope a blocking lookup by the candidate relationship of the triggering placement. Read one verified existence result if that is all the write requires. Loop only for per-record computation or effects.

Test current plus upcoming, ended plus current, exactly at the future cutoff, a blank end, and a permission failure with no output. When the target uses date-only values, verify the source representation and timezone before writing a comparable timestamp.
