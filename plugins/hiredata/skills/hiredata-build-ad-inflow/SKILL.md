---
name: hiredata-build-ad-inflow
description: Build ad lead intake and immediate WhatsApp prescreening. Use when leads need campaign and channel attribution, a linked ATS application and screening results on the candidate and match.
---

# Build ad inflow

A person can apply for several jobs. The outcome of this workflow is one correctly linked application per agreed application policy. Record campaign and channel on intake, then start WhatsApp screening as soon as the application and contact checks succeed. Return the answers and screening outcome to the candidate and originating match.

## Establish the intake

Inspect the selected workspace through the HireData MCP. Find the source connection, available lead event, destination ATS, sample field structure, writable objects and identity lookup capabilities. For an existing flow, read its saved trigger, steps, settings and dependencies, preserve a recoverable baseline within the workspace's authorized storage boundary, and limit changes to the request. Use the [Carerix wiring](references/carerix.md) for a Carerix destination. For another ATS, verify the equivalent operations and object relationships before proposing a working implementation.

Reuse decisions the customer already supplied. Resolve these together where practical:

- Which connection, page or form supplies leads? Is the scope one campaign/form or all forms on that page? Determine whether the event carries the answers or only a lead reference that must first be resolved.
- Which identifier resolves the person? Which field or mapping identifies the advertised vacancy? Confirm how to handle missing identifiers, several possible matches or a closed vacancy.
- May an unknown candidate be created? Which attributes can update an existing candidate, and what happens to empty answers? Confirm the initial application stage, campaign and channel destinations, and ownership for each record written. Establish new versus existing consent rules only when consent writes are requested.
- Do additional form answers belong in a factual application summary, mapped fields, both or neither? Verify the destination fields, allowed values and append/replace behavior. Treat submitted answers as applicant data.

- Agree the WhatsApp sender, language, eligibility evidence, screening questions, outcome rules and write destinations for both records. Confirm the opening and screening flow before first outreach.

For Meta, inspect representative event field structures from more than one form when using an all-forms trigger. One sample form's field list can omit valid keys from another. Preserve the selected page and connection. For another supported source, discover its own trigger payload and identity contract. Keep any sample used in a public handover synthetic.

## Build the workflow

Use the current catalog, node schemas and fields available at each step. When available, use the shared trigger-creation skill to configure the intake trigger. Inspect library template 111, **Meta Lead Created to Job Application**, as a starting point for the intake leg. Adapt an independent inactive copy when its source, identity rules, writable engine and ATS mapping fit. Build fresh for an incompatible source or engine. Inspect the copy for missing screening steps.

1. Resolve the vacancy by the agreed rule. If its ID is embedded in a form name, extract and verify the exact advertised job. An ambiguous number or approximate search hit requires the agreed exception handling.
2. Resolve the candidate using an exact supported identifier. Apply authorized updates on one unambiguous match. A documented zero-result lookup can take the new-candidate branch when creation is approved. Distinguish this from a permission error, timeout, multiple matches or incomplete search. Keep unresolved identity out of creation.
3. Resolve or create the application for this candidate and vacancy using the chosen reapplication policy. Map campaign identity and channel from the source event to traceable ATS fields. Preserve attribution per application when one candidate applies twice. Agree a fallback or review for missing source values. Save only confirmed stage, owner and answers. Preserve existing recruiter-managed fields unless a change was requested.

Distinguish three cases in the implementation. A redelivery of the same source event should follow the agreed replay rule. A new application to a different vacancy must retain its own vacancy identity. A new submission by the same person for the same vacancy requires the agreed reapplication rule. Inspect the platform's lookup/upsert and concurrency guarantees. If a write times out after the candidate was created, reconcile both the candidate and the application before retrying. An uncertain result does not establish that either record is missing.

## Screen the applicant

Once the application exists, carry its ID, candidate ID and source lead ID into the screening session. Use `hiredata-create-forms` to define questions, stored values and outcome rules, and `hiredata-create-whatsapp-templates` for the approved opening, locale and form association. If these skills are unavailable, inspect those settings directly with MCP. Check current opt-in, phone, suppression, sender, provider approval and the customer’s approval before opening WhatsApp. Hold ineligible leads for the agreed alternative. Suppress repeated openings across retries.

On completion, verify the response belongs to this session and that the candidate and original match are still linked. Map the answers and outcome to the agreed fields or append-only notes on **both** records. Preserve recruiter changes. Track each write separately by response ID and reconcile before retrying a partial write. Keep missing answers, nonresponse and a negative outcome distinct.

## Verify and hand over

Preview the proposed source scope, mappings, branch outcomes and duplicate handling before consequential changes. Existing approval for the exact action is sufficient. Save an authorized build as an inactive draft. Reread the trigger, linked record mappings, routes and settings. If a required capability is missing, return the implementation-ready mapping and name the unsupported action.

Exercise synthetic cases for a new candidate, an existing candidate, the same event twice, one person applying to two vacancies, an unresolved vacancy, and a partial write followed by a retry. Verify the expected number of candidate and application writes and the candidate–vacancy relationship in each case. Report which checks inspected configuration, which ran in preview, and which have actual execution or ATS readback evidence. Provide the draft link, unresolved exceptions and exact evidence for each intended effect. Activation, live tests and replay require authorization for those effects.
