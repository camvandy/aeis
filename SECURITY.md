# Security policy

## Supported versions

| Version | Supported |
|---|---|
| 1.x (latest release) | ✅ |
| Pre-1.0 prototypes | ❌ |

## Reporting a vulnerability

Please **do not open a public issue**. Report privately through GitHub's
[private vulnerability reporting](https://github.com/camvandy/aeis/security/advisories/new)
(**Security → Report a vulnerability**). Include the affected version, client and a
minimal reproduction. Do not include secrets or proprietary material.

This is a single-maintainer project; reports are acknowledged on a best-effort basis,
normally within a week. Confirmed issues are fixed in a patch release and disclosed
through a GitHub Security Advisory.

## Scope

In scope:

- Agent profiles that grant broader tools than documented or instruct unsafe actions.
- The optional installer (`scripts/aeis.py`) overwriting, deleting or escaping its
  intended target.
- Release integrity: assets that do not match `SHA256SUMS.txt` or their release
  attestation.

Out of scope: model behavior, Copilot client permission enforcement and enterprise
policy handling. Report those to [GitHub](https://github.com/security) or the client
vendor.

## Verifying a release

```sh
sha256sum -c SHA256SUMS.txt          # macOS: shasum -a 256 -c SHA256SUMS.txt
gh release verify-asset v1.0.0 AEIS-Copilot-v1.0.0.zip -R camvandy/aeis
```
