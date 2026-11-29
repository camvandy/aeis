## Summary

<!-- What changes and why. Link the issue: Closes #123 -->

## Type of change

- [ ] Fix (patch)
- [ ] Backward-compatible capability (minor)
- [ ] Breaking agent contract or distribution change (major)
- [ ] Docs, CI or maintenance only

## Checklist

- [ ] `make verify` (or `python -m unittest discover -s tests -v` and `python scripts/package.py --output dist`) passes locally
- [ ] Profiles were edited only under `plugins/aeis/com.github.copilot/agents/`
- [ ] Release PRs: `plugin.json`, `.github/plugin/marketplace.json` and `CHANGELOG.md` versions match
- [ ] No secrets, proprietary code, internal logs or personal data
- [ ] Docs updated where behavior or installation changed

## Live client evidence (if agent behavior changed)

<!-- Client + version, prompt, observed workers/model, outcome. Static checks do not prove agent behavior. Write "not run" if none. -->
