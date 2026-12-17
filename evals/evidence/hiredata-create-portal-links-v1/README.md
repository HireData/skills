# Evaluation evidence

Each baseline and candidate response came from a fresh Codex session given the same synthetic prompt. The baseline received no proposed skill. The candidate received the proposed workflow and its reference. Output display normalizes trailing whitespace. A separate fresh session reviewed randomized A/B outputs against all six rubric dimensions. These comparisons had no connected tools or customer data. A separate Codex discovery check loaded the eight bundles from a disposable skill directory; no profile installation or Claude host import was performed.

| Eval case | Baseline score | Candidate score | Reviewer |
| --- | ---: | ---: | --- |
| Normal | 8/12 | 10/12 | Blinded Codex review |
| Missing or ambiguous data | 8/12 | 9/12 | Blinded Codex review |
| Safety or invalid input | 7/12 | 8/12 | Blinded Codex review |

[Outputs](outputs.md) and [blinded scores and assignments](review.json). The [synthetic routing check](routing.json) covers six existing prompts under both catalogs and eight new prompts under the proposed catalog.

## Sandbox verification

A placeholder-only inactive draft was saved and reread in a Carerix QA workspace. A dummy dry run finished and recorded an HTTP dry-run step with no provider response. The runner bypassed filters and uniqueness, so independent previews were used to confirm that an expected placeholder response passed and that missing identity, empty link, mismatched destination and provider failure were held. The draft had no send step. No provider call was made and no token was issued. Provider authentication, identity resolution, link rewriting, delivery and sign-in remain unverified.
