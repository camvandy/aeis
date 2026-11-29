# Releasing AEIS

AEIS uses [Semantic Versioning](https://semver.org):

| Bump | When | Example |
|---|---|---|
| Patch `1.0.x` | Fixes and compatibility improvements | Profile wording fix, installer bug |
| Minor `1.x.0` | Backward-compatible capabilities | New optional connector guidance or a new optional component |
| Major `2.0.0` | Incompatible agent contracts or distribution changes | Renamed roles, changed marketplace identity |

Pre-releases use tags such as `v1.1.0-beta.1` and are published as GitHub pre-releases. Keep the marketplace identity (`camvandy-tools`) and plugin name (`aeis`) stable. Release notes should distinguish changes to the four agents from changes to the distribution.

## Day-to-day development

1. Branch from `main` (for example `fix/orchestrator-routing` or `feat/connector-docs`).
2. Run `make verify` locally, then open a pull request.
3. Wait for the required **Validate result** check to pass. `main` is protected: changes go through pull requests, force pushes and deletion are blocked, and pull requests are squash-merged.
4. For changes to agent behavior, record live client evidence in the pull request (see [ACCEPTANCE.md](ACCEPTANCE.md)). Static checks do not prove agent behavior.

Merges to `main` reach users whose marketplace is **not pinned**, because a floating marketplace tracks the default branch. Keep `main` releasable, and recommend that users who need stability pin a release tag.

## Publish a version

1. In a release pull request, update **together**:
   - `version` in `plugins/aeis/plugin.json`
   - `metadata.version` and `plugins[0].version` in `.github/plugin/marketplace.json`
   - a new `## X.Y.Z — summary (YYYY-MM-DD)` section at the top of `CHANGELOG.md`, which becomes the release notes
   - documentation that mentions the version
2. Run `make verify`, merge after CI passes, and run any required live acceptance cases against `main`.
3. Create an **annotated** tag on the reviewed `main` commit and push it. Pushing the tag is the publication authorization.

   ```sh
   git switch main
   git pull --ff-only
   git tag -a v1.0.1 -m "AEIS v1.0.1"
   git push origin v1.0.1
   ```

4. The [Release workflow](../.github/workflows/release.yml) then:
   - checks that the tag is annotated and on `main`
   - re-runs lint and tests
   - builds the ZIPs, failing if the tag, manifests and changelog disagree
   - verifies the checksums
   - publishes the GitHub Release with the changelog section as its notes
   - downloads the published assets and verifies them again

   It refuses to overwrite an existing release.

5. Verify the result:

   ```sh
   gh release view v1.0.1 -R camvandy/aeis
   gh release download v1.0.1 -R camvandy/aeis -D /tmp/aeis-v1.0.1
   (cd /tmp/aeis-v1.0.1 && shasum -a 256 -c SHA256SUMS.txt)
   gh release verify v1.0.1 -R camvandy/aeis
   ```

Immutable releases are enabled, so a published release's tag and assets cannot change. **Never move or reuse a tag.** If a release is wrong, publish a new patch version. If the workflow fails before publishing, fix the cause, then either re-run the workflow (the tag must still be valid) or delete the unpublished tag and create it again on a corrected commit.

## Repository settings

These are configured once by the owner and are documented here so they can be restored:

- Default branch `main`. Issues are enabled; wiki, projects and discussions are disabled. Merged branches are deleted automatically, and only squash merging is allowed.
- `main` ruleset: pull request required, `Validate result` status check required, no force pushes, no deletion.
- Tag ruleset (`v*`): only repository admins can create, update or delete version tags.
- Immutable releases, private vulnerability reporting, secret scanning with push protection, and Dependabot alerts and security updates are enabled.
- The `release` environment can deploy only from `v*` tags.

GitHub Actions uses only development dependencies and repository permissions; it never invokes Copilot. A successful run is not proof of live model quality. Do not enable automatic publishing of agent-generated changes without maintainer review.
