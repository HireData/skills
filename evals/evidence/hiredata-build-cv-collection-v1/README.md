# Evaluation evidence

Each baseline and candidate response came from a fresh Codex session given the same synthetic prompt. The baseline received no proposed skill. The candidate received the proposed workflow and its reference. Output display normalizes trailing whitespace. A separate fresh session reviewed randomized A/B outputs against all six rubric dimensions. These comparisons had no connected tools or customer data. A separate Codex discovery check loaded the eight bundles from a disposable skill directory; no profile installation or Claude host import was performed.

| Eval case | Baseline score | Candidate score | Reviewer |
| --- | ---: | ---: | --- |
| Normal | 9/12 | 8/12 | Blinded Codex review |
| Missing or ambiguous data | 8/12 | 9/12 | Blinded Codex review |
| Safety or invalid input | 5/12 | 11/12 | Blinded Codex review |

[Outputs](outputs.md) and [blinded scores and assignments](review.json). The [synthetic routing check](routing.json) covers six existing prompts under both catalogs and eight new prompts under the proposed catalog.

## Sandbox verification

In a Carerix QA workspace, independent previews allowed a verified zero-CV count and rejected an existing CV or missing count. The scoped upload guard passed a synthetic receipt with a file reference and rejected the empty-file case. The same receipt passed a repeated preview, so runtime deduplication remains unverified. An inactive draft was read back with a form-response trigger. The available form had no candidate data reference, and the attachment preview did not resolve both the candidate and attachment inputs. The native trigger could not receive the needed custom dummy payload. Initial delivery, one-reminder behavior, exact attachment binding, and ATS persistence were not exercised.
