# Contributing to AEIS

Thanks for helping improve AEIS! Contributions that make the four agents more reliable, cheaper or easier to install are especially welcome.

## Before you start

1. Open an [issue](https://github.com/camvandy/aeis/issues/new/choose) that describes the observed weakness, a representative task and the expected outcome.
2. Keep examples generic. Never add corporate code, credentials, logs, internal standards or personal data.
3. Do not add hooks, MCP servers, runtime dependencies or broad tool permissions without an explicit design discussion.

## Development setup

```sh
make venv      # creates .venv (uses uv when available) with requirements-dev.txt
make verify    # ruff lint, unit tests, packaging and checksum verification
```

If you don't use `make`, run the steps directly:

```sh
python3 -m venv .venv && . .venv/bin/activate
python -m pip install -r requirements-dev.txt
ruff check .
python -m unittest discover -s tests -v
python scripts/package.py --output dist
```

`scripts/aeis.py` and `scripts/package.py` must remain standard-library-only and support Python 3.10+. Development tools go in `requirements-dev.txt` with exact pins.

## Making changes

- Edit the canonical profiles only in `plugins/aeis/com.github.copilot/agents/`. Never edit generated ZIPs.
- Preserve the four roles, independent first-wave reasoning, evidence-driven termination and final-revision verification, unless the change is an explicit contract change.
- `tests/fixtures/` contains intentionally failing acceptance fixtures; leave them broken.
- Use [Conventional Commits](https://www.conventionalcommits.org) (`feat:`, `fix:`, `docs:`, `ci:`, `build:`, `chore:`).

## Pull requests

1. Branch from `main`, push and open a pull request using the template.
2. The **Validate result** check must pass.
3. If you changed agent behavior, run the relevant [live acceptance cases](docs/ACCEPTANCE.md) in VS Code, the Copilot CLI or the Copilot app. Record the client version, observed workers, model and credit use, missing evidence and blockers. Static checks do not prove agent behavior.
4. Pull requests are squash-merged.

Version bumps and tagging are done by the maintainer. See [docs/RELEASING.md](docs/RELEASING.md).
