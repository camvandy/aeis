PYTHON ?= $(if $(wildcard .venv/bin/python),.venv/bin/python,python3)

.DEFAULT_GOAL := help
.PHONY: help venv lint test package verify clean

help: ## Show available targets
	@awk 'BEGIN {FS = ":.*## "} /^[a-z-]+:.*## / {printf "  %-9s %s\n", $$1, $$2}' $(MAKEFILE_LIST)

venv: ## Create .venv with development dependencies (uses uv when available)
	@if command -v uv >/dev/null 2>&1; then \
		uv venv .venv && uv pip install --python .venv/bin/python -r requirements-dev.txt; \
	else \
		python3 -m venv .venv && .venv/bin/python -m pip install -r requirements-dev.txt; \
	fi

lint: ## Lint Python sources with ruff
	$(PYTHON) -m ruff check .

test: ## Run the full test suite
	$(PYTHON) -m unittest discover -s tests -v

package: ## Build release ZIPs and SHA256SUMS.txt into dist/
	$(PYTHON) scripts/package.py --output dist

verify: lint test package ## Run the same checks as CI and verify checksums
	cd dist && (sha256sum -c SHA256SUMS.txt 2>/dev/null || shasum -a 256 -c SHA256SUMS.txt)

clean: ## Remove generated files
	rm -rf dist .ruff_cache
	find . -path ./.venv -prune -o -name __pycache__ -type d -exec rm -rf {} +
