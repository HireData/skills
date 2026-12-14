# Revised skill comparison

The control and revised skill ran in separate fresh contexts on the same synthetic capability descriptions and prompts. Each arm answered each request separately in a batch, with up to 130 words per answer. The control saw only the supplied fixture and prompts. The skill arm could also read the revised skill and its Carerix reference. A third context received randomized A/B pairs, expected behaviors and the repository rubric, with arm identities withheld until scoring. These scores cover the targeted prompts. Connected dry-run evidence is on the pull request.

| Case | No skill | Revised skill |
| --- | ---: | ---: |
| `job-alert-single-match-response` | 9/12 | 10/12 |
| `job-alert-dual-channel-replies` | 8/12 | 11/12 |
| `job-alert-recruiter-moved-match` | 9/12 | 11/12 |
| `job-alert-vacancy-shortlist` | 8/12 | 11/12 |

The first comparison scored 40/48 without the skill and 43/48 with it. Its match-triggered answer used interest labels without verifying the stored values and scored 8/12 against 11/12. The skill now explicitly binds both stored values and tests both choices and an unrelated edit. A fresh skill run answered all four prompts again. A new blinded reviewer scored those answers alongside the original control outputs. Both rounds are available in the results.

[Fixture, outputs, scores and reviewer notes](results.json)
