# Using apps in a workspace

What owners, admins and members see and do with apps.
"Manager" below means a workspace owner or admin.

## The app store

- **Where**: Settings → Apps. The page is called "Apps", with the line "Add apps for your automations and the agent."
- **First visit**: a workspace without a core system first sees "Which system do you work in?" with a list of systems.
  "Skip for now" goes straight to the store.
- **The core app**: the workspace's own ATS or other core system sits at the top with the label "Core app" and an "Open app" button.
  Other core systems stay hidden behind it unless the workspace added them.
- **Finding an app**: "Search apps", the filters "All", "Added", "ATS", "HRIS", "CRM", "Communication", "Other", "Custom" and "Requested", and the sort "A to Z" or "Most used".
  The list has the sections "Added", "Recommended" and "Available apps", then one section per category with "Show all {count}".
- **The state on a card**: "Connected", "Active", "Signed in", "Not signed in", "Needs attention" or "Unavailable", or a button "Add" (managers) or "Request" (members).
- **What a workspace sees**: apps published for everyone, its own custom apps, apps for customers of an integration while the workspace has a matching active connection, and apps a partner publishes for its customers while the partner link is live.
  Any other app does not exist for that workspace: its page answers "not found".
- **"Create new app"** makes a custom app that only this workspace sees. Custom apps are a separate feature; this skill does not cover them.

## The app page

- **Address**: every app has one fixed address, `/apps/<slug>`. The slug comes from the app's name when it is created and never changes, also not when the app is renamed.
- **Header**: the app's name, the tabs, one action button that fits the app's state and the person's role, and a ⋯ menu.
- **The action button** is one of "Add", "Request", "Requested", "Sign in", "Sign in again", "Connect", "Enable", or nothing.
- **The ⋯ menu** holds "Decline request" (managers, when someone asked), "Withdraw request" (your own request), "Sign out" (with the account you are signed in as) and, for some apps, "Open statistics".
- **Tabs**:
  - "Overview", "Tools" and "Skills" for everyone.
  - "Rules" and "Agents" only when the app brings them.
  - "Members" and "Settings" only for managers. "Members" appears only for an app where each person signs in.
  - Native integrations such as an ATS also show their connections; this skill does not cover connection settings.
- **Overview**: the short description, "Try asking" with example prompts, "Includes" with the number of tools, skills, rules and agents, "About", and "Details" with "Your sign-in", "Developer", "Version", "Category" and "Links" (a documentation link is marked "Documentation").
  Managers also see "Requested by" while a request is open.
  The counts are exactly what the Tools and Skills tabs list for this person.

## Adding an app or asking for one

- **A manager adds**: "Add" on the card or the app page. A confirmation shows and the app's page opens. Adding is recorded in the workspace activity.
- **A member asks**: "Request" on the app page, with an optional note. The button then reads "Requested".
  - Colleagues who press "Request" join the same request.
  - Every new requester causes one email to the people who may add apps, with the note and a link to the app page. Asking twice sends nothing new.
  - The note is private: the requester sees their own note; managers see who asked.
  - The requester can "Withdraw request" from the ⋯ menu. The filter "Requested" shows a member only their own requests.
- **A manager answers**: "Add" approves the request; "Decline request" in the ⋯ menu declines it. Once the app is added, nobody can ask for it again.

## Signing in

An app's maker decides how it signs in. A person meets one of these:

- **No sign-in**: every member can use the tools as soon as a manager adds the app.
- **Workspace sign-in**: one sign-in for the whole workspace, made by a manager. Everyone in the workspace uses it.
  The maker sees such a sign-in marked "Depends on one person": when that person leaves the workspace, the app needs a new sign-in.
- **Personal sign-in**: each person signs in with their own account, so the agent only sees what that person can see in the other system.
  A member who has not signed in sees "Sign in" on the app page; their tools are not available to them until they do.
- **How it looks**: "Sign in" opens the other system's sign-in window. It closes itself when done and the page shows "Signed in".
  For an app that asks for a key, a dialog "Sign in to {app}" asks for the values; HireData checks them before it saves them.
- **"Sign in again"**: the app changed its sign-in in an update; the earlier sign-in no longer counts. The Overview says "Signed out after an update".
- **Rules that help explain odd states**:
  - One sign-in per person per workspace for a personal app, and one per workspace for a workspace app. Signing in again replaces the old one. A person in several workspaces signs in in each.
  - Expired sign-ins renew by themselves. When the other system refuses that, the person is asked to sign in again.
  - "Sign out" revokes the sign-in at the other system.
  - Removing a person from the workspace ends their sign-ins there.
- **Members tab** (managers): each person with their HireData email, the account their sign-in belongs to, and "Signed in" or "Not signed in". The sign-in date is in the tooltip of "Signed in".

## Tool permissions

- **Read or write**: tools are grouped as "Read-only" and "Write or delete". A tool counts as read-only only when its maker marks it so; every other tool counts as a change.
  Two rarer groups: "Interactive" ("Shows its own interface in the chat.") and "App only" ("Used by the app's interface, not by the agent.").
- **The three values**, on every tool row and on every group:
  - "Allowed": "Runs without asking".
  - "Needs approval": "Asks you first".
  - "Blocked": "The agent cannot use it".
  A group shows "Mixed" when its tools differ.
- **The default** (Settings tab → "Default for tools", managers): "Allowed if read-only", "Needs approval" or "Blocked". "Applies to every tool you have not set, also new ones."
  "Allowed if read-only" is the default: reads run and changes ask.
- **Workspace and person**:
  - A manager's choice is the workspace value and wins over the default.
  - A member can only tighten a tool for themselves (Allowed, then Needs approval, then Blocked), never loosen it. Another person's choice never affects you.
  - "Differs per person" marks a value that people set differently.
- **In the chat**: a tool that needs approval shows an approval card; it runs unchanged once approved, and asks again if the tool changed in between. An allowed tool still follows the approval level of the chat.
- **New versions of a tool**: a restriction carries over with the stricter value and never loosens. A personal "Allowed" is decided again.
- **"Not with your sign-in"**: a closed group at the bottom of the Tools tab with the tools your sign-in does not offer.
- **The HireData app**: its tools follow the person's role. A tool the role does not permit is not listed at all; the agent says that an owner or admin can do it.

## Skills, rules and agents of an app

- **Skills tab**: each skill with "The agent uses this when: …". The switch turns the skill off or on for you only. The arrow opens the skill to read its instructions, files and tools.
  App skills stay with their app: they are not in the workspace's own skills, and nobody can edit them there.
- **Rules tab**: instructions the agent follows only in a turn where someone picks this app, one of its skills or one of its agents. HireData, workspace and personal instructions win over them.
  Managers get a switch per rule for the workspace; members see the list without switches.
- **Agents tab**: agents someone can pick in the chat, each with its own instructions and tools. Managers switch each one on or off for the workspace.
  In the chat, the picked agent shows as "Agent: {name}" and stays for that chat until the person changes it or chooses "Remove agent". "{name} is unavailable" means it was switched off or the app is no longer usable.

## Using an app in the chat

- A chat starts with HireData's core tools only. An app's tools join when the person mentions the app (type @ and pick it under "Apps"), names it, or the agent searches for a matching tool.
- Mentioning an added app gives the agent its skills, tools and example prompts. Mentioning an app that is not added gives the agent only a link to its page, with "Request" for a member and "Add" for a manager.
- The agent's home offers at most three starters, one per usable app, taken from the apps' example prompts.

## Disabling and removing

- **Disable** (Settings tab → "Disable {app}", managers): "Settings and sign-ins stay, so you can enable it again."
  Automations that use the app stay active, but new runs are skipped with a warning until a manager presses "Enable". Waiting runs keep waiting.
- **Remove** (Settings tab → "Remove {app}", managers): the dialog "Remove {app}?" lists what ends, and the manager types the app's name to confirm.
  - "Every sign-in to {app} in this workspace ends."
  - "Automations that are suspended": every automation that depends on the app is suspended; its activity says "suspended" with the reason, which is different from paused. It cannot be activated while the app is removed.
  - Waiting runs of those automations are cancelled.
  - The workspace's skill switches and settings for the app are cleared; for a native integration, its connections are removed.
- **The HireData app** is part of every workspace and cannot be disabled or removed.
- **The Email app** is the exception: removing it stops sending from its domains, but does not suspend automations; the dialog says which email steps are blocked.

## An app marked "Unavailable"

- HireData can suspend an app for every workspace. People then see "Unavailable", with the tooltip "HireData has made this app unavailable for now."
- It behaves as disabled: no action button, nobody can add, enable or sign in, and the agent gets none of its tools, skills, rules, agents or starters. The card menu keeps only "Open app" and "Remove".
- A workspace that never added it does not see it at all.
- When HireData reinstates it, each workspace gets back the state it had.

## A version the workspace is trying

Only a partner's own workspaces see this (see the partners reference).

- Beside the app's name: "Pending approval", or "Declined" when HireData declined it, with the version number in the tooltip.
- The page says "This workspace tries version {number} before HireData approves it" or "This workspace uses version {number}, which HireData declined".
