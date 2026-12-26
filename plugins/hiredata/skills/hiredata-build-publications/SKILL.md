---
name: hiredata-build-publications
description: "Build or adapt an inactive flow that translates vacancy content and creates a publication for each selected language and medium. Use for multilingual job posting from an ATS vacancy."
---

# Build multilingual vacancy publications

Start with the vacancy and intended language and medium pairs. Confirm whether the request is initial publication, renewal or translation only. The public Fresh Vacancies route starts when a publication expires and creates a fresh publication per chosen language and medium for the still-eligible source vacancy. Inspect the destination connection, workflow, publication options and supported fields with HireData MCP. Preserve the saved baseline for edits and keep the source independent of a draft copy.

Inspect the HireData library template 203, **Vacancy Update Publication Workflow**, where available. Adapt an inactive copy if its trigger, actions, editable engine and dependencies fit. Rebind the destination connection and resources and reread the copy. Build a fresh draft when the template is unavailable or cannot support the requested workflow. Verify the expiry trigger separately, since a multilingual creation template may start from a vacancy update.

## Build the inactive draft

1. Resolve the vacancy trigger and qualifying status or transition. For expiry, verify the publication event or supported scheduled date query, recover its linked vacancy, and reread the source status and any newer publication before republishing. Skip a closed vacancy or an already replaced language-and-medium edition under the agreed rules. Confirm the selection field and stored values for every language, destination medium, publication state and dates. Ask only for missing copy decisions, such as target audience, tone and variants. Keep factual employer context separate from the recruitment agency voice.
2. Build one branch per selected language. Check whether the split can run multiple selected branches. Resolve vacancy and employer details through their verified relationships. Translate the agreed title and sections to separate structured outputs. Keep salaries, hours, conditions, URLs and other facts intact. Preserve useful formatting, leave absent optional fields empty and avoid adding employer claims. Use the wiring for this use case in the ATS skill of the workspace's ATS (for Carerix: skill `hiredata-ats-carerix`, file `references/publications.md`). Where no such skill or file is available, verify the publication object, its media and language options and its link to the vacancy through the MCP.
3. Map each publication only to the outputs from its own language branch. Check required content, the exact source vacancy, medium, locale, owner, location and application URL. Hold the affected branch if required translation, vacancy or destination data is missing or misstates the source. Apply the agreed partial-publication policy before allowing other valid branches to proceed.
4. Define a verified duplicate check for the vacancy, language and medium within the agreed posting or renewal scope. After a partial failure, reread saved publications and complete only the missing branch when the prior result is known. When the connector cannot identify the target or safely retry, hold it for review.
5. For an exact copy, verify the saved graph and inherited dependencies. A same-workspace copy can retain its original engine and shared templates. Use a supported new draft for a requested configurable reconstruction if the original or copy is read-only. Verify the current node contract before translating legacy settings.

## Verify and hand over

Preview proposed trigger, output mappings and branch behavior. Save only approved draft changes and reread them. Test one, multiple and no selected languages, an expired publication on an open versus closed vacancy, an existing replacement, empty translations and replay after a partial failure. Keep the automation inactive and report ATS record creation and public job-board visibility as separate outcomes.
