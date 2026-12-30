---
name: hiredata-ats-carerix
description: Apply what is specific to Carerix when working through HireData - which objects can start a flow and which can be searched, how talent pool members, match stages, meeting types and placement contacts are reached, and the Carerix wiring of each use case. Use when the request names Carerix or the workspace's connected ATS is Carerix, before choosing triggers, lookups, filters or record writes.
---

# Work in Carerix through HireData

Everything about Carerix lives in this folder. This file covers how the system behaves for any use case. Each file in `references/` holds the Carerix wiring of one use case and is named after that use case's slug.

Field keys, option values and ids differ per customer. Read them from the workspace through the HireData MCP every time, and never copy a stage id, meeting type or connection id from another workspace or from an example.

## Start with the workspace

1. Confirm the connected ATS is Carerix and read which objects the connection offers as triggers and which as lookups. The two lists differ.
2. For each object you will touch, list its lookup keys and its option lists before writing a filter.
3. Then open the wiring for the use case, if one exists:
   - [Ad inflow](references/ad-inflow.md)
   - [Job alerts](references/job-alerts.md)
   - [Match score](references/match-score.md)
   - [Meeting reminders](references/meeting-reminders.md)
   - [Pre-screening](references/pre-screening.md)
   - [CV collection](references/cv-collection.md)
   - [Client CV proposal](references/client-cv-proposal.md)
   - [Interview scheduling](references/interview.md)
   - [Fresh vacancies](references/publications.md)

## How Carerix behaves

Each point says how it was established. "Verified" means the HireData maintainers checked it in a HireData sandbox connected to Carerix in December 2026. "Reported" means seen in test builds but not confirmed. Check either one in the workspace before relying on it.

- **A match is an application.** One candidate on one job. A candidate has many matches over time, so resolve the exact match before writing. Verified.
- **The stage of a match is an option list.** The stage key holds an id from that list, and a separate display key holds the text. Rejection is several stages (by the client, by the recruiter, general), and withdrawal by the candidate is another. Read the list, map each requested outcome to its stage with the user, and filter on the ids you read. Verified.
- **Talent pool membership can start a flow but cannot be searched.** It is offered as a trigger object and not as a lookup object, so "everyone in pool X" cannot be found by searching memberships. Verified.
- **Pool members are reached through the candidate.** The candidate has a key for its talent pool memberships whose values begin with the pool's id followed by a dot. A candidate filter of that key "starts with `<pool id>.`" returned the members of a test pool. "Contains" also matches other pools whose id includes the same digits. Find the pool first, then filter candidates, then confirm the count against a pool of known size with a preview. Verified on small pools only.
- **A find step keeps a limited number of records.** A pool or selection larger than the step's maximum is cut off without an error. Read the maximum, compare it with the expected size, and tell the user when a mailing would be incomplete. Verified.
- **"Interview" is not one field.** Meetings carry a type from a workspace list, usually in the customer's language, and several types can count as an interview. Read the list and agree which types qualify. Verified.
- **A placement has no contact of its own.** The client contact is reached through the placement's job. When the job has no contact or the contact has no email address, there is nobody to send to; create the task and say so. Reported.
- **A second match for the same candidate and job may not exist.** Match ids appear to combine the job and the candidate. A duplicate check on "same candidate, same job" can therefore never fire; test it on real records before promising it. Reported.
- **Owners are not always HireData users.** A record's owner is a Carerix user. Match the owner to a workspace user before using them as sender, reviewer or task owner, and set a fallback. Reported.

## Before you finish

- Preview every lookup and filter on a record that should match and one that should not. A dry-run test lets every filter and branch pass and skips the start filter, so it does not prove a condition.
- Keep the automation an inactive draft. Activation, publication and anything that sends need the user's approval for that exact action.
- Report what you verified, what you assumed, and what the user must check in Carerix itself.

If a point above does not hold in the workspace, follow the workspace and tell the user what differed.
