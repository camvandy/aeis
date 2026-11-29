# Copilot instructions for the AEIS repository

This repository distributes AEIS, a four-agent GitHub Copilot plugin. These
instructions apply to work **on this repository**; they are not shipped to users.

## Layout

- Canonical agent profiles: `plugins/aeis/com.github.copilot/agents/*.agent.md`
  (Agent Plugins 1.0 layout). Never duplicate them elsewhere in the repo.
- Plugin manifest: `plugins/aeis/plugin.json`. Marketplace catalog:
  `.github/plugin/marketplace.json`.
- `scripts/aeis.py` (optional offline installer) and `scripts/package.py` (release
  packager) must stay Python 3.10+ standard library only.
- `tests/` uses `unittest`. `tests/fixtures/` holds intentionally failing acceptance
  fixtures; do not "fix" them.

## Rules

- Do not change agent reasoning text, roles, tools or model settings unless the task
  explicitly asks for it. Preserve the four-role contract.
- Never add runtime dependencies, hooks, MCP servers or background services.
  Development-only tools go in `requirements-dev.txt` with exact pins.
- A version bump updates `plugin.json`, both versions in `marketplace.json` and a
  `## X.Y.Z` heading in `CHANGELOG.md` together.
- Never commit `dist/`, secrets, proprietary code or personal data.
- Validate with `make verify` (ruff, unittest, packaging and checksums).
- Use Conventional Commit messages (`feat:`, `fix:`, `docs:`, `ci:`, `build:`).
- Keep `README.md` and `docs/` in sync with behavior and installation changes.
