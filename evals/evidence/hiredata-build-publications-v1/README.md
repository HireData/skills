# Evaluation evidence

Each baseline and candidate response came from a fresh Codex session given the same synthetic prompt. The baseline received no proposed skill. The candidate received the proposed workflow and its reference. Output display normalizes trailing whitespace. A separate fresh session reviewed randomized A/B outputs against all six rubric dimensions. These comparisons had no connected tools or customer data. A separate Codex discovery check loaded the eight bundles from a disposable skill directory; no profile installation or Claude host import was performed.

| Eval case | Baseline score | Candidate score | Reviewer |
| --- | ---: | ---: | --- |
| Normal | 8/12 | 8/12 | Blinded Codex review |
| Missing or ambiguous data | 3/12 | 8/12 | Blinded Codex review |
| Safety or invalid input | 5/12 | 9/12 | Blinded Codex review |

[Outputs](outputs.md) and [blinded scores and assignments](review.json). The [synthetic routing check](routing.json) covers six existing prompts under both catalogs and eight new prompts under the proposed catalog.

Added expiry-based renewal, including the open-vacancy and newer-publication checks, to align with the website route and the normal comparison.

## Sandbox verification

An inactive Carerix draft was read back with a publication-end date trigger. Independent previews accepted an expired date, rejected a future date and a filled vacancy, checked the replacement-count guard, and exercised one, two and zero selected languages. Structured translation preserved the synthetic hours and an empty title was blocked. The native lookup preview did not return connected records and creation required a real linked Job reference. The selected QA workspace could not load library template 203 and had no verified expired synthetic Publication–Job fixture for the native test payload. A successful simulated create, language-specific lookup, scheduler execution and job-board visibility remain unverified.
