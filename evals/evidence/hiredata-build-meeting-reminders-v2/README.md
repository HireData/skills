# Revised skill comparison

The control and revised skill ran in separate fresh contexts on the same synthetic capability descriptions and prompts. Each arm answered each request separately in a batch, with up to 130 words per answer. The control saw only the supplied fixture and prompts. The skill arm could also read the revised skill and its Carerix reference. A third context received randomized A/B pairs, expected behaviors and the repository rubric, with arm identities withheld until scoring. These scores cover the targeted prompts. Connected dry-run evidence is on the pull request.

| Case | No skill | Revised skill |
| --- | ---: | ---: |
| `meeting-reminders-booked-video` | 9/12 | 11/12 |
| `meeting-reminders-late-change` | 9/12 | 11/12 |
| `meeting-reminders-cancelled-stale` | 12/12 | 12/12 |

[Fixture, outputs, scores and reviewer notes](results.json)

Compared with v1, the skill starts by inspecting template 199, explains when its engine or mappings call for a fresh draft, and keeps the draft inactive when a queued occurrence cannot be verified. The normal-case criteria gained an explicit template-fit check. The revised description routes setup requests to this skill and leaves general automation tips to activation planning. The v1 and v2 scores came from independent model runs. On the cancellation case the control rose from 9 to 12 and the skill rose from 11 to 12. The new tie does not isolate the effect of any single change.
