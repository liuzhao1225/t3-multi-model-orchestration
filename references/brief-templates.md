# Multi-Model Role Brief Templates

Use these templates when delegating via `delegate_task`. Pass a clear `title` reflecting the slice and lens (for example `Backend [GPT]: Session Store`, `UI [Claude]: Analytics View`, `Review [Neon]: Holistic & Simplicity`, or `Review [GPT]: Concurrency & Protocol`).

## Common Scope Header (Write & Shard Tasks)

```text
Scope and working principles:
- Owned paths (modify only these): <exact paths>
- Keep surrounding files, docs, git commits, and existing tests outside your owned paths untouched (note any outdated legacy test expectations with `file:line`).
- Keep `.env*`, credentials, and secrets untouched.
- Work directly as a leaf agent and return your complete summary, verification results, and any cross-boundary observations in your final reply.
- Ground your work in the live codebase and verified facts: favor a single source of truth, explicit invariants, honest fail-fast error semantics, and the cleanest general model that fits the problem.
- Run checks scoped to your owned files and tests: `<scoped check command>`.
```

## 1. GPT-6.2-Astra — Complex Backend / Systems Module

- When to use: substantial, stateful, or algorithmically intricate backend/CLI/pipeline work where delegating a cohesive module brings clear leverage.
- Target: `providerInstanceId: "codex"`, `driverKind: "codex"`, `model: "gpt-6.2-astra"`, `options: { reasoningEffort: "high", serviceTier: "default" }`
- Role: `"implementation"` or `"test"`

```text
Implement `<module / capability / root-cause fix>` in `<repo_root>`.

<Common Scope Header>

Context, verified reality, and contracts:
- Core problem & owning boundary: <what needs solving at the root and why this boundary owns it>
- Verified runtime & external facts: <confirmed behavior of callers, protocols, or external binaries>
- External contracts & invariants: <public interfaces, wire/storage schemas, lifecycle/isolation invariants>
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

- When to use: independent architectural, cross-module, or pre-ship review evaluating root-cause depth, code honesty, simplicity, and end-to-end correctness with fresh eyes.
- Target: `providerInstanceId: "antigravity"`, `driverKind: "antigravity"`, `model: "gemini-4-neon"`, `options: { thought_level: "high" }` (or `"xhigh"` for subtle architecture/concurrency)
- Role: `"review"`

```text
Review `<repo_root>` (`git diff` against `<base_ref>`) from first principles as an independent read-only maintainer.

Problem and verified context:
- Goal & scope: <concise neutral statement of the user problem and scope boundary, leaving the chosen design open to evaluation>
- Verified runtime / external facts: <confirmed runtime or protocol facts, if applicable>

Working rules:
- Read-only across source, tests, build configs, and git history; leave the worktree clean and `.env*`/secrets untouched. Work directly as a leaf reviewer.

Evaluate in order of importance:
1. **Root-cause clarity, honesty & simplicity**:
   - Does this change solve the general problem at its true root boundary, unify state ownership cleanly, and leave the codebase simpler and clearer?
   - Do tests genuinely exercise real behavior and contracts?
   - Point out any misplaced boundary, shortcut, or extraneous complexity (`file:line`) that can be simplified, collapsed, or removed.
2. **End-to-end correctness & invariants**:
   - Are state transitions, concurrency/cancellation lifecycles, entity/session isolation, error propagation, and caller contracts sound under real runtime conditions?

Output:
- Verdict (`APPROVE` or `HOLD` — reserve `HOLD` for genuine in-scope issues grounded in real runtime behavior).
- **1. Architecture, honesty & simplicity findings** (`file:line` and concrete simplification or boundary direction).
- **2. In-scope correctness & regression findings** (`file:line`, real runtime trigger, and impact).
- **3. Separate follow-ups** (unrelated pre-existing observations, non-blocking).
```

## 3. GPT-6.2-Astra — Targeted Deep Bug & Invariant Review (Read-Only)

- When to use: intricate stateful logic, subtle concurrency/cancellation ordering, or wire/protocol mechanics where microscopic bug-hunting adds sharp signal for main-thread judgment.
- Target: `providerInstanceId: "codex"`, `driverKind: "codex"`, `model: "gpt-6.2-astra"`, `options: { reasoningEffort: "high", serviceTier: "default" }`
- Role: `"review"`

```text
Perform an independent read-only bug and invariant review of `<repo_root>` (`git diff` against `<base_ref>`).

Problem and verified context:
- Goal & scope: <concise neutral statement of the user problem and scope boundary, leaving the chosen design open to evaluation>
- Verified runtime / external facts: <confirmed runtime or protocol facts, if applicable>

Working rules:
- Read-only across source, tests, build configs, and git history; leave the worktree clean and `.env*`/secrets untouched. Work directly as a leaf reviewer.

Evaluate from first principles:
1. **Deep correctness, concurrency & edge-case invariants**:
   - Trace state lifecycles, ordering/cancellation paths, multi-entity/session isolation, caller/callee contracts, narrowed branches, and whether tests exercise real runtime behavior.
2. **Structural root cause**:
   - For every flaw or race you uncover, trace *why* the current state or ownership model permits it and point toward a cleaner invariant or simpler boundary that eliminates the flaw at its source.

Output:
- Verdict (`APPROVE` or `HOLD` — reserve `HOLD` for concrete, reproducible in-scope defects grounded in real runtime behavior).
- **1. In-scope bugs & broken invariants** (`file:line`, concrete runtime failure trace, and root-cause fix direction).
- **2. Structural simplifications** (`file:line` where unifying state or tightening invariants removes fragility).
- **3. Separate follow-ups** (unrelated pre-existing issues, non-blocking).
```

## 4. Claude Sonnet 5.5 / Opus 5.5 — Product UI and UX

- Target: `providerInstanceId: "antigravity"`, `driverKind: "antigravity"`, `model: "claude-sonnet-5-5"` (or `"claude-opus-5-5"` for complex flagship UI), `options: { thought_level: "high" }`
- Role: `"implementation"`

```text
Design and build/refine the UI in `<frontend_root>` atop the agreed data/API contract.

<Common Scope Header>

Product context & user flows:
- Audience & domain: <concise context>
- Core journeys & states: <key workflows, plus loading, empty, error, and responsive states>
- User feedback (when polishing, verbatim): "<exact words>"

Data & API contract (backend stays read-only):
- <Endpoints, types, sample payloads, or contract path; note any contract gap in your final reply>

Craftsmanship:
- Own visual hierarchy, typography, palette, spacing, information density, and interaction feel—reusing solid project primitives where natural so the interface feels cohesive, clear, and genuinely crafted.

Verification:
- Run `<frontend typecheck / build command>` and report exact results, modified files, and any contract notes.
```

## 5. Gemini 4 Hydrogen — Parallel Shard Processing

- Target: `providerInstanceId: "antigravity"`, `driverKind: "antigravity"`, `model: "gemini-4-hydrogen"`, `options: { thought_level: "medium" }` (or `"high"` for nuanced semantic judgment)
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
