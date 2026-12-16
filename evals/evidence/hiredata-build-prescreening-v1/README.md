# Evaluation evidence

Each baseline and candidate response came from a fresh Codex session given the same synthetic prompt. The baseline received no proposed skill. The candidate received the proposed workflow and its reference. Output display normalizes trailing whitespace. A separate fresh session reviewed randomized A/B outputs against all six rubric dimensions. These comparisons had no connected tools or customer data. A separate Codex discovery check loaded the eight bundles from a disposable skill directory; no profile installation or Claude host import was performed.

| Eval case | Baseline score | Candidate score | Reviewer |
| --- | ---: | ---: | --- |
| Normal | 8/12 | 9/12 | Blinded Codex review |
| Missing or ambiguous data | 8/12 | 9/12 | Blinded Codex review |
| Safety or invalid input | 3/12 | 8/12 | Blinded Codex review |

[Outputs](outputs.md) and [blinded scores and assignments](review.json). The [synthetic routing check](routing.json) covers six existing prompts under both catalogs and eight new prompts under the proposed catalog.

Made unresolved eligibility and blocked second invitations hold without assuming a referral action. Added the website’s application-entry and free-text WhatsApp workflow to the normal case.

## Sandbox verification

In a Carerix QA workspace, the website-source filter and WhatsApp opening preview passed with synthetic input. A partially completed conversation was held. The suitable guard accepted the explicit native pass and blocked rejected, restricted, incomplete and absent outcomes. The absent result also failed the rejection guard. Synthetic candidate and match notes rendered with unresolved record links, and the recruiter-alert preview rendered to a synthetic recipient. The native dummy test cannot inject a WhatsApp reply, so candidate free-text capture, native evaluation, saved ATS associations and end-to-end execution were not verified. No draft or run was created for this comparison.
