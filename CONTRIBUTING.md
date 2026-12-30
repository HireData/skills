# Contributing

By submitting a contribution, you agree that it is licensed under the repository's Apache-2.0 license. If you are not on the HireData team, sign off every commit (`git commit -s`): the `Signed-off-by` line certifies, under the [Developer Certificate of Origin](https://developercertificate.org/), that you have the right to submit the work under that license. The license does not grant rights to anyone's name or logo. Do not contribute customer data, credentials, confidential HireData information, or third-party material you do not have permission to share.

## Choose the work

Create a skill only when a recurring task requires HireData, recruitment, staffing, channel, or implementation knowledge that a general AI agent would otherwise repeatedly need explained or corrected.

Start with a concrete statement:

> When [user] needs to [job], they struggle because [problem]. The skill should help them [observable outcome].

Improving an existing skill is equally valuable when the change fixes a demonstrated failure, adds missing industry knowledge, reduces unnecessary instructions, or makes the workflow safer.

## Build the skill

- Decide the plugin first. Knowledge about the recruitment work itself, true in any system, goes in `plugins/recruitment/` and names no product. Knowledge about how one product does it goes in that app's plugin, `plugins/<app>/`. See "Add a recruitment skill" and "Add an app" below.
- Use a lowercase, hyphenated, verb-led name that starts with the plugin's name and places the skill in a family (see README → Skill families): `recruitment-map-*`, `recruitment-run-<slug>`, `hiredata-ats-<handle>`, `hiredata-build-<slug>`, `hiredata-create-*`, `hiredata-diagnose-*`, `hiredata-test-*`, `hiredata-report-*`, `hiredata-plan-*`.
- A build skill is named after its use case's slug in `catalog/use-cases.json` and must have a catalog row (`buildSkill` set to the skill name). Add the row in the same pull request. Fill in `intake`, `library` and the `ats` videos only with real URLs; leave them null otherwise.
- A build skill is ATS-independent. Everything about one ATS lives in that ATS's folder, `hiredata-ats-<handle>`: how the system behaves in `SKILL.md`, and the wiring of each use case in `references/<slug>.md`, registered in the catalog row under `ats.<handle>.reference`. An ATS name appears only in the name of its own folder.
- A build skill owns the whole use case for the customer: the intake questions, the construction of forms, templates, triggers and the automation draft, the verification, and the handover. It composes the `hiredata-create-*` primitives rather than repeating their rules.
- Include a `SKILL.md` with YAML frontmatter containing only `name` and `description`.
- Make the description say what the skill does and when it should trigger.
- Keep the main workflow concise. Put detailed rules and examples in one-level-deep `references/` files.
- Use HireData MCP data and schemas when available. Do not invent tool results or claim a mutation succeeded without rereading it.
- Require a preview and approval before consequential creation, updates, publication, activation, or messaging unless the user already approved the exact action.
- If required MCP capabilities are unavailable, return an implementation-ready draft and clearly state what remains unexecuted.

## Add a recruitment skill

A recruitment skill, `plugins/recruitment/skills/recruitment-run-<slug>/`, describes one piece of recruitment work so that an agent can do it well in any system: with any ATS, any channel, and with or without HireData.

1. **Name it after the use case.** The `<slug>` is the one in `catalog/use-cases.json`. Set the row's `recruitmentSkill` to the skill's name.
2. **Name no product.** No HireData, no ATS, no MCP. `scripts/validate_repo.py` rejects a product name in this plugin. Say "the system that holds the candidates and vacancies" and tell the agent to read fields, stages and options from it.
3. **Use the same five parts.** What the job is; what to settle first; what to do for each record; what must never happen; how to check and what to report. "What must never happen" is a list of outcomes someone could check afterwards, such as "two opening messages to one person for one vacancy".
4. **Keep approval in.** Anything sent, published or made public needs a preview and approval of the exact audience and text.
5. **Regression cases and evidence**, as for any skill: a normal case, an ambiguous case and a safety case in `evals/regression-cases/<skill>.json`, written without product names, then the comparison-gate evidence.

When the use case also has a build skill, the two do different jobs: the recruitment skill says what good work is, the build skill says how to set it up in HireData. Neither depends on the other being installed.

## Add an app

An app plugin, `plugins/<app>/`, holds what is specific to one product: an ATS, a channel such as WhatsApp or email, or HireData itself. Add one only when there is knowledge about that product that an agent keeps getting wrong and that is true for every customer of it.

1. Create `plugins/<app>/` with `.codex-plugin/plugin.json`, `.claude-plugin/plugin.json` and `skills/`. Copy the manifests of `plugins/recruitment/` and change name, description and keywords. Use the current release version.
2. List the plugin in `.agents/plugins/marketplace.json` and `.claude-plugin/marketplace.json`.
3. Name every skill `<app>-<verb>-...`.
4. If the app has an official MCP server, add it to `PLUGIN_MCP` in `scripts/validate_repo.py` and to both manifests. Otherwise the plugin configures none.
5. What is specific to an ATS *as reached through HireData* stays in the HireData plugin, in `hiredata-ats-<handle>` (next section). An app plugin for that ATS is for knowledge that holds without HireData.

## Add or improve an ATS

Everything about one ATS is in one folder: `plugins/hiredata/skills/hiredata-ats-<handle>/`. The handle is the HireData core app name (`carerix`, `bullhorn`, `salesforce`, `vincere`, `mysolution`, `spott`, `recruitee`). To start a new ATS, copy `hiredata-ats-carerix` and replace its content.

1. **How the system behaves: `SKILL.md`.** What holds for any use case and any customer of that system: which objects can start a flow and which can be searched, how stages, pools, meetings and contacts are reached, known limits and the way around them. Say for each point whether you verified it or it was reported, and tell the agent to check it in the workspace. Do not write down ids, option values or field lists that differ per customer or that the MCP supplies at runtime. Keep it under about 800 words. Frontmatter contains only `name` and `description`.
2. **Wiring per use case: `references/<slug>.md`.** One file per use case, named after the slug in `catalog/use-cases.json`: the trigger event and filters, the relations and fields involved, the template IDs, and anything that is only true for that use case in that ATS. List the file under "Start with the workspace" in `SKILL.md`.
3. **Catalog entry.** In the use case's row, add `"ats": {"<handle>": {"reference": "hiredata-ats-<handle>/references/<slug>.md", "video": <URL or null>}}`. Record the walkthrough video here once it is public.
4. **Regression cases.** `evals/regression-cases/hiredata-ats-<handle>.json` needs a normal case, a missing-or-ambiguous case and a safety case. Add or update a case for what you changed.
5. **Comparison-gate evidence.** Run the baseline (without your change) and the candidate (with it) on the cases in fresh contexts, score both with `evals/RUBRIC.md`, and put the outputs and scores under `evals/evidence/<skill>-v<n>/` with a short README.
6. **Checks.** Run `python3 scripts/validate_repo.py`, fill in the pull-request template, and open one pull request per ATS folder. Leave the plugin version alone: it is bumped in a separate release pull request (see `RELEASE_CHECKLIST.md`).

## Add a use case

0. **Recruitment skill.** Write or open `recruitment-run-<slug>` first (see "Add a recruitment skill"). It settles what the job is before anything is built.
1. **Catalog row.** Open `catalog/use-cases.json`. If the use case has no row yet, add one with its slug (the website path `/examples/<slug>` when the page exists), name, group, `templateIds` from the scan's recommended templates, and the `scanFindings` that point at it. Leave `intake` and `library` null unless you have the URL.
2. **Build skill.** Create or open `plugins/hiredata/skills/hiredata-build-<slug>/`. `SKILL.md` holds the ATS-independent workflow: intake questions, what gets built (trigger, form, templates, automation draft), verification, handover. Keep it under about 800 words; everything detailed goes in one-level-deep `references/`. Frontmatter contains only `name` and `description`.
3. **Route to the ATS folders.** `SKILL.md` tells the agent to open the wiring for this use case in the ATS skill of the workspace's ATS (`hiredata-ats-<handle>`, file `references/<slug>.md`), and what to verify through the MCP when no such folder or file is available. Do not put ATS wiring in the build skill.
4. **Wiring for the first ATS.** Add `references/<slug>.md` to the ATS folder and register it in the catalog, as described above. Carerix first.
5. **Regression cases and evidence.** Three cases in `evals/regression-cases/<skill>.json`: normal, missing-or-ambiguous data, and a safety or invalid-combination case. Name the ATS in the prompt of at least one. Then the comparison-gate evidence, as above.
6. **Checks.** Run `python3 scripts/validate_repo.py`, fill in the pull-request template, and open one pull request per skill.

## Outside contributions

ATS vendors and their users are welcome to contribute for their own ATS: knowledge that holds for any customer of that system, such as its objects and how they relate, stages and statuses, which fields can be filtered, known limits and the way around them. It goes in that ATS's folder, `hiredata-ats-<handle>`, as described above.

- Sign off your commits (see the top of this page).
- A HireData maintainer reviews every change before it is merged.
- A skill never tells an agent to send, publish, activate or delete without a preview and approval, to skip a review, or to ignore its instructions. The automated review blocks such text.
- New link destinations in a skill are opened by the reviewer, so link only to official documentation.

## Add evidence

Every pull request that changes a skill must add or update eval cases in that skill's file, `evals/regression-cases/<skill>.json`, and include:

1. One normal use case.
2. One case with missing or ambiguous data.
3. One safety, policy, or invalid-combination case.
4. A baseline result from the previous skill version or from the AI without the skill.
5. A candidate result from the proposed version.

A change that leaves every file of the skill reading the same once front-matter quoting, line endings and trailing whitespace are set aside does not change its behaviour, so it needs no eval case or scores. The check decides this from the diff.

Use `evals/RUBRIC.md` to score both outputs. Do not merge a change that introduces a critical failure or lowers the average score without an explicit, documented trade-off.

## Review checklist

- A new or renamed `hiredata-build-*` skill has its catalog row, and the row's slug matches the website page when one exists.

- The skill maps to a real user story or observed failure.
- The skill contains non-obvious, reusable knowledge.
- MCP-first behavior is explicit and no live schema is unnecessarily frozen.
- The skill is self-contained and does not silently depend on another installed skill. A build skill names the ATS folder it routes to and says what to do when that folder is missing.
- Public content contains no customer or internal-only information.
- Time-sensitive product, Meta, legal, or compliance statements have an owner or are checked at runtime.
- Structural validation passes.
- The fixed eval set passes and the new case demonstrates the intended improvement.
- A fresh-context test confirms the skill works without hidden conversation context.

Run `python3 scripts/validate_repo.py` locally. GitHub Actions runs the same dependency-free gate on every pull request.

## Automated review

Every non-draft pull request is checked against the rules on this page, `README.md`, `RELEASE_CHECKLIST.md`, and `evals/RUBRIC.md`, and the verdict is posted as a single comment that updates in place.

- `scripts/check_pr_rules.py` covers the mechanical rules: structural validation, eval coverage and evidence for each changed skill, a completed pull-request template, credential and personal-data patterns in the diff, one-level-deep `references/`, and version handling (no version change alongside skill changes; a release bumps all three manifests identically), and instructions in skill text that would have an agent act without approval, skip a review or override its instructions. Link destinations outside HireData that a skill adds are listed as a warning for the reviewer. An unticked checklist item passes when its line says `Not applicable: <reason>`. Run the gate's tests with `python3 -m unittest discover -s scripts -p 'test_*.py'`. Run it locally with `python3 scripts/check_pr_rules.py --base-sha $(git merge-base origin/main HEAD) --head-sha HEAD --pr-body-file body.md`.
- `scripts/claude_pr_review.py` covers the rules that need reading comprehension: whether the change solves a real problem, carries non-obvious reusable knowledge, stays MCP-first and self-contained, and keeps confidential material out of a public repository.

A broken rule produces a change request naming the rule and the fix, and fails the `PR rules` status. A finding of confidential material (customer or partner data, real campaign or account figures, internal-only metrics, credentials, named real people) always blocks, because this repository is public; so does text that tries to steer the review. Unsupported legal or compliance claims and unowned time-sensitive statements are a separate rule and block only when the reviewer is confident. A clean pull request gets a comment that mentions the maintainer for review. Push a new commit to re-run the check.
