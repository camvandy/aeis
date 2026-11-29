# AEIS v1.0.0 architecture and daily use

Imported from the v1.2 development baseline.

## First session

> Compare two ways of improving a real component in this project. Use two AEIS Solvers to investigate independently and AEIS Critic to challenge the options. Cite the actual callers and tests. Keep the workspace read-only.

Inspect the native delegated activity for two Solver instances and a Critic. Look for overlapping Solver activity if timestamps are exposed. Confirm that no files were edited. Then ask an ordinary question **without naming any roles**. A good first test is “Where does this field get its default, and which callers depend on that?” The system should route by the work it discovers.

For a deeper task:

> A default in our shared rendering template may be applied twice. Trace where it enters the system and who consumes it. Check our recorded design decision and the official documentation for the version we use. Compare fixing it at ingestion versus rendering. Recommend a design and give me a verification plan. Read-only.

When implementation is desired, ask for it explicitly, e.g. “Implement the selected design and verify the final patch against the acceptance criteria.” Give acceptance criteria when you have them. The parent can infer straightforward ones and calls out material assumptions.

## How work moves through AEIS

| Profile | Responsibility |
|---|---|
| Orchestrator | Define success, read project rules, dispatch ready work, retain or reopen a candidate and reconcile the final result. |
| Solver | Develop an independent solution or collect a specific piece of evidence using the repository, official docs and approved MCP reads. |
| Critic | Challenge designs, check materially revised candidates, and independently review the integrated implementation. |
| Builder | Run an authorized experiment, own a single implementation, prepare worktrees, deliver one isolated slice, or integrate and test the combined revision. Each invocation has one assignment. |

```mermaid
flowchart TD
    T["Frame the question and constraints"] --> W["Dispatch independent work together"]
    W --> A["Solver A: existing behavior"]
    W --> B["Solver B: competing design"]
    W -.-> C["Additional Solver: distinct uncertainty"]
    A --> R["Critic examines candidates"]
    B --> R
    C --> R
    R -->|"Unresolved premise"| E["Targeted evidence or experiment"]
    E -->|"Material change: fresh Critic"| R
    R -->|"Decision supported"| D{"Implementation requested?"}
    D -->|"No"| Q["Deliver recommendation"]
    D -->|"Yes"| I{"Independent slices and verified roots?"}
    I -->|"Yes"| BA["Builder A: worktree A"]
    I -->|"Yes"| BB["Builder B: worktree B"]
    I -->|"No"| S["One Builder"]
    BA --> J["Integrate and test exact result"]
    BB --> J
    S --> J
    J --> F["Fresh implementation Critic"]
    F -->|"Local defect"| X["Correct affected scope"]
    X --> J
    F -->|"Design contradicted"| E
    F -->|"Verified"| Z["Deliver patch and evidence"]
```

**Direct** handles lookups and low-impact mechanical edits. **Investigate** handles a focused uncertainty. **Competitive** launches two Solvers together for consequential decisions with credible alternatives. **Deep** adds a third or additional investigators when their independent findings could change the decision. For example, one Solver can trace configuration override precedence, another can propose a compatible input contract, and a third can search approved fixtures for historical behavior that would rule one out.

There are **no fixed AEIS limits on calls, correction rounds or tokens**. Each new dispatch should settle a named question or close a material finding. After a wave, record actual worker attempts, evidence gained and observed usage. Stop when the requirements are met, available evidence cannot distinguish the options any further, or progress depends on unavailable access or a user decision. Enterprise limits, session permissions and user-specified budgets still apply.

### Parallel implementation

Ask for the desired result, e.g. “Implement the agreed contract and add compatibility fixtures. Parallelize independent work, run the combined checks and have the final patch reviewed.” The parent confirms stable interfaces, separate path ownership and independent test resources. It arranges one verified worktree per Builder at a common recorded base. Slice workers run concurrently where the host permits. A single integration Builder preflights the complete patch set, applies it once, and runs cross-slice and repository checks on the result. Coupled changes and workspaces with relevant uncommitted state normally use one writer. A workspace without usable isolation can still use parallel read-only Solvers.

### Copilot client behavior

In the **desktop app**, the native `/fleet` command can request parallel scheduling. For example: `/fleet Compare approaches to the rendering contract. Dispatch independent AEIS Solvers together, then use AEIS Critic. Keep this read-only.` In **VS Code**, select the Copilot harness and ask in plain language. AEIS uses named delegation and reports overlap as observed, sequential or unknown. The scheduler controls concurrency. A worker can use only the tools actually available in its host.

Separate chats can share a checkout. Where available, use native isolated worktrees; the preparation Builder can also set up local Git worktrees within existing permissions. Parallel writing needs verifiable, independently addressable roots. If these are unavailable, continue with one writer. [GitHub fleet scheduling](https://docs.github.com/en/copilot/concepts/agent-capabilities/choosing-and-delegating-agent-work/delegating-and-parallelizing-work-with-agents) · [VS Code worktree isolation](https://code.visualstudio.com/docs/agents/run/worktrees) · [Git worktree](https://git-scm.com/docs/git-worktree)

### What “verified” means

For a significant implementation the required checks passed on the exact final revision, a fresh Critic inspected that revision, and all material findings are closed. A later material edit reopens the affected checks and review. A Direct edit reports its checks and whether independent review ran. A failed check, missing patch or unavailable specialist appears in the result. Inspection of a third-party CI run only covers the revision that run tested.

All four profiles **request** Opus 5.5 at medium effort. Model access, overrides, supported effort and telemetry vary by host. The profiles allow fallback. Record observed values or mark them unknown. When comparing models, use an explicit parent selection and confirm each worker's actual model and effort where exposed. The acceptance guide includes comparisons with single-agent Opus, an alternative Critic and a lower-cost Solver. Use measured time, quality and credits to choose. [VS Code model and tool fields](https://code.visualstudio.com/docs/agents/reference/custom-agent-file-reference) · [Copilot runtime agent reference](https://docs.github.com/en/copilot/reference/copilot-cli-reference/cli-command-reference) · [GitHub pricing](https://docs.github.com/en/copilot/reference/copilot-billing/models-and-pricing)

## Research behind the design

Anthropic's engineering experience motivated short assignment briefs with an explicit objective, source scope and return format. Its evaluator–optimizer pattern fits decisions with concrete criteria and feedback that can change the next attempt. Google Research's scaling experiments support adapting parallelism to task structure. DeepMind's AlphaEvolve illustrates why an executable evaluator can distinguish competing candidates. AEIS applies those ideas through held-back fixtures, counterexamples and integrated checks; the cited studies do not benchmark this package. [Anthropic multi-agent research system](https://www.anthropic.com/research/multi-agent-research-system) · [Building effective agents](https://www.anthropic.com/research/building-effective-agents) · [Google Research on agent scaling](https://research.google/blog/towards-a-science-of-scaling-agent-systems-when-and-why-agent-systems-work/) · [DeepMind AlphaEvolve](https://deepmind.google/blog/alphaevolve-a-gemini-powered-coding-agent-for-designing-advanced-algorithms/)

The fixture checks are exercised offline; live clients must be tested separately. Live dispatch, role permissions, model selection, usage telemetry and genuine overlap must be checked in the enterprise client that will run the agents.
