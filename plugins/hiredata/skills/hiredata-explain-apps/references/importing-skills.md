# Skills in plugins

How staff and partners give a plugin skills: by hand, by importing a skill package, or by linking a GitHub repository that keeps them in sync.
All of it happens on the "Skills" tab of the plugin editor and reaches workspaces with a publish.

## What a skill package is

- A skill is a folder with a `SKILL.md` file and, if needed, supporting files beside it (for example `references/checklist.md`).
- `SKILL.md` starts with front matter that holds at least `name` and `description`, followed by the instructions.
  This is the open Agent Skills format that major AI clients read. Personal, workspace and app skills in HireData all use it, so a skill moves between them by export and import.
- **The handle** is the `name` in the front matter: lowercase words joined by hyphens, the same as the folder name.
- **The name people see** is, in this order: a title set in the skill's metadata, else the first level-one heading (`# …`) of `SKILL.md`, else the folder name. An export keeps that name.
- **The description** tells the agent when to use the skill. People see a short summary written from it, shown as "The agent uses this when: …".
- **Lenient reading**: a one-line `name` or `description` that strict YAML refuses, such as one with an unquoted colon, is read the way major clients read it. A front matter that is broken beyond that is refused.

## Writing a skill by hand

1. On the Skills tab, press "Create skill…".
2. Fill in "Name", "Description", "Instructions" and, if needed, "Category" and "Files".
   Leave "Description" empty to let HireData write it from the name and instructions.
3. Set "On by default" to decide whether workspaces start with the skill switched on. People can still switch an app skill off for themselves.
4. Publish the plugin.

## Importing a skill package

- "Import" on the Skills tab takes a `SKILL.md`, or a skill folder or archive with its files.
- A skill with the same name is updated; a new name adds a skill. The toast says "{count} skills imported".
- A package that breaks the Agent Skills rules is refused with the reason.
- "Export" gives the skill back as a folder with `SKILL.md` and every file.

## Linking a GitHub repository

Use this when the skills live in a repository and should stay up to date by themselves.

1. On the Skills tab, press "Link repository".
2. Fill in the dialog "Link repository":
   - "Repository": the repository address, for example `https://github.com/owner/repo`. "A public GitHub repository with skill folders. Its skills sync every night and are read-only here."
   - "Branch or tag": leave it empty for the default branch.
   - "Folder": the folder that holds the skill folders, for example `skills`.
3. Press "Preview". The preview lists every skill as "Added", "Changed", "Removed" or "Unchanged", and names the skills it skipped with the reason. Nothing changes yet.
4. Press "Link". The toast says "Repository linked" and the skills are in the draft.
5. Publish the plugin. A partner's publish waits for HireData's approval first.

What a person sees afterwards:

- **The repository row** at the top of the skills list: the repository name, the folder, and "Synced {time}" or "Sync failed {time}".
- **Its ⋯ menu**: "Sync now" reads the repository at once ("Skills updated" or "Skills are up to date"); "Unlink" asks "Unlink {name}?" and explains "Its skills stay as hand-made skills."
- **Repository skills are read-only** and carry a GitHub mark: "This skill comes from {name}. Change it in the repository." They can still be reordered and switched on or off by default.
- **Hand-made skills** beside them stay editable.

## How syncing behaves

- HireData reads every linked repository each night, and at once on "Sync now".
- **Before the first publication** of the repository's skills, a sync only updates the draft. Someone has to publish (and, for a partner, HireData has to approve) once.
- **After that**, a change in the repository publishes a new version by itself, with a note. Partners need no approval per change: approving the first publication is the control.
  A partner version that waits for approval gets the same skill changes and keeps waiting.
- **Removed from the repository**: the skill leaves the plugin with the next sync.
- **A hand-made skill with the same name**:
  - In the link preview it shows as changed, and the repository version replaces it.
  - After the link, a sync that meets a new hand-made skill with a repository skill's name fails and names it. Remove the hand-made skill and publish; the repository skill then takes over. The hand-made text stays in the version history.
- **A failed read** (repository gone or private, branch missing, no `SKILL.md` in the folder) changes nothing and is tried again the next night. The row says "Sync failed {time}".
- **One unreadable skill** is skipped with its reason; if an earlier version of it came from the repository, that version stays.
- Versions stay per plugin, not per skill.

## Skills from an MCP server

An MCP server can offer skills of its own next to its tools.

- HireData reads them when it reads the server's tools, so nothing has to be linked.
- They are read-only and carry the server as their source, like repository skills.
- When a server skill has the name of a skill the plugin already has, the tools still update and the skills do not; the editor names the skill. Rename or remove the hand-made skill, and the next read adds the server's.

## Loading skills once

An agent on the platform MCP can also load a repository or archive once, without linking it (see the platform MCP reference). Nothing syncs afterwards; the skills become hand-made skills.
