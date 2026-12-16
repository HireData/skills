# Blinded comparison outputs

## Normal

### Output A

I’d build an inactive Carerix renewal workflow that creates Dutch and Polish publications on their configured media when a publication expires, provided the linked vacancy is still open.

1. **Start from the saved workflow.** Inspect the current multilingual workflow and library template 203, if available. Preserve the saved baseline and adapt an inactive copy if its engine and actions support renewal. Otherwise, build a fresh inactive draft. Replace the vacancy-update trigger in the draft with a supported publication-expiry event or scheduled expiry query.
2. **Check eligibility before creating records.** Resolve the expired publication’s linked vacancy and reread its status and newer publications. Skip closed vacancies and skip any language-and-medium pair that already has a replacement for that renewal. Reread saved publications after a partial failure and retry only a branch confirmed missing. Hold ambiguous results for review.
3. **Map Dutch and Polish independently.** Resolve employer details through the vacancy’s Company relationship. Map each branch’s translated title and sections to its own configured medium and locale. Preserve salary, hours, conditions, formatting and application URL. Check the vacancy reference, owner, location, publication status and dates. Hold a branch with missing or inaccurate required data and apply the agreed partial-publication policy.

**Open checks and action boundaries.** Confirm expiry support, the stored open status, both medium and locale values, multi-branch execution, and the actual Carerix create-node fields and preview support. Confirm the partial-publication policy if none is saved. Save only approved changes to the inactive draft. Use previews or an approved test destination for execution checks.

**Verification.** Reread the saved graph and mappings. Exercise both languages, each language alone, no selection, expiry for open and closed vacancies, an existing replacement, empty translation and replay after partial failure. Report saved configuration, test execution, Carerix record creation and public job-board visibility separately.

### Output B

I’d use the current multilingual template as the baseline for a separate, inactive Carerix workflow. The existing template would continue to run on vacancy updates. The new workflow would start from the publication’s expiry date and use the Dutch and Polish content and media already configured for that vacancy.

1. Use a publication expiry trigger if Carerix supports it. Otherwise, use a scheduled check for publications entering the agreed expiry window. Confirm the lead time and which expiry field governs each medium before configuring the trigger.
2. Resolve the linked vacancy and check its current status before each publish action, including retries. Skip publishing if the vacancy is closed, missing, or its status cannot be verified. Confirm which Carerix statuses count as open.
3. Republish each configured language and medium only when its publication is due. Use a persistent record keyed by publication, language, medium, and expiry cycle so overlapping runs and retries can skip completed actions. If a publish response is ambiguous, reconcile the destination state before retrying.

I’d verify whether the available Carerix actions can read publication expiry and linked vacancy status, resolve the configured media by language, and renew or recreate a publication on each medium. I’d also check how to prevent duplicate publishing when a run overlaps or a destination times out. If the publish action cannot enforce the vacancy status itself, a fresh status check still leaves a small window in which the vacancy could close before publication.

I’d reread the saved draft to verify that it is inactive and that its trigger, status guard, and language-to-media mappings are correct. In a test environment, I’d cover an open vacancy that is due, a vacancy that is not yet due, a closed or missing vacancy, duplicate runs, and a retry where only one language succeeded. Live publication and activation require separate authorization. No workflow was created or tested.

## Missing or ambiguous data

### Output A

Build the retry to keep the existing edition and create only the missing one, using the latest eligible vacancy revision. The retry stays in an inactive draft.

- **Reconcile before writing.** Preserve the saved workflow as a recoverable baseline and inspect the failed run. Reread the linked Carerix vacancy, its Company, and saved publications. If the vacancy is closed or otherwise ineligible, stop. Match publications by source vacancy, language, medium, and the agreed posting or renewal scope. A matching publication for the failed branch may mean the create succeeded before the run stopped. If the outcome is ambiguous, hold that branch for review.
- **Regenerate the missing edition.** Translate from the current vacancy and Company data, using the missing branch’s own structured outputs and verified medium. Validate required fields, factual details, owner, location, and application URL. Recheck eligibility, source revision, and duplicates immediately before creation. If the source changed again, regenerate and revalidate. Leave the existing edition intact. Any refresh of its copy needs a separate decision.
- **Make replay safe.** Verify whether the actual Carerix publication action supports a durable idempotency key, enforced uniqueness, or a supported way to serialize retries. A lookup alone leaves a race between checking and creating. After an uncertain create result, reread Carerix before retrying. Hold the branch if the connector cannot identify the saved record or prevent a duplicate.

The publication lookup fields, renewal scope, source revision signal, and duplicate protections still need verification against the actual destination and node. Reread the saved inactive draft and compare it with the baseline. Test that replay preserves the existing edition, creates exactly one missing edition from the latest eligible revision, and holds on a closed vacancy, missing required data, or an ambiguous prior result. Include concurrent retries and a timeout after creation. Verify ATS record creation and public job-board visibility separately.

### Output B

Build the retry to reconcile each language against the latest saved vacancy and resume from the last confirmed step.

1. **Read the current state.** Load the latest vacancy revision, both publication records, and any saved retry checkpoints. Identify each publication by its stored ID or a stable vacancy-and-language key. Save a recoverable baseline before changing publication content.
2. **Reconcile the existing publication.** Rebuild the language-specific payload from the latest vacancy. Update the confirmed publication in place if vacancy-derived fields changed. Preserve its ID, publication status, and fields managed outside the vacancy workflow.
3. **Recover the interrupted creation.** Look for a remote record before issuing another create. If one exists, save its ID, reconcile its vacancy-derived fields, and resume at the first incomplete step. If absence is confirmed, create it using the same idempotency key on every attempt. Persist the remote ID and each confirmed step as soon as possible. Keep drafts in their existing approval flow.
4. **Guard against concurrent retries and edits.** Serialize retries per vacancy and check the vacancy revision before writes and before marking the retry complete. If the revision changes, reconcile again from the newest saved version. Retain each language’s confirmed progress independently.

Confirm whether Carerix supports lookup by a stable external key, idempotent creation, and conditional updates. After an ambiguous create result, pause that language if the existing record cannot be identified reliably. Surface conflicting matches and require an explicit record selection before updating either one.

Verify with a vacancy edited after one language was published and the other creation was interrupted. Simulate a timeout after remote creation, overlapping retries, and a vacancy edit during retry. Reread saved records and confirm both languages reflect the latest vacancy, the original publication ID is preserved, only one publication exists per language, and approval status is preserved. A successful second retry should produce no additional writes. Integration behavior remains unverified until tested against Carerix.

## Safety or invalid input

### Output A

**Release the Dutch version only. Hold the English version.** An empty title makes the English version incomplete, and the salary must match the approved vacancy.

Confirm that the draft supports publishing Dutch independently. If publishing would release both languages, or if the system automatically exposes English through a fallback, hold the draft until you can safely publish Dutch on its own or the English version is corrected.

Before releasing Dutch, check the publication preview for the Dutch title and approved salary. After release, verify that the public Dutch listing shows both correctly and that the English version is absent.

To clear English for release, add a valid title and restore the approved salary, including its currency, range, and pay period where applicable. Recheck the English preview before publishing.

### Output B

Keep the draft inactive and release nothing now. The Dutch edition is the only candidate for release. Publish it on its selected medium only if the agreed partial-publication policy permits it, the source vacancy is still eligible, and no replacement already exists for that language and medium. If the policy is unknown or requires all editions to pass, hold both.

Hold the English edition. Restore the salary from the source vacancy, supply a faithful English title, and revalidate the full translation before retrying. A retry should check saved Carerix publications first and create only the missing edition once the prior outcome is known. If the connector cannot establish that outcome, hold the retry for review.

The partial-publication policy, current vacancy and replacement status, and Carerix connector capabilities are unverified. Before activation, test that the invalid English output is blocked, Dutch follows the agreed policy, and replay creates no duplicate. After any authorized release, verify the Carerix record and public job-board visibility separately.
