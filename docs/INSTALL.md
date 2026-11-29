# Install, update and remove

Prefer the native plugin manager for global installation and updates. Use only one AEIS source at a time. Disable or remove loose prototype copies first, and back them up if customized. Native plugin cache directories are managed by the client; do not edit installed cache contents. Repository defaults are optional and must be merged, never overwritten. Managed enterprise policy takes precedence.

## Native plugin (recommended)

| Client | Install | Update | Uninstall |
|---|---|---|---|
| VS Code | [Deep link](https://vscode.dev/redirect?url=vscode%3A%2F%2Fchat-plugin%2Finstall%3Fsource%3Dcamvandy%252Faeis%26plugin%3Daeis), or **Chat: Open Customizations** → **Browse** → **Configure Marketplaces** → add `camvandy/aeis` → install **aeis** | **Chat: Update Plugins** | Customizations → **Plugins** → aeis → **Uninstall** |
| Copilot CLI | `copilot plugin marketplace add camvandy/aeis` then `copilot plugin install aeis@camvandy-tools` | `copilot plugin update aeis@camvandy-tools` | `copilot plugin uninstall aeis@camvandy-tools` |
| Copilot app | **Customize** → marketplace settings → add `camvandy/aeis` → **Browse** → **Install** | Manage under **Installed** | Disable or remove under **Installed** |

VS Code automatically discovers plugins installed by the Copilot CLI (`~/.copilot/installed-plugins/`). Select the **Copilot** harness in VS Code. In the CLI, start a session with `copilot --agent aeis:aeis-orchestrator --model claude-opus-5.5` or choose the agent with `/agent`.

### Versions and pinning

The marketplace catalog lives at `.github/plugin/marketplace.json` and points to `./plugins/aeis` in the same repository. A marketplace added as `camvandy/aeis` therefore tracks the default branch (`main`), and Git tags do not change what a floating marketplace installs. To pin a version, add the marketplace with a ref:

- `camvandy/aeis#v1.0.0` pins a release tag. Release tags are immutable once published.
- `camvandy/aeis#<full-40-character-sha>` pins an exact commit.

In VS Code, the same syntax works in `chat.plugins.marketplaces`. In a repository settings file, add `"ref": "v1.0.0"` to the marketplace `source`. To move to a new version, change the ref.

The Copilot CLI records the pin as `ref` in `~/.copilot/settings.json` and won't re-register a marketplace that already exists. To change a CLI pin, for example to move to a newer release or back to an older one:

```sh
copilot plugin marketplace remove camvandy-tools --force   # also uninstalls aeis
copilot plugin marketplace add camvandy/aeis#v1.0.0
copilot plugin install aeis@camvandy-tools
```

### Repository default (optional)

To recommend AEIS to everyone working in one repository, merge [`repository-settings.example.json`](../optional/repository-settings.example.json) into that repository's `.github/copilot/settings.json`. Copilot CLI, VS Code and Copilot cloud agent read `extraKnownMarketplaces` and `enabledPlugins`. This recommends the plugin but does not make it mandatory. Personal overrides belong in `.github/copilot/settings.local.json`, which should not be committed.

## Optional offline installer

The manual profile installer is deliberately offline and uses only the Python 3.10+ standard library. It supports global and repository destinations. It never downloads code, changes Copilot settings, installs MCP servers, starts background processes or edits application files. `--home` selects an explicit Copilot home for managed setups. `--repo` must be an existing Git repository root. The installer does not manage native plugins.

| Command | Behavior |
|---|---|
| `install` | Installs globally unless `--repo` is supplied; refuses existing differing files |
| `init --repo PATH` | Same install operation, scoped to a Git repository |
| `doctor` | Reports missing, managed, identical or conflicting profiles |
| `update` | Replaces only files previously recorded by the installer and still matching their recorded hashes |
| `uninstall` | Removes only matching managed files; refuses if any have changed |
| `version` | Prints version of extracted distribution |

Add `--dry-run` to any mutating command; it writes nothing. A small hash receipt is stored in the user's Copilot home under `aeis-installations/`, not in target repositories, so personal changes are never overwritten. An identical pre-existing manual install is not silently adopted; back it up or remove it yourself before installing. If an install is interrupted or files are edited concurrently, run `doctor` and recover manually. The installer provides no cross-process locking or crash-atomic multi-file guarantee. It is optional and does not run during chat.

**Offline install.** Download `AEIS-Copilot-vX.Y.Z.zip` and `SHA256SUMS.txt` from a [release](https://github.com/camvandy/aeis/releases) and verify them with `sha256sum -c SHA256SUMS.txt` (on macOS, `shasum -a 256 -c SHA256SUMS.txt`). You can also run `gh release verify-asset vX.Y.Z AEIS-Copilot-vX.Y.Z.zip -R camvandy/aeis`. Then extract the archive and run `python scripts/aeis.py install`. `AEIS-Agents-vX.Y.Z.zip` contains only the four profiles and the license, for manual copying to `~/.copilot/agents/` (Windows: `%USERPROFILE%\.copilot\agents\`) or `.github/agents/`.

**Manual update.** Download and verify the new release, close active AEIS sessions and extract it to a separate directory. Run the new installer's `update` with the same destination, then restart your session and retest. To roll back, extract a prior verified release and run its `update` command. Repository teams may prefer version-controlled `.github/agents` profiles; avoid mixing them with a global AEIS install.

## Client smoke test

1. Check that only the Orchestrator is user-selectable and that the specialists can be invoked by name.
2. Select Opus explicitly.
3. Run the read-only parallel example in [ARCHITECTURE.md](ARCHITECTURE.md). Inspect the actual named invocations and overlap, and confirm that no files were edited and the intended model was used.
4. Test implementation in a disposable repository.

`strict-tools-list` and `include-custom-instructions` are not forwarded by VS Code for plugin agents, so keep normal approval controls in place. Check credit telemetry where it is exposed (`chat.subagents.showCreditUsage`). Run the same checks in the desktop app. Do not certify support until you have observed it.

References: [VS Code plugins](https://code.visualstudio.com/docs/agent-customization/agent-plugins), [authoring reference](https://code.visualstudio.com/docs/agents/reference/agent-plugin-reference), [Copilot CLI plugins](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/plugins-finding-installing), [GitHub plugin formats](https://docs.github.com/en/copilot/reference/plugin-and-marketplace-reference).
