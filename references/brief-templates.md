# Multi-Model Role Brief Templates

Use these templates when delegating via `delegate_task`. Pass a clear `title` reflecting the slice and lens (for example `Backend [GPT]: Session Store`, `UI [Claude]: Analytics View`, `Review [Neon]: Holistic & Simplicity`, or `Review [GPT]: Concurrency & Protocol`). Resolve `providerInstanceId`, live model IDs, and options from `orchestrator_capabilities` (reusing `inheritedProviderInstanceId` when targeting the main thread's `driverKind`).

## Contract-Level Briefing Standard

- **Direct-edit threshold**: When root-cause investigation already pinpoints the exact lines, expressions, or mechanical edits required, apply them directly on the main thread and reserve delegation for independent review or genuinely open module work.
- **Freeze boundaries, leave internals open**: Specify owned paths, the core problem, verified runtime/external facts, cross-boundary contracts (public APIs, shared wire/storage schemas, domain/brand invariants), and verification commands. Leave internal helper signatures, private constants, local data structures, queries, control flow, and pixel/column layout choices to the worker.
- **Unanchored reviews**: State only the user problem, scope boundary, and verified runtime facts in review briefs; omit main-thread changelogs and design justifications.
- **Empirical follow-through & zero CYA prose (especially for `gpt-6.3-astra`)**: Authorize read-only reviewers and auditors to run fast in-memory or `/tmp` probes (cleaned up before exit) so any cheap metric, correlation, synthetic control, or counterexample is computed all the way to a concrete result. Require direct declarative conclusions without compliance affidavits ("I modified no files / ran no training") or per-paragraph hedging tails ("this count alone does not prove...").

## Common Scope Header (Write & Shard Tasks)

```text
Scope and working principles:
- Owned paths (modify only these): <exact paths>
- Stay inside this repository: keep surrounding files, docs, sibling repos, git commits, remote pushes/PRs, deployments, and existing tests outside your owned paths untouched (note any outdated legacy test expectations with `file:line`).
- Keep `.env*`, credentials, and secrets untouched, and stop any temporary servers or background processes you start before returning.
- Work directly as a leaf agent and return a direct, high-signal summary of changes, verification results, and cross-boundary observations without compliance boilerplate.
- Ground your work in the live codebase and verified facts: favor a single source of truth, explicit invariants, honest fail-fast error semantics, and the cleanest general model that fits the problem.
- Run checks scoped to your owned files and tests: `<scoped check command>`. Report live end-to-end checks separately from mocked or isolated checks—never present an intercepted or mocked check as live proof.
```

## 1. GPT-6.3-Astra — Bounded Complex Backend / Systems Module

- When to use: substantial, stateful, or algorithmically intricate backend/CLI/pipeline work inside a settled single-repo boundary where delegating a cohesive module brings clear leverage.
- Target: `driverKind: "codex"` (`providerInstanceId` from `orchestrator_capabilities`), `model: "gpt-6.3-astra"` (or `"gpt-6.2-sol"` for lighter well-scoped modules), `options: { reasoningEffort: "high", serviceTier: "default" }` (use `"medium"` for straightforward modules, `"xhigh"` only for unusually deep algorithmic/concurrency modules)
- Role: `"implementation"` or `"test"`

```text
Implement `<module / capability / root-cause fix>` in `<repo_root>`.

<Common Scope Header>

Context, verified reality, and contracts:
- Core problem & owning boundary: <what needs solving at the root and why this boundary owns it>
- Verified runtime & external facts: <confirmed behavior of callers, protocols, or external binaries>
- External contracts & invariants: <public interfaces, shared wire/storage schemas, lifecycle/isolation invariants — freeze cross-boundary contracts only; leave internal helpers, private constants, and control flow to the worker>
- Error semantics: <which external faults require explicit recovery vs. internal invariant violations that fail fast>
- Adjacent boundaries out of scope: <neighboring areas to leave as-is and note separately if relevant>

Engineering standard:
- Own internal data structures, state lifecycles, and control flow inside your owned paths. Unify split state where helpful so invariants hold by construction and total concepts and branches stay minimal.
- Trust guaranteed types and contracts, solve the general problem directly, and write focused tests that exercise real behavior through real logic.
- If any stated premise or contract creates unnatural complexity once you inspect the live code, explain that structural friction clearly in your reply so the boundary can be refined.

Verification:
- Run `<scoped test/typecheck command>` and report exact results, changed files, and any deeper observations.
```

## 2. Gemini 4 Neon — Cold Holistic & Simplicity Review (Read-Only)

- When to use: independent architectural, cross-module, or pre-ship review evaluating root-cause depth, simplicity, and end-to-end correctness from an outside perspective.
- Target: `driverKind: "antigravity"` (reuse `inheritedProviderInstanceId` when matching), `model: "gemini-4-neon"`, `options: { thought_level: "high" }` (or `"xhigh"` for complex architecture/concurrency)
- Role: `"review"`

```text
Review `<repo_root>` (`git diff` against `<base_ref>`) from first principles as an independent read-only maintainer.

Problem and verified context:
- Goal & scope: <concise neutral statement of the user problem and scope boundary; omit changelogs and design rationales so the chosen design is evaluated independently>
- Verified runtime / external facts: <confirmed runtime or protocol facts, if applicable>

Working rules:
- Read-only across source, tests, build configs, and git history; leave the worktree clean, `.env*`/secrets untouched, and no background processes running. Work directly as a leaf reviewer.

Evaluate in order of importance:
1. **Root-cause clarity & simplicity**:
   - Does this change solve the general problem at its true root boundary, unify state ownership cleanly, and leave the codebase simpler and clearer?
   - Do tests exercise real behavior and contracts?
   - Point out any misplaced boundary, shortcut, or unnecessary complexity (`file:line`) that can be simplified, merged, or removed.
2. **End-to-end correctness & invariants**:
   - Are state transitions, concurrency/cancellation lifecycles, entity/session isolation, error propagation, and caller contracts sound under real runtime conditions?

Output:
- Verdict (`APPROVE` or `HOLD` — reserve `HOLD` for genuine in-scope issues grounded in real runtime behavior).
- **1. Architecture & simplicity findings** (`file:line` and concrete simplification or boundary direction).
- **2. In-scope correctness & regression findings** (`file:line`, real runtime trigger, and impact).
- **3. Separate follow-ups** (unrelated pre-existing observations, non-blocking).
```

## 3. GPT-6.3-Astra — Targeted Deep Bug & Invariant Review (Read-Only)

- When to use: complex stateful logic, subtle concurrency/cancellation ordering, or wire/protocol mechanics where detailed bug review backed by isolated reproductions adds clear signal for main-thread decisions.
- Target: `driverKind: "codex"` (`providerInstanceId` from `orchestrator_capabilities`), `model: "gpt-6.3-astra"` (or `"gpt-6.2-sol"`), `options: { reasoningEffort: "medium", serviceTier: "default" }` (raise to `"high"` for complex concurrency, protocol, or state-machine diffs)
- Role: `"review"`

```text
Perform an independent read-only bug and invariant review of `<repo_root>` (`git diff` against `<base_ref>`).

Problem and verified context:
- Goal & scope: <concise neutral statement of the user problem and scope boundary; omit changelogs and design rationales so the chosen design is evaluated independently>
- Verified runtime / external facts: <confirmed runtime or protocol facts, if applicable>

Working rules:
- Keep the repository worktree clean and `.env*`/secrets untouched. Fast in-memory or `/tmp` probes and temporary builds are explicitly permitted (clean up `/tmp` artifacts and processes before returning): whenever a slice metric, correlation, synthetic noise control, or minimal reproduction can be computed in seconds, run it all the way to the concrete result.
- Work directly as a leaf reviewer and write direct declarative conclusions: omit compliance affidavits ("I modified no files / ran no training / touched no vault") and repetitive hedging tails ("this count alone does not establish..."); where a metric remains genuinely confounded, state the exact confounder and smallest falsification check once.

Evaluate from first principles:
1. **Deep correctness, concurrency & edge-case invariants**:
   - Trace state lifecycles, ordering/cancellation paths, multi-entity/session isolation, caller/callee contracts, narrowed branches, and whether tests prove live runtime behavior rather than mocked payloads.
   - Back each concrete defect with a minimal isolated reproduction script or exact execution trace whenever feasible.
2. **Structural root cause**:
   - For every flaw or race you uncover, trace *why* the current state or ownership model permits it and point toward a cleaner invariant or simpler boundary that eliminates the flaw at its source.

Output:
- Verdict (`APPROVE` or `HOLD` — reserve `HOLD` strictly for reproducible `P0`/`P1` in-scope defects: data loss, crashes, or broken core contracts grounded in real runtime behavior; never block on theoretical `P2` edge cases).
- **1. Blocking defects & broken invariants (`P0`/`P1`)** (`file:line`, minimal reproduction or concrete failure trace, and root-cause fix direction).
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
