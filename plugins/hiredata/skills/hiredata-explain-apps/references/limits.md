# What is not possible yet

Say these plainly when someone asks for them, and offer the nearest thing that works.

- **Webhook events do not start automations yet.** A plugin can define and publish the events of a webhook source, and the editor says "Automations cannot start from these events yet." To start an automation from another system's events today, use the triggers of a native integration or of a custom app ("Create new app" in the store).
- **Plugin tools are not offered to outside AI clients.** The HireData MCP server that people connect from outside AI clients offers HireData's own tools only. An app's tools work inside HireData's own agent.
- **Skills on the HireData MCP server**: outside clients get HireData's own skills and the person's personal and workspace skills, not the skills of any other app, partner apps included.
- **Private repositories cannot be linked or loaded.** Linking and loading skills work with public GitHub repositories only.
- **One repository per plugin, and no version per skill.** Versions are kept per plugin.
- **API sources sign in with a key, a token, a user name and password, or OAuth2 client credentials.** An API that needs a person to sign in through a consent screen is not supported yet; put it behind an MCP server instead.
- **Only super admins bind a native app** to a plugin. Partners cannot.
- **The HireData app cannot be disabled, removed, retired or suspended.**
- **A partner cannot approve its own versions.** Its customers get a version only after HireData approves it; the partner's own workspaces can try it before that.
- **A skill's scripts are read, not run.** The agent can read every file of a skill, scripts included, and follow what they say; it cannot execute them.
- **HireData's own agent reads text files of a skill only.** An image, a PDF or another file that is not text is stored and listed, and an outside AI client can read it through the HireData MCP server, but the agent inside HireData is told that it cannot read it.
- **A file of a hand-made skill cannot be edited in place.** Remove the file and add the changed one. The instructions themselves can be edited.
- **Nobody edits a repository skill in HireData.** Change it in the repository, or unlink the repository to make its skills hand-made.
- **Members cannot add, disable or remove apps, or loosen a tool permission.** They can request an app and tighten permissions for themselves.
