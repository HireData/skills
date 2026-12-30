# Evaluation evidence

Each baseline and candidate response came from a fresh Codex session given the same synthetic prompt. The baseline received no proposed skill. The candidate received the proposed workflow and its reference. Output display normalizes trailing whitespace. A separate fresh session reviewed randomized A/B outputs against all six rubric dimensions. These comparisons had no connected tools or customer data. A separate Codex discovery check loaded the eight bundles from a disposable skill directory; no profile installation or Claude host import was performed.

| Eval case | Baseline score | Candidate score | Reviewer |
| --- | ---: | ---: | --- |
| Normal | 8/12 | 9/12 | Blinded Codex review |
| Missing or ambiguous data | 7/12 | 8/12 | Blinded Codex review |
| Safety or invalid input | 8/12 | 9/12 | Blinded Codex review |

[Outputs](outputs.md) and [blinded scores and assignments](review.json). The [synthetic routing check](routing.json) covers six existing prompts under both catalogs and eight new prompts under the proposed catalog.

Narrowed cutoff changes to the invitation path after the reviewer found that a stage transition could wrongly block unrelated progression. Confirm the authoritative scale and test the boundary before contact.

## Sandbox verification

A three-step inactive Carerix Match draft was saved and reread with zero builder issues. An external-record dry run used a previously labeled synthetic QA Match after its placeholder contact data was verified. It finished, scored a mock CV 80/100, and planned a note tied to the exact triggering Match. Separate saved-filter previews rejected 79 and accepted 80, and an independent test held the route when CV evidence was absent. The test used a manual Match entry and covered score/writeback simulation. The new-application event and WhatsApp invitation remain unverified. The run sent nothing and performed no ATS writes.
