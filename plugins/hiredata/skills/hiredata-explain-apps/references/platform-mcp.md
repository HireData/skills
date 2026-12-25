# Building a plugin as an agent: the platform MCP

HireData's platform MCP server gives HireData super admins the same plugin operations as the editor, through two tools:

- `searchPlatformPlugins` reads.
- `savePlatformPlugin` writes.

Each tool takes an `operation` and its `arguments`. The tool lists its operations and their input; read those before a call rather than relying on the names here, because the live server is the source of truth.
Partners build plugins in the editor; this server is for HireData staff.

## Rules every call follows

- **The plugin is named by its slug** (for example `notetaker`), the same as in the editor's address.
- **Digests**: `show` returns the draft's `digest`. Every write needs the digest from the last read, and returns a new one. A write with a stale digest is refused: read again, then retry.
- **Arguments are checked strictly** against the operation's schema. A wrong type, a missing field or an unknown value answers `invalid_request` with the field and the allowed values. Nothing is coerced: `"false"` is not `false`.
- **Previews first**: `loadSkills` and `linkSkillRepository` answer with a preview and a `token` on the first call and change nothing. Show the preview to the person, then call again with the token.
- **Confirm with the person first** before `publish`, `approveVersion`, `declineVersion`, `retire`, `suspend`, `delegate`, `setPartnerPublishing`, `startDiscoverySignIn`, `endDiscoverySignIn` and `saveDiscoverySignInValues`.
  Before `publish`, read `publishPreview` and tell the person the version number and how many sign-ins end.
- **No secrets in headers**: put a key in a variable and reference it in the header template (`{"X-Api-Key": "{api_key}"}`).

## From nothing to a published plugin

1. **Create**: `savePlatformPlugin` `create` with `displayName` and, for an MCP server, `url`.
   With a `url` it adds the source, discovers the sign-in, adds the sign-in method and reads the tools of an open server. The result reports what happened.
2. **Read the draft**: `searchPlatformPlugins` `show` for the sources, sign-in methods, skills and the `digest`.
3. **Sources** (when there was no `url`, or for more sources): `saveSource` with a `type` of `mcp`, `api` or `webhook`.
   - `mcp`: then `discover`.
   - `api`: set `auth`, then `saveOperations` with the operations (each one becomes a tool; GET, HEAD and OPTIONS read, other methods write).
   - `webhook`: `saveEvents` with the full list of events.
4. **A server that needs a sign-in to list its tools**:
   - OAuth: `startDiscoverySignIn` returns a HireData link. The person opens it in a browser where they are signed in to HireData as the same user and finishes the server's sign-in there before it expires. Check the result with `discoverySignIn`.
   - Key or header: `saveDiscoverySignInValues` with the values.
   - Either way the tools are read into the draft.
5. **Tools**: `tools` lists them. `refreshTools` reads them again. `reviewTools` corrects a wrong read-only mark. `saveToolText` sets the name and description the agent and people see; an empty value returns to the original.
6. **Sign-in methods**: `saveSignInMethod` with `level` (`workspace` or `personal`) and `method` (`oauth`, `api_key`, `header`, `none` or `native`). A client secret is write-only.
7. **Listing**: `update` for the description, overview, example `prompts` (with `changes` and `tools`), developer, links, category, `availability` and `visibility`. `setImage` for the icon.
8. **Skills**, one of:
   - `saveSkill`, then `saveSkillFile` for supporting files; `describeSkill` writes a description.
   - `importSkill` with the whole `SKILL.md` as `content`.
   - `loadSkills` with a public GitHub `repository` (optional `ref` and `path`), an `archiveUrl` or an `archive`, once: preview, then `apply: true` with the `token` and the list of skills the person agreed to `remove`.
   - `linkSkillRepository` to keep a public GitHub repository in sync: preview, then call again with the `token`. Later: `syncSkillRepository`, `unlinkSkillRepository`.
9. **Rules and agents**: `saveRule`, `saveAgent` (`agentTools` lists the tool names an agent may list).
10. **Check**: `validate` lists blocking problems in plain words; `diff` compares the draft with the published version.
11. **Publish**: read `publishPreview`, tell the person, get their confirmation, then `publish` with an optional note.

## After publishing

- `versions`, `restoreVersion` and `discardDraft` work with the version history.
- `usage` shows workspaces, sign-ins and tool calls.
- `retire` and `restore`; `suspend` and `reinstate` (not for the HireData plugin).
- Partners: `partners` lists partner workspaces; `setPartnerPublishing` takes a `slugPrefix`; `approveVersion` and `declineVersion` take a `version` and a `note`; `delegate` hands a plugin to a partner.
- `importPlugin` creates a draft from an Agent Plugins archive at an https address.
- `exportSkill`, `exportRule` and `exportAgent` return the files.
