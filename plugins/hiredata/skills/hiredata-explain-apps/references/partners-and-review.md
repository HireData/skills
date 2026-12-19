# Partners and review

How a partner publishes its own plugins, and what HireData staff control.

## Switching a partner on

- Only HireData super admins switch publishing on, in the partner workspace's settings, where the switch for plugin publishing sits.
- Switching it on needs a short **slug prefix** that nothing else uses, prefilled from the workspace's own slug.
  Every plugin the partner creates gets an address that starts with it: a partner with prefix `ab` that creates "Notetaker" gets `/apps/ab-notetaker`. No other plugin may start with a claimed prefix.
- Switching publishing off closes the partner's editor. It does not suspend or retire any of its plugins, and the prefix stays.

## What a partner sees

- "Plugins" in the "Platform" part of the settings menu, with "Apps that {workspace} publishes."
- Only its own plugins and plugins HireData delegated to it. Someone else's plugin does not exist for the partner.
- The same editor as staff, without what it may not change:
  - "Visibility" offers only "Owner only" and "Customers of the owner".
  - No "Native app" source type, no "Suspend", and no approving its own versions.
  - On a delegated plugin: no "Retire" and no change of who sees it.
- A partner user without the manager role can read but not edit.

## From publish to customers

1. The partner presses the publish button. The toast says "Version {number} sent for approval".
   The plugin's state is "Pending approval" and the editor says "Version {number} waits for HireData's approval".
2. HireData staff open the plugin and choose "Approve" ("Approve version {number}?") or "Decline" ("Decline version {number}?") with a note.
3. Approved: the version is published as submitted and reaches the partner's customers while the partner link is live.
   Approving a version equal to the live one closes it as superseded and says so.
4. Declined: the state is "Declined" and the partner reads the note in the editor ("Version {number} declined").
   "Your own workspaces can still use it until you send a new version."

- Automatic tool updates from an MCP server still publish while a version waits. The waiting version stays pending.
- After the first approved publication of linked repository skills, repository changes publish without a new approval (see the skills reference).

## Trying a version before approval

- "Try it in this workspace before customers get it." The editor offers "Try in this workspace" on a waiting or declined version, only in the partner's own workspace.
  The partner's other workspaces in the same organization can try it too. Nobody else sees it.
- A partner manager may add, disable and remove such a plugin there without the app-management role.
- The app page shows "Pending approval" or "Declined" beside the name (the version number is in the tooltip).
- Sending a new version moves every workspace that tries the older one to the new one. Approval ends the trial.
- **Stopping**:
  - "Stop trying" returns the workspace to the live version, when one exists.
  - A plugin that was never approved has no live version to return to: use "Remove from this workspace", which asks to type the plugin's name.

## What staff control

- **Approve and decline** partner versions, with a note.
- **Suspend and reinstate** any plugin but the HireData plugin, from the editor's ⋯ menu. "Suspend {name}?" "Workspaces that have it can no longer use it until you reinstate it."
  Workspaces see it as "Unavailable". Reinstating gives each workspace back its own state. A partner can still edit and submit a suspended plugin.
- **Delegate** a HireData plugin to a partner, so the partner edits it and submits versions for approval.
- **Bind a native app**: only super admins add the "Native app" source type. A partner cannot create a plugin bound to a native app.
- **Switch partner publishing** on or off, with the slug prefix.
