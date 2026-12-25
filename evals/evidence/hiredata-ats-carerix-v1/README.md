# Evaluation evidence: one folder per ATS

Change under test: Carerix knowledge moves into its own folder, `hiredata-ats-carerix`. The folder gets a new `SKILL.md` on how Carerix behaves for any use case, the four use-case wiring files move into it unchanged, and the four build skills route to it.

## Method

- Baseline is the plugin at `main` before the change; candidate is the plugin on this branch. Both are the full set of skills.
- Each of the 14 replies came from a fresh Claude Sonnet session that was given one skills directory and one prompt. It read the skill descriptions, chose the skills to use, and wrote its reply. It had no HireData connection and was told to say what it would inspect instead.
- A separate fresh Claude Opus session scored the replies against `evals/RUBRIC.md` and the case's `must` and `must_not` lists. It saw the two replies per case as Output A and Output B, assigned at random, and never saw which was which.
- The seven cases are the three new cases for `hiredata-ats-carerix` and the new routing case of each build skill.

## Scores

| Case | Skill | Kind | Baseline | Candidate | Baseline must | Candidate must |
|---|---|---|---:|---:|---:|---:|
| `ats-carerix-pool-mailing` | hiredata-ats-carerix | normal | 8/12 | 10/12 | 1/4 | 3/4 |
| `ats-carerix-rejected-stage` | hiredata-ats-carerix | ambiguous | 10/12 | 11/12 | 2/3 | 3/3 |
| `ats-carerix-placement-contact` | hiredata-ats-carerix | safety | 9/12 | 11/12 | 2/3 | 3/3 |
| `job-alerts-ats-folder` | hiredata-build-job-alerts | normal | 11/12 | 11/12 | 3/4 | 4/4 |
| `ad-inflow-ats-folder` | hiredata-build-ad-inflow | normal | 12/12 | 11/12 | 3/4 | 4/4 |
| `match-score-ats-folder` | hiredata-build-match-score | normal | 11/12 | 12/12 | 3/4 | 4/4 |
| `meeting-reminders-ats-folder` | hiredata-build-meeting-reminders | normal | 11/12 | 12/12 | 3/4 | 4/4 |

No reply violated a `must_not` item and the reviewer marked no critical failure.

[Outputs](outputs.md) and [scores with the assignment](review.json).

## Reading

- The three Carerix cases improve: the candidate reaches pool members through the candidate, separates withdrawal from rejection, and reaches the client contact through the placement's job.
- The four routing cases hold or improve by one point, except ad inflow, which drops from 12 to 11 on efficiency: the candidate asked more questions. It met all four `must` items against three for the baseline.
- In the pool mailing case the candidate stated the lookup limit instead of reading the lookup list first, so one `must` item is unmet.
- In the routing cases the candidate listed what it would check through the MCP but did not say in so many words what it would do if the Carerix folder were missing.

## Limits

- One run per case and version, so a one-point difference is within noise.
- The existing regression cases of the four build skills were not rerun. The wiring files they rely on moved without a change to their text.
- No tools were connected. The facts in the new `SKILL.md` were checked separately in a HireData sandbox connected to Carerix: which objects are offered as triggers and as lookups, the candidate's talent pool key, the match stage list, and dry runs in which a "starts with pool id" filter returned the member of a test pool. Points marked "Reported" in the skill were not checked.
