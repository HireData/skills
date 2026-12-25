---
name: hiredata-build-job-alerts
description: Build candidate job alerts from a new vacancy or a qualifying match. Use for approved outreach to matching candidates, one-tap interest and application-specific writeback.
---

# Build a candidate job alert

Start from a new vacancy or a qualifying match. Each offer must resolve to one candidate, one vacancy and one originating application before outreach.

## Agree on the alert

Inspect the destination through HireData MCP. Use the wiring for this use case in the ATS skill of the workspace's ATS (for Carerix: skill `hiredata-ats-carerix`, file `references/job-alerts.md`). Where no such skill or file is available, verify the equivalent events, relationships and writes through the MCP. Read the existing trigger, limits, linked resources and editability. Preserve a baseline before editing.

Use saved choices first. Ask only questions that change the draft.

- Which start applies? For a new vacancy, agree the eligible vacancy states, candidate matching criteria, exclusions, shortlist owner and who approves the recipients and message. For a match, which event qualifies? Creating an application in a stage, entering that stage later, and editing an application already there can reach different candidates.
- Who receives the alert, and which language, brand and sender apply? Use one delivery channel by default, either WhatsApp or email.
- Offer one tap to express interest or decline. Read both stored values from the selected form or approved template. Its visible labels may be Yes/No or translated. Bind each observed value to its outcome and hold unmapped replies. Agree the action for each choice. Both delivery channels must use the same response route. Ordinary replies stay with the recruiter. An expressly one-way alert finishes after sending.
- How often may one application or one candidate receive alerts? Specify retries, re-entry and simultaneous applications. A daily channel limit alone cannot prevent two sends for the same offer.

## Build the inactive draft

Inspect library template 1, **Job Alert**. Adapt an independent inactive copy when its start, audience, reply mechanism and engine fit. Build fresh if the required trigger, shortlist approval or application-specific response cannot be implemented on that copy. Rebind channel and ATS dependencies in the destination.

1. Inspect the trigger, node contracts and available fields. For the chosen start, follow [recipient selection, approval and dispatch](references/alert-starts.md). Carry the original application ID across waits and replies. Confirm candidate contact, vacancy, stage and recruiter. Verify contact eligibility and suppression at dispatch. A stored subscription flag alone cannot show enforcement.
2. Use the linked vacancy’s actual details and current publication for the correct language and channel. Resolve missing or ambiguous lookups before sending. Agree a truthful fallback for optional details. For an interest conversation, create or reuse the form and map its stored option values to the branches. Keep declining this vacancy separate from stopping future alerts.
3. Create or reuse the channel template. Verify variables, translations, branding, sender, reply route, vacancy links and form associations. Check the WhatsApp opening template’s approval and sendability on the selected channel. For email, inspect compiled content and dynamic record references. Reuse the HireData trigger, form and template creation skills when available. The same checks can be performed directly through the workspace MCP.
4. Apply each answer once to the originating application through the chosen WhatsApp question or match-linked form. If the destination cannot identify the application or safely handle a repeated response, leave the affected write unresolved. For delayed replies, check that the vacancy is open and the current stage still permits the update. Guard optional profile updates against empty answers. Verify any agreed no-reply or error handling.
5. Preview the proposed changes. Save the authorized inactive draft using current revisions and existing limits. Reread the trigger, steps and shared dependencies. Search before retrying an uncertain create. Identify unsupported steps and provide their proposed configuration.

## Verify and hand over

Exercise an approved vacancy shortlist with two eligible candidates, one opted out, an overlapping match trigger and a second vacancy inside the cadence window. Confirm the per-offer identity, suppression and approval path. Use synthetic cases for a qualifying event, an unrelated update, parallel matches and an opted-out candidate. For a one-way alert, check that sending finishes the workflow. For interest collection, exercise each exact stored answer and an unrelated stage edit before testing closed vacancies, duplicates and timeouts. Check the recipient, vacancy, exact ATS target and number of writes. A skipped or failed stage update followed by a successful note can still leave the application in the old stage.

Return the draft link, verified audience, channel, cadence, response actions and outstanding decisions. Describe separately what was inspected, previewed, executed in a dry run, or observed in customer-approved delivery and ATS records. Obtain separate authorization for real sends, sandbox tests, replay, provider submission or activation.
