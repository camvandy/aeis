<div align="center">

# 🧠 AEIS — Adaptive Engineering Intelligence System

**Lightweight, adaptive multi-agent orchestration for GitHub Copilot.**

Four native Copilot agents that investigate, compete, criticize, build and verify — with no frameworks, runtime, services or files added to your projects.

[![Validate](https://github.com/camvandy/aeis/actions/workflows/validate.yml/badge.svg)](https://github.com/camvandy/aeis/actions/workflows/validate.yml)
[![Release](https://img.shields.io/github/v/release/camvandy/aeis?sort=semver)](https://github.com/camvandy/aeis/releases/latest)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Agent Plugins 1.0](https://img.shields.io/badge/Agent%20Plugins-1.0-8A2BE2)](https://agent-plugins.org)

[**Install in VS Code**](https://vscode.dev/redirect?url=vscode%3A%2F%2Fchat-plugin%2Finstall%3Fsource%3Dcamvandy%252Faeis%26plugin%3Daeis) · [Copilot CLI](#-copilot-cli) · [Copilot app](#-github-copilot-app) · [Architecture](docs/ARCHITECTURE.md) · [Acceptance tests](docs/ACCEPTANCE.md)

</div>

---

## ✨ What AEIS does

AEIS turns Copilot into a small engineering team that is coordinated by one **Orchestrator**:

- 🏁 **Competitive discovery:** independent Solvers explore competing designs in parallel, without seeing each other's answers.
- 🔍 **Independent criticism:** a fresh Critic tests every material candidate against your requirements.
- 🧬 **Evolutionary refinement:** the strongest evidenced design is kept, refined or reopened when new evidence contradicts it.
- 🛠️ **Isolated implementation:** one Builder writes, or several Builders work in separate Git worktrees with a single integration owner.
- ✅ **Verified delivery:** work is called *verified* only when the required checks pass on the final revision **and** a fresh Critic has reviewed that exact change.
- 🪶 **Zero footprint:** native agent files only. AEIS has no orchestration engine, dependencies, memory database, background service or call limit.

AEIS routes by impact: a simple lookup is answered directly, while consequential decisions get parallel Solvers and a Critic.

## 🧩 Architecture

| Agent | Role | Tools | In picker |
|---|---|---|---|
| **AEIS Orchestrator** | Frames the work, dispatches workers in parallel, decides and reports | `read`, `search`, `agent` | ✅ |
| **AEIS Solver** | Read-only investigation, competing designs, current vendor guidance | `read`, `search`, `web`, `github/get_file_contents`, `github/pull_request_read` | hidden |
| **AEIS Critic** | Read-only independent review of designs and exact revisions | `read`, `search`, `github/pull_request_read` | hidden |
| **AEIS Builder** | Implementation, checks, worktree slices and integration | `read`, `search`, `edit`, `execute` | hidden |

```mermaid
flowchart TD
    U[Developer] --> O[Principal Orchestrator]
    O --> A[Solver A: existing design]
    O --> B[Solver B: competing approach]
    O -.-> C[Solver C+: distinct uncertainty]
    A --> R[Independent Critic]
    B --> R
    C --> R
    R --> E[Retain, refine or reject]
    E -->|New evidence needed| O
    E -->|Read-only| P[Answer or plan]
    E -->|Authorized implementation| I[Builder: one writer or isolated slices]
    I --> V[Integrated checks and fresh Critic]
    V -->|Local defect| I
    V -->|Design premise invalidated| O
    V -->|Verified| F[Deliver]
```

All four profiles request **Claude Opus 5.5** with **medium** reasoning effort. See [architecture and daily use](docs/ARCHITECTURE.md).

## 🚀 Install

AEIS is a native [Agent Plugins 1.0](https://agent-plugins.org) plugin published through the `camvandy-tools` marketplace in this repository. Install it **once per machine**; it then works in every project. Your repositories stay untouched.

### 🟦 VS Code

1. Click [**Install AEIS in VS Code**](https://vscode.dev/redirect?url=vscode%3A%2F%2Fchat-plugin%2Finstall%3Fsource%3Dcamvandy%252Faeis%26plugin%3Daeis) and confirm the prompts.
2. Alternatively, run **Chat: Open Customizations**, select **Browse** → **Configure Marketplaces** → **Add Marketplace**, enter `camvandy/aeis`, then install **aeis**.

Agent plugins must be enabled (`chat.plugins.enabled`, on by default) and you must use the **Copilot** harness. Plugins installed with the Copilot CLI are also discovered by VS Code automatically.

### ⌨️ Copilot CLI

```sh
copilot plugin marketplace add camvandy/aeis
copilot plugin install aeis@camvandy-tools
copilot --agent aeis:aeis-orchestrator --model claude-opus-5.5
```

In an interactive session you can also pick the agent with `/agent`.

### 🖥️ GitHub Copilot app

Open **Customize**, use the marketplace settings control next to the marketplace dropdown to add `camvandy/aeis`, then find **aeis** under **Browse** and select **Install**.

### 💬 First prompts

Start a new session, select **AEIS Orchestrator** and choose **Claude Opus 5.5** in the model picker if your plan allows it. Then ask naturally:

> Compare two designs for this feature against our current repository and standards. Read-only.

> Implement the approved design and independently verify the final changes.

The three specialists are hidden from the picker and are called by the Orchestrator.

## 📦 Installation options

| Scope | How | Files added to your repo |
|---|---|---|
| **Global (recommended)** | Marketplace plugin, as above | None |
| **Pinned version** | Add the marketplace as `camvandy/aeis#v1.0.0` (or a full commit SHA) | None |
| **Team default for one repo** | Merge [`repository-settings.example.json`](optional/repository-settings.example.json) into `.github/copilot/settings.json` | One settings file |
| **Repository-scoped profiles** | `python scripts/aeis.py init --repo /path/to/project` or copy the four profiles to `.github/agents/` | Four agent files |
| **Offline / air-gapped** | Download a release ZIP, verify `SHA256SUMS.txt`, copy the profiles to `~/.copilot/agents/` or run `python scripts/aeis.py install` | None (global) |

> [!IMPORTANT]
> Use **one AEIS source at a time**. Loose profiles in `~/.copilot/agents/` or `.github/agents/` take precedence over plugin agents with the same name. Remove or back up old prototype copies before installing.

A marketplace added **without a ref tracks `main`**, so merged changes can reach you before a tagged release. For a stable, reproducible setup, pin to a release tag; release tags are immutable. The optional installer (`scripts/aeis.py`) is offline and standard-library-only (Python 3.10+). It never downloads code or changes your settings. See the [installation guide](docs/INSTALL.md).

## 🔄 Update, roll back and uninstall

| Task | VS Code | Copilot CLI | Optional installer |
|---|---|---|---|
| Update | **Chat: Update Plugins** | `copilot plugin update aeis@camvandy-tools` | Run `update` from the newer extracted release |
| Roll back | Re-add the marketplace pinned to an older tag | Same | Run `update` from the older extracted release |
| Uninstall | Customizations → **Plugins** → aeis → **Uninstall** | `copilot plugin uninstall aeis@camvandy-tools` | `python scripts/aeis.py uninstall` (add `--repo PATH` for repo scope) |

## ⚙️ Requirements

- A GitHub Copilot plan with custom agents and agent plugins enabled. Organization or enterprise policy can disable plugins and marketplaces, restrict models, or override the default model.
- **VS Code** with agent plugin support and the Copilot harness, the **Copilot CLI**, or the **GitHub Copilot app**.
- Access to Claude Opus 5.5 is recommended. If a profile's model is unavailable, the client falls back to the session model.
- Python 3.10+ only for the optional installer and for development.

## 💳 Credit consumption

Each worker is a separate model session, so multi-agent routes cost more than a single chat. These are examples observed in one Copilot CLI environment and will vary:

| Task | Workers | AI credits (approx.) |
|---|---|---|
| Direct lookup | none | 0.2 |
| Read-only design comparison | 2 Solvers + Critic | 22 |
| Implementation with verification | Builder + Critic (Opus 5.5 parent) | 36 |

AEIS deliberately has no internal call or token ceiling, so use your client's and organization's budgets. Say "read-only" or "quick answer" when you do not need a full review. In VS Code, `chat.subagents.showCreditUsage` shows subagent usage. See [GitHub Copilot models and pricing](https://docs.github.com/en/copilot/reference/copilot-billing/models-and-pricing).

## ⚠️ Known limitations

- **Static CI is not live certification.** CI validates manifests, permissions, the installer, packaging and regression fixtures. Live agent behavior is checked separately with the [acceptance guide](docs/ACCEPTANCE.md).
- **Tool limits are enforced by the client, not by Markdown.** VS Code does not forward `strict-tools-list` or `include-custom-instructions` for plugin agents.
- **Delegation targets are guided, not enforced.** Copilot custom agents cannot restrict which agents they call. The Orchestrator is instructed to use only AEIS workers.
- **Model selection varies.** The model picker or `--model` controls the Orchestrator's model. Policy can force `auto`. Workers request their profile model, which was honored in Copilot CLI testing.
- **Concurrency is up to the client.** The client schedules workers and may run them one after another. The `github/…` tools work only where a GitHub MCP server named `github` exposes them.
- The Copilot app has no documented install deep link.

## 🤝 Contributing and releases

Contributions are welcome. Read [CONTRIBUTING.md](CONTRIBUTING.md) and run `make verify` before opening a pull request. Releases follow [Semantic Versioning](https://semver.org) and are published from annotated tags by [GitHub Actions](.github/workflows/release.yml) with SHA-256 checksums. See [RELEASING.md](docs/RELEASING.md) and the [changelog](CHANGELOG.md).

| Version | Meaning |
|---|---|
| `1.0.x` | Fixes and compatibility improvements |
| `1.x.0` | Backward-compatible capabilities |
| `2.0.0` | Breaking agent-contract or distribution changes |

## 🔒 Security and license

Report vulnerabilities privately. See [SECURITY.md](SECURITY.md). Keep company code, credentials and internal standards out of issues and pull requests. AEIS is released under the [MIT License](LICENSE).
