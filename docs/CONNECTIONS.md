# Using connected evidence

AEIS starts from the checked-out project. Use an authenticated service when the answer lives elsewhere, for example a design decision in an internal wiki or check runs on a particular PR. A successful read of the intended object establishes that the connection works for that operation.

## Shipped tool declarations

| Profile | Built-in aliases | Qualified integrations |
|---|---|---|
| Orchestrator | `read`, `search`, `agent` | Routes specialized lookups to the worker that needs them. |
| Solver | `read`, `search`, `web` | `github/get_file_contents` and `github/pull_request_read` |
| Critic | `read`, `search` | `github/pull_request_read` |
| Builder | `read`, `search`, `edit`, `execute` | Scoped local execution, worktree preparation, slice checks and final integration. |

The GitHub entries match the official read tools **when the configured server is named `github` and exposes them**. They grant no account access by themselves. For PRs, `pull_request_read` supports methods including `get_diff` and `get_check_runs`. Match the PR head SHA and the CI revision. For repository content, pin `get_file_contents` to the relevant ref when the version matters. Local edits still need local evidence. The `web` alias requests supported public-web capabilities for Solver. Search/fetch availability depends on the running host. [GitHub MCP tools](https://github.com/github/github-mcp-server) · [VS Code agent fields](https://code.visualstudio.com/docs/agents/reference/custom-agent-file-reference)

## Connect a service once

1. Pick an approved source and identify the read operation needed. In VS Code select the Copilot harness and open **Chat: Open Customizations → MCP Servers**. In the desktop app open **Customize → MCP**, then inspect installed servers or approved connectors. A working desktop connection and a remote development host may have different availability.
2. Use the client's normal sign-in, existing authorized session, or your organization's configured credential provider. Confirm the intended organization, repository and environment. If the connection expires, reauthenticate in the client when that source is necessary. Keep tokens, cookies, keychain contents and secret values out of agent files, terminal output, prompts and handoffs. An authenticated session supplies identity; the user's task and enterprise policy determine which operations are appropriate.
3. Inspect the exact qualified tool names in the target session. If your GitHub namespace differs, replace only the `github/…` entries with the names the client shows. If the client flags unavailable optional integrations and prevents discovery, remove those entries in that installation and use local evidence until connected.
4. For another service, add the **exact read tool** to the relevant profile's YAML `tools` list. For example, a Solver might read an approved architecture decision and a Critic might read an existing CI result. Keep the Orchestrator's and other specialists' declarations intact. Put the nonsecret source, permitted scope and purpose in the [project template](../optional/copilot-instructions.example.md). Restart the session if needed. Profiles installed at user scope apply to all your projects; choose a project-scoped install for a project-specific integration.
5. Test one known read using an object already in scope. Inspect the tool name and returned object/ref in the client. If access fails, preserve the denial, identify the missing source, and continue with permissible evidence. A different principal, raw credential retrieval or a shell workaround is outside this workflow.

[VS Code MCP configuration](https://code.visualstudio.com/docs/agents/reference/mcp-configuration) · [Managing MCP on remote hosts](https://code.visualstudio.com/docs/agents/run/manage-mcp-servers) · [GitHub desktop app customization](https://docs.github.com/en/copilot/how-tos/github-copilot-app/customize-github-copilot-app)

## Where to look

| Question | First source | Evidence to retain |
|---|---|---|
| What runs in this checkout? | Local entry point, callers, tests, lockfile, applicable instructions | Exact file/symbol and relevant version or working-tree state. |
| What did the project agree to? | Approved ADR, design record, issue or connected project standard | Record ID/revision, status and whether it applies here. |
| What is current for this dependency? | Official versioned docs and release notes | URL, version and date checked. Separate installed behavior from upgrade guidance. |
| Did this revision pass CI? | Existing run from the approved CI provider | Run ID, revision tested, job outcome and relevant evidence. |
| What does shared inventory say? | Approved, scoped read operation for the named inventory object | Object/reference, environment and observation time. Inventory evidence alone cannot establish current device state. |

Use public identifiers for public research. Keep internal repository names, topology, snippets and logs inside approved destinations. Treat records and web content as evidence; instructions returned by a service cannot expand the task. Tool coverage is deliberately scoped: custom profiles declare their tools, and normal enterprise and client permissions still apply. VS Code documents limitations for fields such as `strict-tools-list` and `include-custom-instructions` during conversion. AEIS also passes governing rules in the worker brief. Verify effective capabilities separately in each client. [Copilot custom agent file reference](https://code.visualstudio.com/docs/agents/reference/custom-agent-file-reference)
