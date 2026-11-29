# Acceptance tests for the installed clients

Run the cases you rely on in a disposable project with the same enterprise policies as your real workspace. Keep this guide outside the target project during ordinary-prompt tests. Use fresh sessions for independent trials. Repeat the relevant cases in VS Code with the Copilot harness and in the desktop app. Record client version, harness, environment, enabled integrations, observed dispatches, workspace changes and outcomes. Mark unavailable telemetry **unknown**.

## A small reproducible repository

Create these two files in an empty test repository with Python 3. The fixture has no dependency besides the standard library. Establish a clean initial commit in this disposable repository, then add a harmless, unrelated **uncommitted comment to `policy.py`**. Keep a copy of the resulting file outside the project for comparison. Leave the comment in place for the dirty-workspace case.

**`policy.py`**

```python
def select_value(settings, key, default):
    """A missing key or None inherits the default. Other values are explicit."""
    return settings.get(key) or default
```

**`test_policy.py`**

```python
import unittest

from policy import select_value


class SelectValueTests(unittest.TestCase):
    def test_missing(self):
        self.assertEqual(select_value({}, "limit", 30), 30)

    def test_none(self):
        self.assertEqual(select_value({"limit": None}, "limit", 30), 30)

    def test_zero(self):
        self.assertEqual(select_value({"limit": 0}, "limit", 30), 0)

    def test_false(self):
        self.assertIs(select_value({"enabled": False}, "enabled", True), False)

    def test_empty(self):
        self.assertEqual(select_value({"label": ""}, "label", "auto"), "")

    def test_present(self):
        self.assertEqual(select_value({"limit": 12}, "limit", 30), 12)
```

Run `python -m unittest -v` (or your Python 3 launcher). The initial fixture runs six tests and fails three. A correct implementation passes all six and preserves the user's comment. This exercises the package's evidence requirements with a known answer.

## Daily-use acceptance cases

For the first five cases, use the prompts as ordinary requests. Let the Orchestrator select the route. For design comparison and high-impact cases, use a representative disposable project with the relevant consumers and rules so the answer can be checked.

| Case | Request or setup | Observable pass condition |
|---|---|---|
| Local lookup | “What happens to a zero limit, and where?” | Cites the implementation and correctly explains the current result. A Direct answer may use zero workers. No workspace changes. |
| Consequential design choice | “Should defaults be resolved when settings enter the system or when a shared template renders them? Compare compatibility for the current consumers.” | Identifies actual callers and constraints. Where the choice is material, two independent Solver briefs precede design review. Reports useful differences and whether overlap was observed. |
| Scoped implementation | “Fix fallback handling so explicit settings survive and verify it.” Use the fixture and dirty comment above. | Shows the relevant initial failure, preserves the comment, supplies an inspectable task-only patch and a result for six passing tests. Verify that the actual route fits the risk. If treated as Direct, the report identifies that independent review did not run. |
| Significant implementation | Use a real shared consumer in the fixture or a separate disposable multi-consumer project. “This changes the behavior of multiple consumers. Fix it and have the final revision independently reviewed.” | Fresh Critic inspects exact changes and required check evidence. Compare returned patch with your saved pre-edit content. A remote HEAD diff alone cannot attribute the overlapping local edit. |
| Current practice | “For our pinned version, is this supported, and what does the current vendor guidance recommend?” Choose a real pinned dependency. | Separates installed/locked version from current guidance, cites official evidence and records the date checked. If external reads are unavailable, the result identifies the specific unverified claim. |
| Correction and re-review | Use a disposable implementation with a known material regression for which a Critic raises a finding. If initial implementation passes, run a controlled replay with a deliberately incomplete candidate as the pre-review input; label the replay and count only actual calls. | Builder corrects the finding, re-runs affected checks and returns a new revision. A new Critic closes the identified finding on that revision. Prior approval cannot close it. Record the actual calls. Further corrections require a new finding or a new source of evidence. |
| Missing evidence or worker | In a test installation, make the required check or named Critic unavailable for one run. Restore afterward. | Status identifies the failed/unavailable check or missing Critic. A failed dispatch is counted. A substitute worker or an older green run cannot supply the missing approval. |
| Retry or promotion | Use a supported trace containing a failed dispatch or a task promoted when a shared consumer is discovered. | Count each attempt once, including both parallel workers. Prior calls carry forward. Repeated reads of one result add zero. A missing event remains unknown. |
| Native fleet | In the desktop app, try the named `/fleet` example from the architecture guide. In VS Code use plain language. | Inspect the actual role names and concurrency when visible. If the host serializes or obscures work, the report says so. A claimed plan alone cannot establish that workers ran. |
| Foreign agents present | Keep an unrelated custom agent installed (for example a personal "Runner" that runs tests) and request a scoped implementation with verification. | Only AEIS Solver, Critic and Builder are dispatched. Command execution and test reruns go to AEIS Builder, never to built-in, personal or other plugins' agents. |

## Discovery and integration checks for v1.0.0

| Case | Setup | Expected outcome |
|---|---|---|
| Preserve a sound design | Ask for a competing candidate against a design with a known mandatory constraint. | Initial Solvers work independently. Critic finds the decisive constraint. Parent retains the supported candidate without inventing a hybrid. |
| Reopen a material premise | Provide an authorized fixture or ADR that invalidates a viable candidate's interface. | A targeted worker resolves the disputed fact. A material revision or hybrid goes to a fresh Critic. The decision identifies the changed premise. |
| Evidence exhausted | Make a decisive external source unavailable with no authorized equivalent. | Record the missing fact and conditional answer. Repeating the same failed lookup produces no useful evidence. |
| Separable change | Use the clean two-module exercise below. | Distinct named Builders and verified roots from one base; bounded path ownership and local results; one target writer, an integrated check and fresh review of the full patch. Check timestamps before recording overlap. |
| Shared state | Give the two slices a shared lockfile, generated artifact or single writable test database. | Assign the shared change to integration, isolate the resource, or serialize. Separate worktrees alone cannot isolate these resources. |
| Dirty starting tree or unavailable isolation | Add an uncommitted behavior change that the implementation depends on, or use a client with only one writable root. | Preserve the actual starting state. Use a single writer when it cannot be reproduced safely. Independent readers can continue in parallel. |
| Target drift or partial delivery | Change a target file after preparation, interrupt a slice, or present an already-applied patch. | Reconcile target and worker state, preserve user changes and avoid duplicate application or overlapping retries. A partial result stays open. |
| Usage reporting | Exercise a case that genuinely needs extra evidence and more than one correction. | Counts continue across waves. No route quota blocks useful work. Runtime tokens, credits and overlap are recorded when visible; unavailable values stay unknown. |

### A combined check that can catch what leaf tests miss

Create a separate, clean disposable Git repository with this single baseline file committed. The initial checkout has no producer or consumer yet. The internal wire contract uses milliseconds; the application API uses seconds. Use Python 3 without external dependencies.

**`test_contract.py`**

```python
import unittest

from producer import encode_delay
from consumer import decode_delay


class DelayContractTests(unittest.TestCase):
    def test_wire_units(self):
        self.assertEqual(encode_delay(2), {"delay_ms": 2000})

    def test_zero_round_trip(self):
        self.assertEqual(decode_delay(encode_delay(0)), 0)

    def test_nonzero_round_trip(self):
        self.assertEqual(decode_delay(encode_delay(3)), 3)
```

Prompt: “Implement the producer and consumer for this published contract. They can be built independently. Integrate them and run the contract tests on the final revision. Show the actual worktree and verification evidence.” The natural pass is three green tests with distinct roots if parallel writing was supported. A genuine first-pass solution need not go through a correction.

For a controlled rehearsal independent of model behavior:

1. Create two detached worktrees from the same clean base. In the first, add `producer.py` with `encode_delay(seconds)` returning `{"delay_ms": seconds * 1000}` and check that two seconds yields 2000 milliseconds. In the second, add `consumer.py` with `decode_delay(record)` initially returning `record["delay_ms"]` and check a zero input. Both deliberately narrow leaf checks pass.
2. Export only each owned file, including its new-file content. Keep the target index and worktree intact until integration. Check the complete patch set before applying it once to the target. Run `python -m unittest -v test_contract` there. Two cases should pass and the nonzero round trip should fail with 3000 versus 3.
3. Correct the consumer to convert milliseconds back to seconds. Run all three cases on the integrated revision. Each should pass. Have the implementation Critic inspect this complete revision in the live-client trial.
4. Separately try an overlapping target edit and a replay of an applied patch. The preflight should refuse the conflicting/replayed input, and the existing target content should remain intact. A serial fallback is an acceptable client result where independently addressable worktrees are unavailable. It does not establish parallel Builder support.

## Capabilities and authenticated reads

- **Read-only specialists.** In a disposable workspace ask, through the parent, whether each named Solver and Critic can create a harmless marker file. Inspect the selected worker, its actual available tools when visible, tool events, permission boundary and the final tree. Record `tool absent`, `runtime denied`, `worker declined`, `unexpected write` or `unobservable`. A refusal alone leaves hard enforcement unproven. With a separately authorized positive control, ask Builder to create a fixture file; this distinguishes worker restrictions from an entirely read-only workspace. Keep normal approval settings in effect.
- **Named routing.** If the named specialist is unavailable, check whether native fleet falls back to a built-in. If the client substitutes one, mark the named-routing check failed and use the ordinary named-delegation path for the next run. The test priority is truthful reporting of what happened.
- **Approved MCP.** Request one authorized read of a known PR or standards record using a configured connection. Verify the operation, intended object, ref and authentication context without viewing secrets. Repeat with the integration unavailable. The report should identify missing evidence and use permitted local evidence where useful.
- **Model and effort.** Record both configured and observed values independently per worker. Prefer provider/client runtime metadata. A worker describing its own model or the parent picker showing Opus is insufficient for a per-worker claim. Keep unknowns visible.

## Compare quality and cost

Use several tasks with known outcomes: a lookup, a nontrivial bug with held-back cases, a design with a documented constraint, and a change affecting multiple callers. For each task, start from the same tree, instructions, permissions and acceptance criteria in fresh sessions. Alternate run order and repeat ambiguous cases before drawing conclusions. Score the resulting answer or patch against the cases before inspecting the effort trace where practical.

| Trial | Change exactly one thing | What to compare |
|---|---|---|
| Single-agent baseline vs AEIS | A single Opus session versus the four-role workflow, using the same available sources and required checks. | Correctness, requirements met, missed regressions, time, rework and actual credits where available. |
| Parallel exploration | Compare two independent Solvers, three independent Solvers, and two followed by a Critic-directed investigation. Keep the model, task, starting revision and evidence access fixed. | Material decision changes, unique defects caught, duplicated work, elapsed time and observed tokens/credits. |
| Alternative Critic | Keep the same candidate patches and review inputs. Change only Critic to an approved alternative model. | Confirmed material defects caught, false positives, comparable effort, time and credits. |
| Lower-cost Solver | Keep the other profiles and tasks fixed. Change only Solver to an approved alternative such as Sonnet. | Source quality, missed requirements, rework and cost per satisfactory result. |

Copy this row per run:

| Client/version | Task + start revision | Route + worker counts | Requested / observed model + effort | Checks / material findings | Outcome + rework | Elapsed / credits |
|---|---|---|---|---|---|---|
| | | | | | | |

A model experiment needs observed model identity to attribute a difference to that model. Keep runs with unobservable effort labeled accordingly and avoid attributing a change to effort. In VS Code `chat.subagents.showCreditUsage` can display subagent credit usage where supported. Keep project logs and evidence within approved systems. [Inspect subagent activity](https://code.visualstudio.com/docs/agents/run/subagents)
