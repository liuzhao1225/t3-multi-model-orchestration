# Multi-Model Role Brief Templates

Use these templates when delegating via `delegate_task`. Pass a clear `title` reflecting the slice and lens (for example `Backend [GPT]: Session Store`, `UI [Claude]: Analytics View`, `Review [Neon]: Holistic & Simplicity`, or `Review [GPT]: Concurrency & Leakage`). Resolve `providerInstanceId`, live model IDs, and options from `orchestrator_capabilities` (reusing `inheritedProviderInstanceId` when targeting the main thread's `driverKind`).

## Contract-Level Briefing Standard

- **Direct-edit threshold**: When root-cause investigation already pinpoints the exact lines, expressions, or localized review fixes required, apply them directly on the main thread. Reserve delegation for genuinely open module engineering, parallel shards, or a single-pass independent review.
- **Freeze boundaries, zero inline pseudocode**: Specify owned paths, the core problem, verified runtime/external facts, cross-boundary contracts (public APIs, shared wire/storage schemas, mathematical/domain invariants), and verification commands (typically 1,500–3,500 chars). Never disguise line-by-line code as inline backticks—omit layer constructor chains, private helper/field names, tensor reshape choreography, and scratchpad derivations from prompts.
- **Zero magic numbers & zero pseudo-gates**: Require continuous observables, scale-invariant formulations, or leak-free prefix calibration instead of arbitrary hardcoded cutoffs or manual buckets; preserve real guardrails (causality, memory bounds, contract parity) and forbid brittle heuristic fallback branches or bureaucratic sub-tier splits.
- **Single-pass unanchored reviews & zero CYA prose**: State only the user problem, scope boundary, and verified runtime facts in review briefs (omitting main-thread changelogs and design justifications). Cap adversarial reviews to a single pass (hard max two after major structural changes—never iterative `SIGN-OFF` loops). Authorize fast in-memory or `/tmp` probes (cleaned up before exit) so cheap checks run all the way to concrete numbers or counterexamples, and require direct declarative conclusions without compliance affidavits or repetitive hedging tails.

## Common Scope Header (Write & Shard Tasks)

```text
Scope and working principles:
- Owned paths (modify only these): <exact paths>
- Stay inside this repository: keep surrounding files, docs, sibling repos, git commits, remote pushes/PRs, deployments, and existing tests outside your owned paths untouched (note any outdated legacy test expectations with `file:line`).
- Keep `.env*`, credentials, and secrets untouched. Respect host memory limits and terminate all temporary servers, child worker pools, and `multiprocessing.spawn` processes you start before returning.
- Work directly as a leaf agent and return a direct, high-signal summary of changes, verification results, and cross-boundary observations without compliance boilerplate.
- Ground your work in the live codebase and verified facts: favor a single source of truth, explicit invariants, honest fail-fast error semantics, and minimal total concepts and branches. Avoid hardcoded magic numbers, arbitrary manual buckets, and speculative defensive branches.
- Run checks scoped to your owned files and tests: `<scoped check command>`. Report live end-to-end checks separately from mocked or isolated checks—never present an intercepted or mocked check as live proof.
```

## 1. GPT-6.3-Astra — Bounded Complex Backend / Systems / Algorithm Module

- When to use: substantial, stateful, or algorithmically intricate backend/CLI/pipeline/model work inside a settled single-repo boundary where delegating a cohesive module brings clear leverage.
- Target: `driverKind: "codex"` (`providerInstanceId` from `orchestrator_capabilities`), `model: "gpt-6.3-astra"` (or `"gpt-6.2-sol"` for lighter well-scoped modules), `options: { reasoningEffort: "high", serviceTier: "default" }` (use `"medium"` for straightforward modules, `"xhigh"` only for unusually deep algorithmic/concurrency modules)
- Role: `"implementation"` or `"test"`

```text
Implement `<module / capability / root-cause fix>` in `<repo_root>`.

<Common Scope Header>

Context, verified reality, and contracts:
- Core problem & owning boundary: <what needs solving at the root and why this boundary owns it>
- Verified runtime & external facts: <confirmed behavior of callers, data distributions, hardware budgets, or protocols>
- External contracts & invariants: <public interfaces, shared wire/storage schemas, lifecycle/causality invariants — freeze cross-boundary contracts only; leave internal helpers, private structures, and control flow to the worker>
- Error semantics: <which external faults require explicit recovery vs. internal invariant violations that fail fast>
- Adjacent boundaries out of scope: <neighboring areas to leave as-is and note separately if relevant>

Engineering standard:
- Own internal data structures, state lifecycles, and control flow inside your owned paths. Unify split state so invariants hold by construction and total concepts and branches stay minimal.
- Avoid hardcoded magic thresholds and manual buckets (expose genuine hyperparameters cleanly in config or derive from leak-free calibration). Guard carefully against padding/sentinel ID collisions (e.g., `0` vs `-1`), framework allocator cache vs. physical free-memory mismatches, and save/resume key drift (share one key constant).
- Write focused behavioral contract tests through real logic without locking private attributes, import order, or arbitrary buffer sizes. If any stated premise creates unnatural complexity once you inspect the live code, report that structural friction clearly.

Verification:
- Run `<scoped test/typecheck command>` and report exact results, changed files, and any deeper observations.
```

## 2. Gemini 4 Neon — Cold Holistic, Simplicity & Pseudo-Gate Audit (Read-Only)

- When to use: independent architectural, cross-module, or pre-ship review evaluating root-cause depth, Occam's-razor simplicity, pseudo-gate removal, and end-to-end correctness from an outside perspective.
- Target: `driverKind: "antigravity"` (reuse `inheritedProviderInstanceId` when matching), `model: "gemini-4-neon"`, `options: { thought_level: "high" }` (or `"xhigh"` for complex architecture/concurrency)
- Role: `"review"`

```text
Review `<repo_root>` (`git diff` against `<base_ref>`) from first principles as an independent read-only maintainer.

Problem and verified context:
- Goal & primary battlefield: <concise neutral statement of the core business/engineering goal and scope boundary; omit changelogs and design rationales so the chosen design is evaluated independently>
- Verified runtime / external facts: <confirmed runtime, hardware, or data facts, if applicable>

Working rules:
- Read-only across source, tests, build configs, and git history; leave the worktree clean, `.env*`/secrets untouched, host RSS bounded, and zero background processes running. Work directly as a leaf reviewer.

Evaluate in order of importance:
1. **Root-cause clarity, Occam's razor & pseudo-gate pruning**:
   - Does this change solve the general problem at its true root boundary (or expose an architectural ceiling being papered over by local patches), unify state ownership cleanly, and reduce overall system complexity?
   - Separate real guardrails (causality/leakage prevention, physical memory safety, numerical/contract parity) from pseudo-gates and bloat: flag any hardcoded magic thresholds, manual buckets, zero-standard-error hard fallback branches, bureaucratic multi-tier splits, defensive filesystem gymnastics, or implementation-locked tests (`file:line`) that should be simplified or deleted.
2. **End-to-end correctness & invariants**:
   - Are state transitions, concurrency/cancellation lifecycles, sentinel/mask boundaries, memory/cache eviction paths, error propagation, and doc/report metric definitions consistent under real runtime conditions?

Output:
- Verdict (`APPROVE` or `HOLD` — reserve `HOLD` strictly for genuine in-scope root-cause, correctness, or severe bloat issues grounded in real runtime behavior).
- **1. Architecture, simplicity & pseudo-gate findings** (`file:line`, concrete impact, and minimal deletion/unification direction).
- **2. In-scope correctness & regression findings** (`file:line`, real runtime trigger, and impact).
- **3. Separate follow-ups** (unrelated pre-existing observations, non-blocking).
```

## 3. GPT-6.3-Astra — Single-Pass Deep Bug, Concurrency & Leakage Review (Read-Only)

- When to use: single-pass deep check of stateful logic, concurrency/cancellation ordering, numerical/statistical rigor, or temporal data leakage where minimal isolated reproductions add sharp signal for main-thread decisions. Do not chain into multi-round `SIGN-OFF` loops.
- Target: `driverKind: "codex"` (`providerInstanceId` from `orchestrator_capabilities`), `model: "gpt-6.3-astra"` (or `"gpt-6.2-sol"`), `options: { reasoningEffort: "medium", serviceTier: "default" }` (raise to `"high"` for complex concurrency, protocol, or causal-pipeline diffs)
- Role: `"review"`

```text
Perform a single-pass independent read-only bug, invariant, and leakage review of `<repo_root>` (`git diff` against `<base_ref>`).

Problem and verified context:
- Goal & scope: <concise neutral statement of the user problem and scope boundary; omit changelogs and design rationales so the chosen design is evaluated independently>
- Verified runtime / external facts: <confirmed runtime, hardware, or protocol facts, if applicable>

Working rules:
- Keep the repository worktree clean and `.env*`/secrets untouched. Fast in-memory or `/tmp` probes and temporary builds are explicitly permitted (respect host RAM limits and clean up all `/tmp` artifacts and child processes before returning): whenever a slice metric, synthetic counterexample, or minimal reproduction can be computed in seconds, run it all the way to the concrete result.
- Work directly as a leaf reviewer and write direct declarative conclusions: omit compliance affidavits ("I modified no files / ran no training / touched no vault") and repetitive hedging tails ("this count alone does not establish..."); where a metric remains genuinely confounded, state the exact confounder and smallest falsification check once.

Evaluate from first principles:
1. **Reproducible correctness, causality & boundary invariants**:
   - Trace state lifecycles, temporal causality / train-serve parity, ordering/cancellation paths, sentinel/padding values (`0` vs `-1`), allocator/cache eviction paths, save/resume key parity, and whether tests exercise live behavior rather than mocked payloads.
   - Back each concrete defect with a minimal isolated reproduction script or exact execution trace whenever feasible.
2. **Unified root-cause fix (no defensive bloat)**:
   - For every real defect you uncover, identify *why* the state or ownership model permits it and point to a single cleaner invariant that eliminates the flaw at its source. Do NOT propose zero-confidence-interval heuristic veto/fallback branches, arbitrary magic cutoffs, or bureaucratic sub-tier splits.

Output:
- Verdict (`APPROVE` or `HOLD` — reserve `HOLD` strictly for reproducible `P0`/`P1` in-scope defects: temporal leakage, data loss, crashes, silent cache/resume corruption, or broken core contracts; never block on theoretical `P2` edge cases or stylistic nitpicks).
- **1. Blocking defects & broken invariants (`P0`/`P1`)** (`file:line`, minimal reproduction or concrete failure trace, and unified root-cause fix direction).
- **2. Structural simplifications & non-blocking edge cases (`P2`)** (`file:line` where unifying state or tightening invariants removes fragility).
- **3. Separate follow-ups** (unrelated pre-existing issues, non-blocking).
```

## 4. Claude Sonnet 5.5 / Opus 5.5 — Product UI and UX

- Target: `driverKind: "antigravity"` (reuse `inheritedProviderInstanceId` when matching), `model: "claude-sonnet-5-5"` (or `"claude-opus-5-5"` for complex flagship UI), `options: { thought_level: "high" }`
- Role: `"implementation"`

```text
Design and build/refine the UI in `<frontend_root>` atop the agreed data/API contract.

<Common Scope Header>

Product context & user flows:
- Audience & domain: <concise context, target viewport/environment, and mandatory domain/brand tokens>
- Core journeys & states: <user goals and required interactive states (loading, empty, error, responsive) — state user outcomes and domain constraints while leaving layout proportions, pixel sizing, and CSS structure to the worker>
- User feedback (when polishing, verbatim): "<exact words>"

Data & API contract (backend stays read-only):
- <Endpoints, types, sample payloads, or contract path; note any contract gap in your final reply>

Craftsmanship:
- Own visual hierarchy, typography, palette, spacing, information density, and interaction feel—reusing solid project primitives where natural so the interface feels cohesive, clear, and genuinely crafted.

Verification:
- Run `<frontend typecheck / build command>` and report exact results, modified files, and any contract notes.
```

## 5. Gemini 4 Hydrogen — Parallel Shard Processing

- Target: `driverKind: "antigravity"` (reuse `inheritedProviderInstanceId` when matching), `model: "gemini-4-hydrogen"`, `options: { thought_level: "medium" }` (or `"high"` for nuanced semantic judgment)
- Role: `"implementation"` (shard output) or `"review"` (read-only check)

```text
Process shard `<shard_id>` in `<work_dir>` and write output to `<exact_output_file>`.

<Common Scope Header>

Shard contract:
- Input (`read-only`): `<exact_input_path>`
- Output & schema: `<exact_output_file>` matching `<exact schema>`
- Rubric: <clear decision criteria>

Validation:
- Run `<validator command>` on `<exact_output_file>` and report exact counts, validation status, and any genuinely ambiguous items requiring human or coordinator review.
```
