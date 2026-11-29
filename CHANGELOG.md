# Changelog

All notable changes to AEIS are documented here. Versions follow [Semantic Versioning](https://semver.org).

## 1.0.0 — initial official release (2026-11-29)

AEIS v1.0.0 is the first official release of the architecture previously developed as the **v1.2 prototype**. It keeps the four-role contract: Principal Orchestrator, Solver, Critic and Builder.

### Agents

- Imports all four profiles from the v1.2 development baseline. All four request `claude-opus-5.5` at `medium` reasoning effort.
- Compatibility hardening (Orchestrator only): the Orchestrator now explicitly never dispatches built-in, personal or other plugins' agents, and it assigns command execution to AEIS Builder. In live Copilot CLI testing, the original wording could send test reruns to unrelated agents that were installed on the machine.

### Distribution

- Native Agent Plugins 1.0 package and `camvandy-tools` marketplace. The plugin manifest declares `license` and `keywords`.
- Install instructions for VS Code (one-click link), Copilot CLI and the Copilot app, plus version pinning with `camvandy/aeis#<tag>`.
- Optional offline, standard-library installer with global and repository scopes, conflict protection, dry run, update and rollback.
- Reproducible `AEIS-Agents` and `AEIS-Copilot` ZIP assets, both including the license, with `SHA256SUMS.txt`.

### Project

- MIT License.
- Validation CI: ruff lint, plus tests and packaging on Linux, macOS and Windows with Python 3.10 and 3.15. Actions are pinned by SHA, Dependabot is configured and a single `Validate result` gate check is used.
- Release workflow: requires an annotated tag on `main` and matching versions, uses changelog-based notes, refuses to overwrite a release and verifies the checksums of the published assets.
- Security policy, issue forms, pull request template, CODEOWNERS and contributor instructions.

### Verification

- Static: 16 automated tests covering profiles, manifests, installer behavior, packaging and regression fixtures. They pass on Linux, macOS and Windows; a Windows-only test failure caused by locale-dependent file decoding was found by the new CI matrix and fixed.
- Live, with Copilot CLI 1.0.106 on macOS using disposable repositories:
  - direct lookup
  - parallel Solvers with an independent Critic
  - Builder implementation with Critic verification
  - correction with a fresh re-review
  - parallel worktree Builders with integration
- See [docs/ACCEPTANCE.md](docs/ACCEPTANCE.md). Live acceptance in VS Code and the Copilot app has not yet been recorded.
