# HireData Skills

Open-source skills that teach AI agents how to design, create, test, and improve recruitment automations and write actionable issue reports for HireData. The skills are agent-neutral; the repository packages them as an installable plugin for both OpenAI hosts (ChatGPT, Codex) and Anthropic hosts (Claude Code, Claude Team/Enterprise plugin catalogs), while keeping the HireData MCP server implementation independent.

HireData's MCP supplies live product capabilities and workspace data. These skills supply the domain judgment and repeatable workflows needed to use those capabilities well. They must not duplicate or freeze MCP schemas when the MCP can provide them.

## Skill families

Skill names carry the architecture. The verb after `hiredata-` says which family a skill belongs to, and every family has one job:

| Family | Job | Examples |
|---|---|---|
| `hiredata-map-*` | Foundation knowledge an agent needs before acting: actors, objects, stages, timing. | `hiredata-map-staffing-lifecycle` |
| `hiredata-ats-<handle>` | One per ATS: how that system behaves through HireData, plus its wiring for each use case. The `<handle>` is the HireData core app name. | `hiredata-ats-carerix` |
| `hiredata-build-<slug>` | One per use case: a guided intake plus construction of that use case's automation, forms and messages. The `<slug>` is the use case's canonical slug from `catalog/use-cases.json`. | `hiredata-build-prescreening` |
| `hiredata-create-*` | The primitives build skills compose: triggers, forms, email templates, WhatsApp templates. | `hiredata-create-forms` |
| `hiredata-diagnose-*`, `hiredata-test-*`, `hiredata-report-*` | Operate what is live: find out why it misbehaved, check it before activation, report what it delivered. | `hiredata-diagnose-automations` |
| `hiredata-plan-*`, `hiredata-convert-*` | The sales and partner motion: turn a problem or a scan into a plan, a conversation or a proposal. | `hiredata-convert-scan-results` |
| `hiredata-design-*`, `designing-interfaces` | Design and content craft: work an assistant does without the MCP, or with it only to check facts, such as interfaces and animations. | `designing-interfaces`, `hiredata-design-animations` |
| other verbs | Internal workflows such as issue reporting. | `hiredata-create-linear-issues` |

## The use-case catalog

`catalog/use-cases.json` holds one row per use case, keyed by a **slug** that is shared by every surface that talks about the use case: the public website (`/examples/<slug>`), the library, the scan skill's finding-to-use-case mapping, and the build skill. A row records the website page, the build skill, the HireData template IDs that implement it, the scan findings that point at it, the walkthrough video, the self-service intake and the library item. Null means not available yet; the catalog never guesses.

A complete use case is a **kit**: a video (how it works), a build skill (an assistant configures it) and an intake (the customer configures it). The catalog is where a kit's three parts are linked, and `scripts/validate_repo.py` enforces that every `hiredata-build-<slug>` skill has a catalog row.

### One skill per use case, one folder per ATS

A use case is the same job in every ATS; what differs is the wiring: field names, trigger events, match stages, template IDs. So there are two kinds of folder:

- **One build skill per use case** (`hiredata-build-<slug>`). Its `SKILL.md` carries the workflow that is the same in every ATS.
- **One folder per ATS** (`hiredata-ats-<handle>`, for example `hiredata-ats-carerix`). Its `SKILL.md` says how that system behaves for any use case: which objects can start a flow and which can be searched, how stages, pools and contacts are reached, known limits. Its `references/<slug>.md` files hold the wiring of each use case in that system.

A build skill names the ATS folder and file to open for the workspace's ATS, and says what to verify through the MCP when that folder is not there. Everything about one ATS is in one place, so adding an ATS is adding one folder, and nobody has to edit a build skill to contribute knowledge about a system. Videos are recorded per ATS and linked from the catalog's `ats` entries, not stored in the repository.

## Seed skills

- `hiredata-plan-activation`: turn a client problem into a prioritized activation plan.
- `hiredata-ats-carerix`: what is specific to Carerix, for any use case, plus its wiring for each use case.
- `hiredata-build-meeting-reminders`: remind candidates about booked meetings and suppress stale reminders after changes.
- `hiredata-build-ad-inflow`: link ad leads to vacancies, preserve attribution and record WhatsApp screening results.
- `hiredata-build-job-alerts`: build vacancy- or match-triggered alerts and record interest on the originating match.
- `hiredata-create-triggers`: design and safely create automation triggers.
- `hiredata-build-prescreening`: build or adapt an application prescreening flow from questionnaire and invitation through eligibility, recruiter review and application writeback.
- `hiredata-create-forms`: design and safely create recruitment forms.
- `hiredata-build-match-score`: build or review an application scoring flow that compares a candidate’s CV with the linked vacancy, records the result on the application and optionally routes strong matches to an invitation.
- `hiredata-create-email-templates`: design and safely create recruitment emails.
- `hiredata-build-cv-collection`: build or adapt a workflow that asks an applicant or a recruiter-selected candidate for a missing CV, reminds once, and stores the received file on the candidate.
- `hiredata-create-whatsapp-templates`: design and safely create WhatsApp templates.
- `hiredata-build-publications`: build or adapt an inactive flow that translates vacancy content and creates a publication for each selected language and medium.
- `hiredata-diagnose-automations`: explain why a workflow did not do what was expected, then propose a safe repair.
- `hiredata-diagnose-email-performance`: explain why open, click, or delivery rates fell, and turn it into advice a customer can act on.
- `hiredata-map-staffing-lifecycle`: apply staffing and ATS domain knowledge (actors, objects, stages, timing) to interpret a request before acting.
- `hiredata-build-interview`: build or adapt a two-event workflow that invites a shortlisted candidate to book with the hiring manager, confirms the verified booking and updates the originating application.
- `hiredata-create-linear-issues`: turn evidence, requests, prototypes, and technical notes into actionable HireData issue reports.
- [`hiredata-create-support-messages`](plugins/hiredata/skills/hiredata-create-support-messages/SKILL.md): help customers, partners, and teammates turn rough notes into short support messages that put the ask first and link directly to evidence.
- `hiredata-report-automation-roi`: report what live automations actually delivered, over the period they have genuinely been running.
- `hiredata-test-forms-and-emails`: audit a form or email template against normal, missing, and invalid inputs before activation.
- `hiredata-convert-scan-results`: turn a database scan into an outreach message, a results walkthrough, or a proposal, on any ATS.
- `hiredata-report-email-campaign`: report one email campaign: who really read and clicked, bot activity shown separately, failed addresses, and who to follow up first.
- `designing-interfaces`: design new interfaces or redesign existing ones toward simple, user-friendly results, with the reasoning behind each change.
- `hiredata-design-animations`: turn an agent or a recruitment flow into a short animated video (storyboard, HTML scene, MP4) that shows only what the flow really does.

The first five are distilled from HireData's pre-MCP project prompts. Treat them as a tested starting point, then validate consequential behavior against a non-production HireData workspace before relying on them operationally.

## Repository structure

```text
plugins/hiredata/          Plugin package (Codex and Claude manifests)
plugins/hiredata/skills/   Installable, self-contained skills, named by family
catalog/use-cases.json     One row per use case: slug, website, build skill, templates, scan findings, intake, library, per-ATS wiring file and video
.agents/plugins/           Repo marketplace for ChatGPT and Codex
.claude-plugin/            Repo marketplace for Claude
evals/                     Behavioral regression cases (one file per skill) and rubric
scripts/validate_repo.py   Dependency-free structural and eval validation
CONTRIBUTING.md            Contribution and quality requirements
INSTALL.md                 Plugin and MCP connection instructions
```

The two host manifests (`plugins/hiredata/.codex-plugin/plugin.json` and `plugins/hiredata/.claude-plugin/plugin.json`) describe the same plugin release; `scripts/validate_repo.py` enforces their parity.

## Principles

1. Solve a concrete user problem rather than documenting a feature.
2. Use the HireData MCP as the source of truth for current schemas, objects, fields, and workspace state.
3. Inspect before proposing, preview before mutating, and verify after mutating.
4. Keep skills client-neutral; do not depend on one AI product's question or browser interface.
5. Put detailed, non-obvious knowledge in `references/` and keep `SKILL.md` concise.
6. Never include customer secrets, credentials, internal-only metrics, or unsupported legal and policy claims.
7. Require evidence that an update is at least as good as the version it replaces.

## Validate a contribution

Run the repository's dependency-free checks before opening a pull request:

```text
python3 scripts/validate_repo.py
```

The checks validate plugin metadata, skill structure, references, eval coverage, and the use-case catalog (valid slugs, website paths, and a catalog row for every build skill). They do not replace the fresh-context behavioral comparison described in [evals/RUBRIC.md](evals/RUBRIC.md).

## License and security

Released under the [Apache License 2.0](LICENSE). Report vulnerabilities privately using [SECURITY.md](SECURITY.md); do not open a public issue containing credentials, customer data, or an exploitable security problem.
