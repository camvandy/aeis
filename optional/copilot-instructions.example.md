# Optional project context for AEIS

Merge relevant details into existing repository instructions after review. Replace or remove every bracketed entry. This file is a project aid; it does not need to be installed with the agents.

## Project and decisions

- Purpose, supported consumers and normal entry points: [paths and symbols]
- Cross-component contracts, compatibility commitments and highest-impact paths: [paths and constraints]
- Mandatory standards, scoped instructions, approved architecture decisions: [paths or approved record IDs with status]
- Source of truth for supported versions: [manifest or lockfile]

## Verification

- Local setup and runtime: [existing setup command and supported version]
- Focused test and full suite: [commands]
- Build, lint and type checks required for this change type: [commands and working directory]
- Existing CI check and where to find its revision and output: [run source and check name]
- Known baseline limitations or required fixtures: [brief facts]

## Parallel work and integration

- Stable boundaries and separately owned paths: [components, schemas or shared generators]
- Test isolation: [separate disposable databases, ports, cache directories or required serialization]
- Combined acceptance checks and useful held-back cases: [commands/fixtures and expected outcomes]
- Local worktree support: [approved workspace locations or development environment constraints]

## Approved connected evidence

| Question | Approved source / exact read tool from client | Allowed organization, project, ref or environment |
|---|---|---|
| [architecture or standards] | [internal record system or repository path] | [scope] |
| [CI outcome or historical decision] | [CI or PR read tool] | [scope] |
| [current vendor guidance] | [approved official documentation source] | [public product/version only] |

Use the normal authenticated client connection for approved reads. Store only nonsecret service identifiers and reference paths here. Document any restricted data, production boundaries and operations that need separate authority in the project's existing rules. Include only discovery and verification steps that apply to this repository.
