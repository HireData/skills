# Evaluation evidence

Each baseline and candidate response came from a fresh Codex session given the same synthetic prompt. The baseline received no proposed skill. The candidate received the proposed workflow and its reference. Output display normalizes trailing whitespace. A separate fresh session reviewed randomized A/B outputs against all six rubric dimensions. These comparisons had no connected tools or customer data. A separate Codex discovery check loaded the eight bundles from a disposable skill directory; no profile installation or Claude host import was performed.

| Eval case | Baseline score | Candidate score | Reviewer |
| --- | ---: | ---: | --- |
| Normal | 7/12 | 8/12 | Blinded Codex review |
| Missing or ambiguous data | 6/12 | 8/12 | Blinded Codex review |
| Safety or invalid input | 4/12 | 7/12 | Blinded Codex review |

[Outputs](outputs.md) and [blinded scores and assignments](review.json). The [synthetic routing check](routing.json) covers six existing prompts under both catalogs and eight new prompts under the proposed catalog.

Added explicit one-off and incident handling after the first reviewer found a one-time request could be converted into a staged automation. Added verification of the original recipient and resolved attachment.

## Sandbox verification

In a Carerix QA workspace, independent previews distinguished the proposal stage, required a change marker in the preview fixture, and blocked missing or incorrectly classified files. A preview with an explicit stage-change marker passed, while the changed-target selector alone passed a fixture that lacked that marker. Saved event behavior remains unverified. Attachment schema discovery exposed candidate ownership, document type and file output. No verified synthetic storage-backed CV and matching template were available, so file selection, recipient and attachment binding in an email, and end-to-end execution were not verified. The inactive trigger-only draft was read back.
