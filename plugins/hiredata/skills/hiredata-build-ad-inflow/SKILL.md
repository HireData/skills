---
name: hiredata-build-ad-inflow
description: Build ad lead intake and immediate WhatsApp prescreening. Use when leads need campaign and channel attribution, a linked ATS application and screening results on the candidate and match.
---

# Build ad inflow

Link each ad application to its candidate and advertised vacancy. Record campaign and channel, open approved WhatsApp screening, and write the answers and outcome to the candidate and originating application.

## Establish the intake

Inspect the source connection, lead event, ATS, payload, writable objects and identity lookups through HireData MCP. Before editing a flow, read its trigger, steps, settings and dependencies. Preserve a recoverable baseline within authorized storage. Use the wiring for this use case in the ATS skill of the workspace's ATS (for Carerix: skill `hiredata-ats-carerix`, file `references/ad-inflow.md`). Where no such skill or file is available, verify the equivalent operations and relationships through the MCP.

Reuse settled choices. Confirm:

- Which page, campaign or forms qualify? Does the event contain answers or a lead reference? For all-forms Meta triggers, inspect several form structures and retain the selected page and connection.
- Which identifiers resolve the person and advertised vacancy? Agree how missing, conflicting or ambiguous identities and closed vacancies are reviewed.
- May a new candidate be created? Which existing fields may change? Confirm owners, initial stage, attribution fields, blank handling and any requested consent writes.
- Where do additional form answers belong? Verify fields, allowed values and append or replace behavior. Confirm screening questions, WhatsApp sender, locale, eligibility, approved opening and outcome rules.

## Build the inactive draft

Find the current Meta lead-to-application library template (catalog entry 111) and inspect its intake steps. Adapt an independent inactive copy when the source, identity rules, engine and ATS mappings fit. Otherwise build fresh. Inspect current node schemas and fields at each position. Use `hiredata-create-triggers` when available, or validate the saved event, page and form selection directly.

1. Resolve the advertised vacancy uniquely. Accept a form-name ID only after verifying its pattern and exact destination. Hold ambiguous or unavailable jobs.
2. Resolve the candidate using an agreed exact identifier. An empty email lookup plus a phone linked to another identity needs reconciliation. A shared or recycled number cannot authorize a merge, contact change, duplicate candidate or WhatsApp opening. Route conflicting evidence to the agreed reviewer.
3. Create an authorized candidate only after a complete, authoritative zero result. Hold on timeout, permission failure, ambiguous or capped results. Reuse an unambiguous candidate ID and apply only authorized updates.
4. Resolve or create the application for that candidate and vacancy. Record campaign and channel per application. Preserve earlier attribution and recruiter-managed stages. Agree a fallback or review when source values are missing.
5. Distinguish a redelivered event, an application to a different vacancy and a new submission for the same vacancy. Apply the agreed reapplication policy. After a partial write, reread the event marker, candidate ID and exact candidate–vacancy pair. Reuse the confirmed candidate. Complete only the missing operation under verified uniqueness or serialization. If an earlier write may still commit, hold competing workers until its result is known.

## Screen the applicant

After the application is confirmed, bind its ID, candidate ID and lead ID to one screening session. Use `hiredata-create-forms` for questions, stored answers and outcome rules, and `hiredata-create-whatsapp-templates` for the opening, locale and form association. Without those skills, inspect the form’s stored values and completion route, then check the template’s locale, variable mappings and link to that form. Verify opt-in, phone, suppression, sender, provider and customer approval before sending. Hold ineligible leads and suppress repeated openings on replay.

On completion, verify the session and current candidate–application relationship. Map answers and outcome to the agreed fields or append-only notes on both records. Preserve recruiter changes. Distinguish missing answers, nonresponse and a negative outcome. Track each target by response identity and reconcile partial writeback before retrying.

## Verify and hand over

Preview mappings, branch outcomes and duplicate handling. Save the authorized inactive draft and reread its trigger, routes and settings. Exercise new and existing candidates, conflicting identifiers, different vacancies, replay and partial write recovery. Verify both ATS targets independently, including screening answers and outcomes.

Run a supported synthetic dry run. A Meta Lead Created trigger scoped to one form can reject a dummy dry run before run creation. Check current support in the selected workspace. Preserve the form scope and record the error. Preview the original nodes and exercise supported mappings with an isolated fixture. Identify exactly which trigger and downstream effects were exercised. Return draft and result links and outstanding decisions. If a capability is missing, provide the executable flow design and field mappings, and identify which steps remain unexecuted. Real outreach, activation and replay require authorization for those effects.
