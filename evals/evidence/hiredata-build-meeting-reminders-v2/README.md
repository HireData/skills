# Revised skill comparison

The control and revised skill ran in separate fresh contexts on the same synthetic capability descriptions and prompts. Each arm answered each request separately in a batch, with up to 130 words per answer. The control saw only the supplied fixture and prompts. The skill arm could also read the revised skill and its Carerix reference. A third context received randomized A/B pairs, expected behaviors and the repository rubric, with arm identities withheld until scoring. These scores cover the targeted prompts. Connected dry-run evidence is on the pull request.

| Case | No skill | Revised skill |
| --- | ---: | ---: |
| `meeting-reminders-booked-video` | 9/12 | 11/12 |
| `meeting-reminders-late-change` | 9/12 | 11/12 |
| `meeting-reminders-cancelled-stale` | 12/12 | 12/12 |

[Fixture, outputs, scores and reviewer notes](results.json)
