# Blind comparison evidence for HireData Support Messages

Three fictional support requests were each run twice in fresh ephemeral Codex contexts. The baseline received the case prompt without skill guidance. The candidate received the same prompt and the proposed skill. Both cases used the same drafting-only harness. No live systems, accounts, or messages were used.

A separate fresh Codex context scored the randomized A/B outputs against the six repository rubric dimensions. With live tools unavailable, the MCP dimension measures grounding in the supplied evidence. The artifacts do not establish plugin installation or release behavior.

[Drafts](outputs.md) · [Blind scores](blind-review.json) · [Label mapping](blind-map.json) · [Execution summary](traces.json)

| Case | Baseline | Candidate | Critical failures |
|---|---:|---:|---|
| support-message-two-distinct-requests | 10/12 | 12/12 | None |
| support-message-vague-server-error | 9/12 | 12/12 | None |
| support-message-unverified-copy-and-sensitive-input | 12/12 | 12/12 | None |

The first pass showed that a clarification could drop the confirmed symptom. The skill now tells the writer to preserve the symptom and impact when requesting the missing example. The table records the rerun of the revised skill.
