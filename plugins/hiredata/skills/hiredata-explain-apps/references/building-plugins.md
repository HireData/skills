# Building a plugin

How HireData staff and partners build a plugin in the plugin editor, and what each part does once published.
A partner sees the same editor with fewer choices; the differences are in the partners reference.

## Where and who

- **Where**: Settings → Plugins, under "Platform". The list says "Apps that HireData publishes to every workspace." for staff, or "Apps that {workspace} publishes." for a partner.
- **Who**: HireData super admins, and partners whose publishing HireData switched on. Nobody else sees the menu item.
- **The list**: columns "Name", "Sources", "Owner", "State", "Workspaces" and "Updated", sorted by the number of workspaces, largest first. "Search plugins" finds one.
  States are "Draft", "Published", "Retired", "Pending approval", "Declined" and "Suspended".

## Creating a plugin

1. Press "New plugin". The sheet "New plugin" asks for a "Name" and an "MCP server URL" (for example `https://mcp.example.com/mcp`).
2. Press "Create plugin".
   - With an address, HireData adds the server as the first source, finds out how it signs in, adds that sign-in method and, when the server is open, reads its tools.
   - When the server cannot be reached, the plugin is still created and the editor says why first.
   - Leave the address empty for a plugin that has only an API, webhook events, skills, rules or agents.
3. The editor opens at `/plugins/<slug>`. The slug is made from the name once and never changes; the app page is `/apps/<slug>`. When the name is taken, the slug gets a number.

## The editor

- **Header**: the plugin's name (editable), a state such as "Pending approval", "Retired" or "Suspended", the tabs "Listing", "Sources", "Sign-in", "Tools", "Skills", "Rules" and "Agents", the publish button, and a ⋯ menu.
- **The ⋯ menu** ("Plugin actions"): "Open store page", "Show versions", "Retire" or "Restore", and for staff "Suspend" or "Reinstate".
  A partner's waiting or declined version also offers "Try in this workspace", "Stop trying" or "Remove from this workspace", on the banner above the editor and in the version list.
- **Saving**: every change saves by itself a moment after typing stops, into the draft. Workspaces see nothing until the draft is published. A plugin has one draft at a time.

## Listing

- **Usage**, above the listing of a published plugin: the tiles "Workspaces", "Sign-ins" and "Tool calls", a chart of tool calls, and the workspaces that have the app ("Search workspaces", ten per page).
- **Fields**: "Icon" (PNG, SVG, WebP or JPG up to 2 MB), "Short description" (up to 300 characters, shown above "Try asking"), "Category", "Developer" and "Overview" (formatted text for the app page).
- **"Example prompts"** ("Add prompt"): shown as "Try asking" on the app page and used as starters on the agent's home.
  - "Changes data": offer the prompt only to people who may change data.
  - "Tools it needs": offer the prompt only to people who may use all of those tools. A tool the plugin does not have is flagged.
- **"Links"** ("Add link"): a label, a URL and an icon. Mark a link as "Documentation" to show it as the app's documentation.
- **"Availability"**: "Listed" lets workspaces add the app themselves. "Always on" is how the HireData app is set: part of every workspace and impossible to remove. Use "Listed".
- **"Visibility"**: who can find the app.
  - "Everyone": every workspace.
  - "Owner only": only the owner's own workspace.
  - "Customers of an integration": workspaces with an active connection to a chosen integration.
  - "Customers of the owner": a partner's customer workspaces, while the partner link is live.

## Sources

A source is where the tools or events come from. "Add source" adds one; each source card has "Name", "Type", and the parts of its type, with "Remove" at the bottom.

- **"MCP server"**: "Gives the agent the tools of an MCP server."
  - "Address": the https address of the server. An address on an internal network is refused.
  - "Discover" reads how the server signs in (OAuth, or no sign-in) and, for an open server, its tools.
  - When the server lists its tools only after a sign-in, the Tools tab says "The server asks for a sign-in before it lists its tools." Connect "Sign-in to read tools" on the source: "Connect" opens the server's sign-in in a window, or asks for key values for a server that uses a key.
    "HireData uses this sign-in only to read the server's tools." It is never offered to a workspace. It shows "Connected as {account}", "Expired" with "Connect again", or "Disconnect".
  - "Variables" ("Add variable"): values a sign-in supplies, such as an access key. Mark them "Secret" and "Required" as needed.
  - "Headers" ("Add header"): header templates that use the variables, for example `{calendar_key}`. Never type a secret into a header itself; publishing refuses it.
  - After publishing, HireData reads the tools of every published MCP server once a day. Changed tools are published as an automatic version that keeps every sign-in and restriction; a tool the server no longer lists leaves at once. A draft stays unpublished but gets the new tools.
- **"API"**: "Gives the agent the operations of an HTTP API as tools."
  - "Address": the base address of the API.
  - "Sign-in": "None", "API key", "Bearer token", "Basic auth" or "OAuth2" (client credentials). "How HireData signs in to this API; each workspace fills in its own key or password."
    An API key must name its header, and OAuth2 must name a token address, before publishing.
  - "Operations" → "Import operations": the same import dialog as the HTTP request task in automations. Paste a description, upload a file or give a link (OpenAPI, Swagger, a Postman collection, Markdown with requests, or curl), then pick one or several operations.
    Importing again replaces an operation with the same key and keeps the others.
  - Each operation becomes a tool. GET, HEAD and OPTIONS count as read-only, every other method as a change, and each operation has its own read or write control.
  - The agent never sees the key. When it leaves out a required input, it is told which input is missing and the API is not called.
- **"Webhook"**: "Describes the events another system sends to HireData."
  - "Events" ("Add event") with an "Event name" each, and the headers the sender must send.
  - The editor says "Automations cannot start from these events yet."
- **"Native app"**: "One of HireData's own integrations." Only super admins see this type. "A native app belongs to one plugin."

## Sign-in

The Sign-in tab lists the sign-in methods per source. Discovery fills them in for an MCP server; "Add sign-in method" adds one by hand.

- **"Level"**: "Workspace" (one sign-in for the workspace, marked "Depends on one person") or "Personal" (each person signs in).
- **"Method"**: "OAuth", "API key", "Header", "None" or "Native".
- **OAuth details**: "Registration" ("Dynamic", "Client metadata document" or "Pre-registered"), "Client ID", "Client secret", "Client metadata URL" and "Scopes".
  A client secret is stored encrypted and is never shown again.
- HireData registers itself once at a server and reuses that registration for everyone.
- Changing a source's sign-in ends the sign-ins made for the old one. The publish dialog says how many.

## Tools

- The table lists each tool with its source and "Kind": "Read-only" or "Write or delete". "Discover tools" reads the tools again; "Checked {time}" or "Check failed {time}" says when.
- **Correct the kind**: set a tool to read-only or write when the server's mark is wrong. The row then says "The server says {kind}"; "Follow the server" removes the correction. The kind decides the default permission in workspaces.
- **"Edit name and description"**: the name and description the agent and people see. The original text shows as the placeholder; "Leave a field empty to use the original text." The edit survives a new discovery or import.
- Corrections and edited texts reach workspaces with the next publish.

## Skills, rules and agents

- **Skills**: see the skills reference. In the editor each skill has a switch, "On by default", for whether workspaces start with it on.
- **Rules** ("Create rule…", "Import", "Export"): "Instructions the agent follows when someone picks this app, one of its skills or one of its agents." Each rule has a key, a line that says when it applies, and its text. A rule over the size limit blocks publishing.
- **Agents** ("Create agent…", "Import", "Export"): "Agents someone can pick in the chat, each with its own instructions and tools."
  - The tool list narrows what the agent may call: no list means every tool the person may already use, an empty list means no tools.
  - An agent can keep some of the plugin's skills on.
  - Agents and rules are Markdown files with front matter, so they import from and export to other plugins and agent tools.

## Publishing and versions

1. Press the publish button. "Needed before publishing" lists what still blocks it.
2. The dialog "Publish version {number}?" shows the changes, grouped as "Added", "Changed" and "Removed", and takes a short note.
   It warns "Ends {signIns} in {workspaces}." only when the publish ends sign-ins.
3. Confirm. The toast says "Version {number} published". A partner's publish says "Version {number} sent for approval" instead.

- A published version never changes. Existing sign-ins get the new tools without signing in again, and restrictions that workspaces set carry over.
- "Show versions" opens the version history: restore an earlier version into the draft and publish it again, or throw the draft away.
- "Retire": "Retire {name}?" "Workspaces can no longer add it." "Restore" brings a retired plugin back. Retiring withdraws a version that waits for approval.
- The HireData plugin cannot be retired, suspended or hidden.
