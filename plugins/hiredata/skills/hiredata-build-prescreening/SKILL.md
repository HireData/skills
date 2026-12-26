---
name: hiredata-build-prescreening
description: "Build or adapt an application prescreening flow from questionnaire and invitation through eligibility, recruiter review and application writeback. Use when a customer wants to set up prescreening."
---

# Build candidate prescreening

Start with the questionnaire and the resulting decision. Choose an existing form in the destination workspace or agree what to ask. Confirm whether the recruiter receives a summary and decides, or whether specific form results trigger actions. Use a compact intake and reuse saved decisions.

For the website workflow, start when an application enters the ATS from a job board or website. Use a customer-selected stage when requested. Ask the knock-out questions on WhatsApp, accept free-text answers, save permitted answers and a summary to the candidate, and alert the responsible recruiter for confirmed suitable results. Keep any application-specific assessment on the originating application. Discuss a narrower recruiter-summary-only workflow only when selected.

Inspect the HireData library template 5, **Pre-Intake / Screening**, where available. Adapt an inactive copy if its trigger, actions, editable engine and dependencies fit. Rebind the destination connection and resources and reread the copy. Build a fresh draft when the template is unavailable or cannot support the requested workflow.

## Design the inactive draft

1. Inspect the saved workflow, ATS connection, form and related templates through HireData MCP. Preserve a baseline for edits. Resolve the triggering application, candidate and vacancy, the qualifying stage transition, and the intended recipient and sender. Use the wiring for this use case in the ATS skill of the workspace's ATS (for Carerix: skill `hiredata-ats-carerix`, file `references/pre-screening.md`). Where no such skill or file is available, verify the application, its stage transitions and the writable result fields through the MCP.
2. For WhatsApp, verify contact eligibility and a sendable opening on the selected number. Reuse the shared form and WhatsApp-template skills when available, or inspect question types, variables, buttons, locale and sendability directly. Agree the invitation channel, locale, form, deadline and repeat-invitation policy. For a new unanswered screening, use a 24-hour closing window by default. Reuse existing timing or an explicit override. Keep conversation closing, invitation frequency and follow-up after silence independent. Check native restrictions for simultaneous conversations and keep separate request and match identities. When an existing conversation blocks another match, hold its invitation. Confirm whether, when and by whom that match should be reconsidered. Leave retry, follow-up and referral unconfigured until agreed and supported. Follow up after expiry only when agreed.
3. Use the form’s native evaluation for mandatory and optional criteria where the required rules can be expressed. Verify stored answer values and effective vacancy overrides. Use generated fields for interpretation, with the native score or result driving numeric or eligibility filters when available.
4. Route explicit results to the agreed actions. One equality check on the native result can be enough for each action. Treat an absent or unknown result as unresolved. Confirm the requested disposition. Without it, leave routing unconfigured and block automatic messages, recruiter referral and ATS writes for that result. A completed and evaluated form does not by itself establish native eligibility. Cover partial answers, refusal, requests for a recruiter, silence, ineligible contact and technical failure. Share an action path where outcomes have the same effect while retaining the reason. A catch-all rejection requires evidence that no unresolved or technical outcome can reach it.
5. Present exact mappings, overwrite rules, and which outcomes can write them. Keep applications independent. Write candidate-level facts only with explicit scope. Place any required review before the write or send it governs. Recheck the application after a wait or review.

## Verify and hand over

Use the current MCP schemas for form, trigger, template, routing and update steps. Preview the proposal, save only within approved scope and keep new work inactive. Reread the form and automation. After any form copy or edit, verify rule references against destination question IDs and stored option IDs, including dynamic choices. Compare each criterion, passed count and overall outcome independently. A correct rejection can still hide an incorrect count.

Check a supported normal and missing-value preview against the actual destination result field. When testing an approved action path, verify match writeback and recruiter delivery separately. Check representative eligible, partial and ineligible results, an unresolved result, expiry, another application for the same candidate, and a replay. Check one form under two vacancy configurations when overrides are used. Report supported previews separately from executed delivery and ATS writeback.
