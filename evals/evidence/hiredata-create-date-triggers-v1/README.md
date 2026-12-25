# Evaluation evidence

Each baseline and candidate response came from a fresh Codex session given the same synthetic prompt. The baseline received no proposed skill. The candidate received the proposed workflow and its reference. Output display normalizes trailing whitespace. A separate fresh session reviewed randomized A/B outputs against all six rubric dimensions. These comparisons had no connected tools or customer data. A separate Codex discovery check loaded the eight bundles from a disposable skill directory; no profile installation or Claude host import was performed.

| Eval case | Baseline score | Candidate score | Reviewer |
| --- | ---: | ---: | --- |
| Normal | 9/12 | 9/12 | Blinded Codex review |
| Missing or ambiguous data | 9/12 | 8/12 | Blinded Codex review |
| Safety or invalid input | 7/12 | 10/12 | Blinded Codex review |

[Outputs](outputs.md) and [blinded scores and assignments](review.json). The [synthetic routing check](routing.json) covers six existing prompts under both catalogs and eight new prompts under the proposed catalog.

## Sandbox verification

Carerix QA previews accepted a placement ended before the cutoff and held the exact and blank end values for the ended predicate. The blocking predicate included a current placement ending at evaluation time and a future placement at the inclusive cutoff. The write guard continued for zero related results and held positive or missing results. The lookup preview did not query connected records. These tests used fixed UTC timestamps. A local daylight-saving run, actual daily scheduling, a real lookup failure and the write path were not verified because no native dummy payload could express the required record combinations.
