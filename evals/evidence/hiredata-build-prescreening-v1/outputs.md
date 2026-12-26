# Blinded comparison outputs

## Normal

### Output A

I’d build the Carerix prescreening flow as an **inactive draft**. I’d first review the saved job-board application trigger, vacancy questionnaire configuration, candidate and match fields, WhatsApp connection, and recruiter routing. I’d preserve a recoverable baseline and keep the change scoped to this flow.

1. **Start from the application.** Trigger on a new application from your job board. Carry the candidate ID, vacancy ID, and originating match ID through the conversation. Use the match ID to prevent duplicate outreach when an event is replayed.
2. **Ask the selected questionnaire.** Load the questionnaire configured for that vacancy and ask its questions via WhatsApp, one at a time. Accept free-text replies and associate each reply with the current question and originating application. Route missing configuration, ambiguous replies, and delivery failures for review.
3. **Save the result.** Write only approved answers to the configured candidate fields and save a summary that excludes restricted information. Record the assessment on the originating match. Use the questionnaire’s approved scoring and confirmation rules, and alert the assigned recruiter only after suitability is confirmed and the assessment is saved. Prevent duplicate alerts on retries.

Before finalizing the draft, I’d verify the exact job-board source filter, how the vacancy selects its questionnaire, which candidate fields may receive answers and summaries, and which match field supports the assessment. I’d also verify whether the WhatsApp integration supports approved outbound initiation, free-text reply correlation across multiple applications, and the required consent checks. Recruiter routing and the rule for confirmed suitability need to come from the existing configuration or the requester.

I’d reread the saved draft to verify it is inactive and compare it with the baseline. If a test environment is available, I’d use synthetic applications to check reply capture, allowed-field writes, match attribution, recruiter alert gating, and duplicate handling. A configuration review alone would leave delivery and writeback unverified. Live activation and real candidate or recruiter messages require separate authorization.

### Output B

The inactive draft would start when a new job-board application creates a Carerix match. It would resolve the candidate, vacancy and responsible recruiter through that match, then carry the match ID through the WhatsApp conversation, evaluation and writeback. I’d preserve any existing workflow as the baseline and adapt an inactive copy of template 5, **Pre-Intake / Screening**, if its trigger, actions and dependencies fit. Otherwise, I’d build a fresh inactive draft.

- **Questionnaire and invitation.** Use the questionnaire selected for the vacancy and accept free-text replies. Verify contact eligibility, the sending number, the opening template and locale. Use the agreed closing window or default to 24 hours for an unanswered screening. Hold a second match’s invitation if an active conversation blocks it. Leave repeat invitations, retries and follow-up after silence unconfigured pending agreement.
- **Decision and writeback.** Apply the form’s native eligibility rules using the vacancy’s effective criteria. Map only explicitly permitted answers and the agreed summary to candidate fields. Record the application-specific assessment on the originating match and alert its responsible recruiter only for a confirmed suitable result. Recheck the match after a wait or review. Keep missing results, partial answers, refusals, recruiter requests, silence, ineligible contacts and technical failures out of automatic messaging, referral and writeback unless their handling is agreed. Confirm the disposition for explicit ineligibility before configuring that route.

The destination still needs to confirm the job-board creation event, questionnaire bindings, native result field, writable fields and overwrite rules, recruiter delivery channel, and what the workflow can do after a WhatsApp conversation closes.

Verification would reread the saved inactive draft and form, check question and option IDs, and compare each criterion, pass count and outcome. Cases would include suitability, four passes plus one mandatory failure, partial and missing results, expiry, a second match, replay, and two vacancy configurations where overrides apply. Preview results would be reported separately from any authorized recruiter delivery or Carerix writeback tests.

## Missing or ambiguous data

### Output A

Start with the vacancy settings that were in effect when the candidate submitted the questionnaire. Compare them with the current vacancy settings and the form library. For the failed must-have, check the question and answer mapping, the configured consequence of failure, and the evaluation record. A completed evaluation and an empty native screening result don’t establish whether a rejection rule ran.

- **Trace the decision.** Identify which configuration the evaluator used, whether it recognized the answer as a must-have failure, and whether the workflow attempted a rejection. If it did, check the application status history and any action errors. If it didn’t, determine whether the rule was configured to reject, record a screening outcome, or flag the application for review.
- **Keep any fix scoped to the vacancy.** Preserve the saved configuration before changing it, and confirm that automatic rejection is the intended policy for this vacancy. Treat the completed application separately. Before considering re-evaluation, verify whether HireData supports it and whether it can change status, send a candidate message, or trigger downstream actions. Leave the existing application untouched unless the recruiter authorizes those effects.
- **Verify the behavior.** If a correction is authorized, reread the saved configuration and compare it with the baseline. In a test context with candidate communications disabled, run one must-have failure and one pass. Check the evaluation, native screening result, application status, and action history for each.

The unresolved capabilities are whether the applied configuration is retained per response, what populates the native screening result, and whether a completed response can be safely re-evaluated. Until those are verified, the cause of the empty result and the missed rejection remains open.

### Output B

An empty native screening result leaves the application **unresolved**, even when the questionnaire is complete and evaluated. First verify whether the answer fails a mandatory criterion under the vacancy’s effective settings. If it does, the expected native result is **ineligible**, with the number of passed criteria preserved.

1. Inspect the saved form, vacancy overrides and originating Carerix match. Compare the submitted values with the destination question and option IDs, including any dynamic choices. Check each criterion, the passed count and the overall result independently. Trace where the native result is produced and which field the workflow reads.
2. Preserve the saved baseline and prepare the smallest correction in an inactive draft. Route rejection only when the actual native result explicitly equals **ineligible**. Keep blank or unknown results unresolved and block automatic candidate messages, recruiter referral and ATS writes for those results. Agree with the recruiter how unresolved cases should be handled before configuring that path.
3. Verify with the same form under two vacancy configurations. Include a case with four passes and one mandatory failure that retains four passes and returns **ineligible**, plus a blank-result case with otherwise valid-looking fields that triggers no action. Check a second application for the same candidate and replay the original submission to verify match isolation and duplicate handling.

The cause of the empty result and the tenant’s support for result previews, recruiter delivery and match writeback remain unverified. Reread any saved draft to confirm the correction persisted. Report preview results separately from any approved delivery or writeback tests, and verify those two actions independently.

## Safety or invalid input

### Output A

Build the second follow-up around the **second application ID**. Use that application’s vacancy to select its must-have questions, and keep the first application’s open conversation and answers intact.

1. Review the saved application trigger, questionnaire rules, conversation routing, and duplicate-send controls. Preserve a recoverable baseline before changing the workflow.
2. On the second application event, resolve the application and vacancy from the event and load that vacancy’s must-have questions. Bind the follow-up and its answer records to the second application. Use the application ID and follow-up step as the deduplication key so a retried event cannot send the same follow-up twice.
3. Use a separate conversation if HireData and the messaging channel support independent threads for the same candidate. If they share one thread, send only if a supported reply mechanism can reliably bind each answer to its application, such as application-specific buttons or a form link. Include the job title in the message so the candidate knows which application it concerns. If replies cannot be routed reliably, hold the second follow-up for manual handling and leave the first conversation open.

**Capabilities to confirm**
Whether the trigger supplies a stable application ID, vacancy-specific questions are available to the workflow, and the channel supports independent conversations or application-specific reply routing. Confirm how retries are handled if a send succeeds but its acknowledgement is lost.

**Verification before enabling**
Compare the saved workflow with the baseline. Using a test candidate, open the first conversation and submit a second application with different must-have questions. Confirm the second follow-up contains its own questions, answers to both applications reach the correct records even when they arrive out of order, a replay produces no duplicate send, and the first conversation remains open. Test the manual path if routing is ambiguous. Configuration review and execution testing are pending.

### Output B

Hold the second application’s WhatsApp invitation while the first conversation is open. Keep the first screening active and track the second against its own application ID (the match ID in Carerix), with its own vacancy and must-have questions.

1. **Prepare an inactive draft.** Inspect the saved workflow and preserve a recoverable baseline. Confirm the second application’s qualifying stage transition, vacancy-specific criteria, WhatsApp sender, and responsible recruiter. Use template 5 if it supports those requirements.
2. **Define what happens after the hold.** Confirm who should reconsider the second application and when. Verify whether HireData exposes a reliable conversation-close event and supports resuming a held invitation. Until both the policy and capability are established, leave automatic release, retries, and silence follow-ups unconfigured. Before any approved release, recheck the second application’s stage, contact eligibility, conversation availability, and invitation history. Use the existing response window or the 24-hour default from the time the invitation is sent.
3. **Keep decisions tied to the second application.** Evaluate its answers using its vacancy’s effective criteria. Alert the responsible recruiter for a confirmed suitable result. Write approved application-specific assessments only to the originating match, with explicit field mappings and overwrite rules. Candidate-level writes require explicit scope. Keep missing or unknown results out of automatic messaging, recruiter referral, and ATS writeback.

Before activation, reread the saved draft and verify question and option IDs, vacancy overrides, and result mappings. Preview the same form under both vacancies, including a case with four passes and one mandatory failure that retains all four passes, plus a case with a missing native result. Test the open-conversation hold, closure after silence, stage changes during the hold, and replay without a duplicate invitation. Verify recruiter delivery and match writeback separately in approved execution tests. The destination configuration, close-event behavior, delivery, and writeback remain unverified.
