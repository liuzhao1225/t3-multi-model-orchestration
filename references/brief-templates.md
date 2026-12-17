# Multi-Model Role Brief Templates

Use these templates when delegating via `delegate_task`. Load `orchestrator_capabilities` and `delegate_task` via `tool_search` first and dispatch via `tool_call({ name: "delegate_task", arguments: { title, role, target, task, ... } })` (or `acp-mcp-call delegate_task`) so nested `target` objects never collapse to `null`:

- Always pass an explicit `title` reflecting the slice and lens (e.g., `Backend [GPT]: Session Store`, `Design [GPT]: Bottleneck Forensics`, `UI [Claude]: Analytics View`, `Review [Neon]: Holistic & Simplicity`, `Review [GPT]: Concurrency & Invariants`).
- Resolve `providerInstanceId`, `model`, and provider-specific `options` keys from `orchestrator_capabilities`: use `options: { thought_level: "high" | "xhigh" | "medium" }` on `antigravity` (reusing `inheritedProviderInstanceId` when matching the main thread's `driverKind`), and `options: { reasoningEffort: "medium" | "high" | "xhigh", serviceTier: "default" }` on `codex`. Verify `target` is non-null on dispatch (`task_cancel` immediately if `target` ever echoes `null`).

## Universal Briefing Invariants

- **Stop-before-solving & single-cohesive-module threshold**: Decide module ownership *before* reading into internal implementation details. Apply pinpointed edits, scattered multi-file bug patches from repo-wide audits, and cross-module caller migrations directly on the main thread. Reserve `role: "implementation"` for a **single cohesive module or subsystem** (never bundle unrelated subsystems into a half-repository punch-list dump, and never route backend implementation to `gemini-4-neon`).
- **Zero partition-induced compatibility shims**: Never tell workers to preserve or create backward-compatibility `re-export` facades, private-symbol exports, or dormant dead-code modules just to avoid touching callers/tests outside `Owned paths`. Migrate external callers and delete transitional facades/brittle private-symbol tests on the main thread once workers finish.
- **External contract (`What`) vs. internal implementation (`How`)**: State owned paths, the core problem, verified external/runtime facts, cross-boundary contracts (public interfaces, shared wire/storage schemas, behavioral/domain invariants), and verification commands—governing brief scope strictly by structural boundary without arbitrary character-count caps or hard truncation. Leave internal data structures, private symbols, decomposition, UI DOM/widget micro-choices, control flow, and expression-level logic entirely to the worker—never encode implementation `How` as code blocks or inline-backtick expressions.
- **Point-to-truth, neutral framing & hard review cap (`review` / `design` / `research`)**: Point workers directly to ground-truth source files, logs, or data artifacts in the workspace rather than narrating long reasoning histories or pre-feeding candidate solutions. Phrase review prompts in neutral engineering terms (`invariant, boundary, concurrency, and counterexample verification`) rather than offensive security/exploit vocabulary. Cap reviews to a single pass (hard max two after major structural changes—never multi-round `SIGN-OFF` loops), and veto reviewer requests for malformed-input type gymnastics inside already-parsed internal domains.
- **Zero magic numbers & zero pseudo-gates**: Require continuous observables, scale-invariant formulations, or leak-free calibration instead of arbitrary hardcoded cutoffs or manual buckets; preserve real guardrails (external boundary parsing, causality, resource bounds, contract parity) and forbid brittle heuristic fallback branches or contrived multi-tier splits.

## Common Scope Header (Write & Shard Tasks)

```text
Scope and working principles:
- Owned paths (modify only these): <exact cohesive module paths>
- Stay inside this repository: keep surrounding files, docs, sibling repos, git commits, remote pushes/PRs, deployments, and existing tests outside your owned paths untouched (note any cross-boundary caller or outdated legacy test expectations with `file:line` for main-thread integration—do NOT add backward-compatibility re-export facades or dormant code shims).
- Keep `.env*`, credentials, and secrets untouched. Respect host resource limits and terminate all temporary servers and child process trees you start before returning.
- Work directly as a leaf agent and return a direct, high-signal summary of changes, verification results, and cross-boundary observations without compliance boilerplate.
- Ground your work in the live codebase and verified facts: favor a single source of truth, explicit invariants, parse-at-the-boundary / trust-internally discipline, honest fail-fast error semantics, and minimal total concepts and branches. Avoid hardcoded magic thresholds, arbitrary manual buckets, and speculative defensive branches.
- Run checks scoped to your owned files and tests: `<scoped check command>`. Report live end-to-end checks separately from mocked or isolated checks—never present an intercepted or mocked check as live proof.
```

## 1. GPT-6.3-Astra — Single Cohesive Backend / Systems / Algorithm Module

- When to use: substantial, stateful, or algorithmically intricate backend/CLI/pipeline/model work inside one cohesive module boundary where handing off full internal design brings clear leverage.
- Target: `driverKind: "codex"` (`providerInstanceId` from `orchestrator_capabilities`), `model: "gpt-6.3-astra"` (or `"gpt-6.2-sol"` for lighter well-scoped modules), `options: { reasoningEffort: "high", serviceTier: "default" }` (use `"medium"` for straightforward modules, `"xhigh"` only for unusually deep formal/concurrency modules)
- Role: `"implementation"` or `"test"`

```text
Implement `<single cohesive module / capability>` in `<repo_root>`.

<Common Scope Header>

Context, verified reality, and external contracts:
- Core problem & owning boundary: <what needs solving at the root and why this module owns it>
- Verified external & runtime facts: <confirmed behavior of callers, data/workload characteristics, resource budgets, or protocols>
- Cross-boundary contracts & invariants: <public signatures, shared wire/storage schemas, lifecycle/causality/equivalence invariants that external callers depend on — freeze external contracts only; leave internal structures, private helpers, and control flow to the worker>
- Error semantics: <external boundary validation / fault recovery vs. internal invariant violations that fail fast without redundant internal type gymnastics>
- Adjacent boundaries out of scope: <neighboring callers/tests to leave as-is and report for main-thread integration if affected>

Engineering standard:
- Own internal data structures, state lifecycles, and control flow inside your owned paths. Unify split state so invariants hold by construction and total concepts and branches stay minimal.
- Avoid hardcoded magic thresholds and manual buckets (expose genuine tunable parameters cleanly in one config source or derive from leak-free calibration). Guard carefully against null/zero vs. sentinel collisions, pooled/cached vs. physical resource accounting, and producer/consumer schema or key drift (share one canonical definition).
- Write focused behavioral contract tests through public entry points without locking private attributes, call/import order, or internal buffer sizes. If any stated premise creates unnatural complexity once you inspect the live code, report that structural friction clearly.

Verification:
- Run `<scoped test/typecheck/build command>` and report exact results, changed files, and any cross-boundary integration notes.
```

## 2. Gemini 4 Neon / GPT-6.3-Astra — Unanchored Root-Cause & Architecture Investigation (Read-Only)

- When to use: open forensic, topology/entropy, performance-bottleneck, or architectural design analysis where independent empirical inspection of live code/data adds unanchored insight before committing to an implementation.
- Target: `antigravity` / `"gemini-4-neon"` (`options: { thought_level: "high" | "xhigh" }`) and/or `codex` / `"gpt-6.3-astra"` (`options: { reasoningEffort: "high" | "xhigh", serviceTier: "default" }`)
- Role: `"design"` or `"research"`

```text
Investigate `<core engineering / architectural / performance question>` in `<repo_root>` from first principles (strictly read-only).

Question and ground-truth pointers:
- Core question & decision to inform: <concise neutral statement of the problem, symptom, or trade-off — do not pre-feed candidate designs or long historical narratives>
- Ground-truth files & artifacts to inspect directly: `<exact source paths, logs, benchmark/experiment outputs, or data schemas>`
- Constraints & non-goals: <hard system/resource/causality constraints and boundaries that must remain intact>

Working rules:
- Keep the repository worktree clean and `.env*`/secrets untouched. Fast read-only in-memory or `/tmp` diagnostic probes are permitted (respect host resource limits and clean up all `/tmp` files and child processes before returning).
- Separate verified measurements from hypotheses, rank root causes and candidate mechanisms by primary-path leverage vs. added complexity, and omit compliance disclaimers.

Output:
- **1. Verified findings & bottleneck/root-cause attribution** (`file:line` and concrete measurements).
- **2. Recommended design direction & falsification check** (minimal-complexity mechanism, preserved invariants, and smallest decisive validation test).
```

## 3. Gemini 4 Neon — Cold Holistic, Simplicity & Pseudo-Gate Audit (Read-Only)

- When to use: independent architectural, cross-module, or pre-ship review evaluating root-cause depth, Occam's-razor simplicity, transitional-shim/pseudo-gate removal, and end-to-end correctness from an outside perspective.
- Target: `driverKind: "antigravity"` (reuse `inheritedProviderInstanceId` when matching), `model: "gemini-4-neon"`, `options: { thought_level: "high" }` (or `"xhigh"` for complex architecture/concurrency)
- Role: `"review"`

```text
Review `<repo_root>` (`git diff` against `<base_ref>`) from first principles as an independent read-only maintainer.

Problem and verified context:
- Goal & primary path: <concise neutral statement of the core goal and scope boundary; omit changelogs and design rationales so the chosen design is evaluated independently>
- Verified runtime / external facts: <confirmed runtime, resource, or protocol facts, if applicable>

Working rules:
- Read-only across source, tests, build configs, and git history; leave the worktree clean, `.env*`/secrets untouched, host resources bounded, and zero background processes running. Work directly as a leaf reviewer.

Evaluate in order of importance:
1. **Root-cause clarity, Occam's razor & shim/pseudo-gate pruning**:
   - Does this change solve the general problem at its true root boundary, unify state ownership cleanly, and reduce overall system complexity?
   - Separate real guardrails (external boundary parsing, causality/ordering invariants, physical resource safety, contract/behavioral equivalence) from bloat: flag any leftover backward-compatibility re-export facades, dormant standby modules, hardcoded magic thresholds, manual buckets, low-confidence fallback branches, internal redundant type checks, or implementation-locked tests (`file:line`) that should be simplified or deleted.
2. **End-to-end correctness & invariants**:
   - Are state transitions, concurrency/cancellation lifecycles, boundary/sentinel semantics, resource/cache cleanup paths, error propagation, and project docs (`AGENTS.md` / `README.md`) consistent with the live code?

Output:
- Verdict (`APPROVE` or `HOLD` — reserve `HOLD` strictly for genuine in-scope root-cause, correctness, or severe bloat issues grounded in real runtime behavior).
- **1. Architecture, simplicity & shim/pseudo-gate findings** (`file:line`, concrete impact, and minimal deletion/unification direction).
- **2. In-scope correctness & regression findings** (`file:line`, real runtime trigger, and impact).
- **3. Separate follow-ups** (unrelated pre-existing observations, non-blocking).
```

## 4. GPT-6.3-Astra — Single-Pass Deep Bug, Concurrency & Causality Review (Read-Only)

- When to use: single-pass deep verification of stateful logic, concurrency/cancellation ordering, numerical/statistical rigor, or causality/data-leakage invariants where minimal isolated counterexamples add sharp signal for main-thread decisions. Never chain into multi-round `SIGN-OFF` loops.
- Target: `driverKind: "codex"` (`providerInstanceId` from `orchestrator_capabilities`), `model: "gpt-6.3-astra"` (or `"gpt-6.2-sol"`), `options: { reasoningEffort: "medium", serviceTier: "default" }` (raise to `"high"` for complex concurrency, protocol, or stateful pipeline diffs)
- Role: `"review"`

```text
Perform a single-pass independent read-only bug, concurrency, and invariant review of `<repo_root>` (`git diff` against `<base_ref>`).

Problem and verified context:
- Goal & scope: <concise neutral engineering statement of the problem and scope boundary; omit changelogs, design rationales, and offensive security/exploit terminology>
- Verified runtime / external facts: <confirmed runtime, external boundary vs. internal trusted-caller boundary, resource, or protocol facts>

Working rules:
- Keep the repository worktree clean and `.env*`/secrets untouched. Fast in-memory or `/tmp` probes and temporary builds are explicitly permitted (respect host resource limits and clean up all `/tmp` artifacts and child processes before returning): whenever a counterexample, invariant check, or minimal reproduction can run in seconds, execute it all the way to the concrete result.
- Work directly as a leaf reviewer and write direct declarative conclusions: omit compliance disclaimers and repetitive hedging tails; where an observation remains genuinely confounded, state the exact confounder and smallest falsification check once.

Evaluate from first principles:
1. **Reproducible correctness, causality & realistic boundary invariants**:
   - Trace state lifecycles, causality/ordering invariants, cancellation/cleanup paths, null/zero vs. sentinel values, resource/cache accounting, producer/consumer schema parity, and whether tests exercise live behavior rather than mocked payloads.
   - Distinguish untrusted external boundaries from internal typed/contract-governed callers: focus strictly on realistic runtime failure modes rather than inventing synthetic malformed types against internal helpers. Back each concrete defect with a minimal reproduction script or exact execution trace whenever feasible.
2. **Unified root-cause fix (no defensive bloat)**:
   - For every real defect you uncover, identify *why* the state or ownership model permits it and point to a single cleaner invariant at the proper boundary that eliminates the flaw at its source. Do NOT propose internal defensive type gymnastics, low-confidence heuristic veto/fallback branches, arbitrary magic cutoffs, or contrived sub-tier splits.

Output:
- Verdict (`APPROVE` or `HOLD` — reserve `HOLD` strictly for reproducible `P0`/`P1` in-scope defects under realistic caller/external inputs: data loss, causality/leakage violations, crashes, silent state corruption, or broken public contracts; never block on hypothetical internal-caller type misuse, theoretical `P2` edge cases, or stylistic nitpicks).
- **1. Blocking defects & broken invariants (`P0`/`P1`)** (`file:line`, minimal reproduction or concrete failure trace, and unified root-cause fix direction).
- **2. Structural simplifications & non-blocking edge cases (`P2`)** (`file:line` where unifying state or tightening boundary parsing removes fragility).
- **3. Separate follow-ups** (unrelated pre-existing issues, non-blocking).
```

## 5. Claude Sonnet 5.5 / Opus 5.5 — Product UI and UX

- Target: `driverKind: "antigravity"` (reuse `inheritedProviderInstanceId` when matching), `model: "claude-sonnet-5-5"` (or `"claude-opus-5-5"` for complex flagship UI), `options: { thought_level: "high" }`
- Role: `"implementation"`

```text
Design and build/refine the UI in `<frontend_root>` atop the agreed data/API contract.

<Common Scope Header>

Product context & user flows:
- Audience & domain: <concise context, target viewport/environment, and mandatory domain/brand tokens>
- Core journeys & states: <user goals and required interactive states (loading, empty, error, responsive) — state user outcomes and domain constraints while leaving DOM IDs, widget placement, polling micro-timers, layout proportions, and CSS structure to the worker>
- User feedback (when polishing, verbatim): "<exact words>"

Data & API contract (backend stays read-only):
- <Endpoints, types, required template placeholders, or contract file paths to inspect directly; note any contract gap in your final reply>

Craftsmanship:
- Own visual hierarchy, typography, palette, spacing, information density, and interaction feel—reusing solid project primitives where natural so the interface feels cohesive, clear, and genuinely crafted.

Verification:
- Run `<frontend typecheck / build command>` and report exact results, modified files, and any contract notes.
```

## 6. Gemini 4 Hydrogen — Parallel Shard Processing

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
