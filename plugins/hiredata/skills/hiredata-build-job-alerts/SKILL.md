---
name: hiredata-build-job-alerts
description: Build candidate job alerts from a new vacancy or a qualifying match. Use for approved outreach to matching candidates, one-tap interest and application-specific writeback.
---

# Build a candidate job alert

Start from a new vacancy or a qualifying match. Each offer must resolve to one candidate, one vacancy and one originating application before outreach.

## Agree on the alert

Use the HireData MCP to identify the destination workspace and ATS. Read the matching wiring guide for [Carerix](references/carerix.md). For another ATS, verify its event, relationships and available writes before offering implementation. Read any existing automation, its trigger, limits, linked resources and editability. Preserve a recoverable baseline for an edit.

Use saved choices first. Ask only questions that change the draft.

- Which start applies? For a new vacancy, agree the eligible vacancy states, candidate matching criteria, exclusions, shortlist owner and who approves the recipients and message. For a match, which event qualifies? Creating an application in a stage, entering that stage later, and editing an application already there can reach different candidates.
- Who receives the alert, and which language, brand and sender apply? Use one delivery channel by default, either WhatsApp or email.
- Offer one tap to express interest or decline. Read both stored values from the selected form or approved template. Its visible labels may be Yes/No or translated. Bind each observed value to its outcome and hold unmapped replies. For an expressly one-way alert, omit the response handler. Otherwise choose one place to answer and agree what “interested” and “not interested” should do. If the customer explicitly wants both delivery channels, direct candidates to that same response route. Other ordinary replies stay with the recruiter. Confirm additional outcomes or timing only when the requested flow needs them.
- How often may one application or one candidate receive alerts? Specify retries, re-entry and simultaneous applications. A daily channel limit alone cannot prevent two sends for the same offer.

## Build the inactive draft

Inspect library template 1, **Job Alert**. Adapt an independent inactive copy when its start, audience, reply mechanism and engine fit. Build fresh if the required trigger, shortlist approval or application-specific response cannot be implemented on that copy. Rebind channel and ATS dependencies in the destination.

1. Discover current trigger and node contracts and available fields at each step. Confirm the application ID, candidate contact, linked vacancy, qualifying stage and recruiter role. Retain the original application ID across any waits and response handlers. Check contact eligibility, opt-outs, channel suppression and open-vacancy requirements before each outreach. A stored subscription flag or unsubscribe link alone cannot demonstrate enforcement.
   - **Vacancy start.** Select candidates against the agreed criteria and exclusions. Resolve an existing application for each candidate–vacancy pair or create one only with authorization. Hold ambiguous pairs. Show the recruiter the shortlist, exclusions, offer and planned dispatch. Require approval before the first send. Changes to the approved audience or offer require renewed approval.
   - **Match start.** Use the triggering application and its linked candidate and vacancy. Verify the agreed entry condition and approval before sending.
   - For either start, check eligibility again at dispatch. Reserve the candidate–vacancy offer once across both starts, retries and concurrent events. Enforce the candidate’s agreed cadence across vacancies and defer excess offers under the agreed policy. If atomic reservation or send reconciliation is unavailable, hold ambiguous retries for review.
2. Use the linked vacancy’s actual details and current publication for the correct language and channel. Resolve missing or ambiguous lookups before sending. Agree a truthful fallback for optional details. For an interest conversation, create or reuse the form and map its stored option values to the branches. Keep declining this vacancy separate from stopping future alerts.
3. Create or reuse the channel template. Verify variables, translations, branding, sender, reply route, vacancy links and form associations. Check the WhatsApp opening template’s approval and sendability on the selected channel. For email, inspect compiled content and dynamic record references. Reuse the HireData trigger, form and template creation skills when available. The same checks can be performed directly through the workspace MCP.
4. For a one-way alert, finish after sending. If interest is requested, use the chosen response route, such as a WhatsApp question or a match-linked form in an email. Apply each answer once to its originating application and take only the agreed action. If the destination cannot identify the application or safely handle a repeated response, leave the affected write unresolved. For delayed replies, check that the vacancy is open and the current stage still permits the update. Guard optional profile updates against empty answers. Verify any agreed no-reply or error handling.
5. Preview consequential changes and use the authorization already given for the exact draft. Apply changes using current revisions. Reread the saved trigger, automation and changed resources, including shared template dependencies. If a create result is uncertain, search before retrying. Preserve existing limits and leave the draft inactive. If a capability is missing, return the proposed configuration and identify the affected steps.

## Verify and hand over

Exercise an approved vacancy shortlist with two eligible candidates, one opted out, an overlapping match trigger and a second vacancy inside the cadence window. Confirm the per-offer identity, suppression and approval path. Use synthetic cases for a qualifying event, an unrelated update, parallel matches and an opted-out candidate. For a one-way alert, check that sending finishes the workflow. For interest collection, exercise each exact stored answer and an unrelated stage edit before testing closed vacancies, duplicates and timeouts. Check the recipient, vacancy, exact ATS target and number of writes. A skipped or failed stage update followed by a successful note can still leave the application in the old stage.

Return the draft link, verified audience, channel, cadence, response actions and outstanding decisions. Describe separately what was inspected, previewed, executed in a dry run, or observed in customer-approved delivery and ATS records. Obtain separate authorization for real sends, sandbox tests, replay, provider submission or activation.
