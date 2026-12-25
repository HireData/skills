---
name: hiredata-explain-apps
description: Teach and guide a person through apps and plugins in HireData, described the way they see the product (page, tab and button names). Use when someone asks how to find, add, sign in to, allow, disable or remove an app in a workspace; how to build, configure or publish a plugin in the plugin editor; how to import skills or link a skills repository; how partner plugins are approved; or how to do the same through the platform MCP plugin operations.
---

# Explain apps and plugins in HireData

This skill is documentation for teaching.
It holds what a person can do with apps and plugins in HireData, and what they see while they do it.
Use it to explain, to walk someone through a task step by step, or to answer "why can I not …".

## Two names for one thing

- **App** is what a workspace sees: an entry in the app store under Settings → Apps, with its own app page.
- **Plugin** is what HireData staff and partners build in the plugin editor under Settings → Plugins.
- Publishing a plugin is what makes it an app in the store.
  One plugin can bring tools (from an MCP server or an API), skills, rules, agents and example prompts.

## Teach from the person's seat

1. Find out who the person is before you explain anything: a workspace **owner or admin** (a manager), a **member**, a **partner** that publishes its own plugins, or **HireData staff**.
   What they see and may do differs per role; each reference says what each role sees.
2. Find out what they are trying to do, and open the one reference below that covers it.
3. Walk them through it with the names the interface shows, in the order they meet them: the page, then the tab, then the button.
   Quote labels exactly as written in the reference, in English.
4. When something they ask for is not possible yet, say so plainly and give the nearest thing that is possible.
   The limits are in [references/limits.md](references/limits.md).
5. When you can read their HireData workspace through an MCP server, check the real state (is the app added, is the person signed in) before you explain.
   Change nothing on their behalf unless they ask, and confirm before anything that publishes, removes or ends sign-ins.

## Where to read

- **Using apps in a workspace** (store, app page and its tabs, adding and requesting, signing in, tool permissions, skills, rules and agents of an app, disabling and removing, "Unavailable"): [references/using-apps.md](references/using-apps.md).
- **Building a plugin** (the editor and its tabs, sources, sign-in methods, tools, listing, visibility, publishing and versions): [references/building-plugins.md](references/building-plugins.md).
- **Skills in plugins** (what a skill package is, creating, importing, linking a GitHub repository, sync): [references/importing-skills.md](references/importing-skills.md).
- **Partners** (slug prefix, approval, trying a version, what staff control): [references/partners-and-review.md](references/partners-and-review.md).
- **Doing it as an agent** through the platform MCP plugin operations: [references/platform-mcp.md](references/platform-mcp.md).
- **What is not possible yet**: [references/limits.md](references/limits.md).

## Status of this guidance

This skill describes a release that is new.
Labels and limits can change after release; when the screen a person describes differs from this guidance, trust the screen and say that the guidance may be behind.
