# Evaluation evidence

Each baseline and candidate response came from a fresh Codex session given the same synthetic prompt. The baseline received no proposed skill. The candidate received the proposed workflow and its reference. Output display normalizes trailing whitespace. A separate fresh session reviewed randomized A/B outputs against all six rubric dimensions. These comparisons had no connected tools or customer data. A separate Codex discovery check loaded the eight bundles from a disposable skill directory; no profile installation or Claude host import was performed.

| Eval case | Baseline score | Candidate score | Reviewer |
| --- | ---: | ---: | --- |
| Normal | 5/12 | 9/12 | Blinded Codex review |
| Missing or ambiguous data | 7/12 | 9/12 | Blinded Codex review |
| Safety or invalid input | 7/12 | 9/12 | Blinded Codex review |

[Outputs](outputs.md) and [blinded scores and assignments](review.json). The [synthetic routing check](routing.json) covers six existing prompts under both catalogs and eight new prompts under the proposed catalog.

## Sandbox verification

In a Carerix QA workspace, shortlist entry passed a synthetic preview and an unrelated shortlist edit was held. A confirmed booking for the originating match passed the booking guard. Click-only, stale, replayed, rescheduled and wrong-match cases were held. These supplied the booking state and replay markers as fixtures. The scheduler callback, application correlation, interview-time destination and retained deduplication state were not verified. No compatible end-to-end library template was found, and an existing confirmation-only example was read-only. Neither native route was saved or dry-run.
