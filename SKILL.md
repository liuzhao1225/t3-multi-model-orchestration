---
name: t3-multi-model-orchestration
version: 0.5.2 # Release version single source of truth; follow repo AGENTS.md before publishing
description: >-
  Coordinate a flagship Gemini main thread (Gemini 4 Neon or Carbon),
  GPT-6.3-Astra (Codex, default service tier, with GPT-6.2-Sol as lighter
  option), Claude Sonnet 5.5 / Opus 5.5 (via antigravity), and Gemini 4 Hydrogen
  in T3 Code. Based on first-principles reasoning, Occam's razor, anti-Goodhart
  guardrails, zero magic numbers, fast-to-full validation funnels, and
  cohesive contract-boundary Tech-Lead routing—executing pinpointed or scattered
  fixes, cross-boundary facade teardown, and track leadership on the main
  thread, delegating single cohesive backend/systems/algorithm modules and
  single-pass reproducible bug reviews to GPT, product UI/UX to Claude, holistic
  simplicity audits to cold Neon, and parallel shards to Hydrogen. Use for
  multi-model engineering, deep refactoring, architecture/bug reviews, algorithm
  iteration, or batch pipelines (多模型协作、第一性原理重构、契约边界委派、前后端并行开发、独立冷审).
---

# Multi-Model Orchestration

Run a direct flagship Gemini model (`gemini-4-neon` or `gemini-4-carbon`) on the main thread as **Tech Lead, Router, and Primary Maintainer**—keeping analysis, routing, narrative synthesis, cross-boundary integration, and direct editing in one main-thread model rather than wrapping the main thread in `Orchestrator (*)` delegation modes. Keep every delegated task a single leaf step (main thread -> worker) and maintain the user's language consistently across long runs and English tool/review outputs.

## Update Check

When activating this skill, run `python3 <skill_dir>/scripts/check_update.py` once (24h local cache, 3s timeout, read-only, never blocks; set `MULTI_MODEL_ORCHESTRATION_NO_UPDATE_CHECK=1` to disable). Proceed silently on `UP_TO_DATE`, `CHECK_SKIPPED`, or `CHECK_DISABLED`. Only when it prints `UPDATE_AVAILABLE`, briefly inform the user of the current/latest versions and ask whether to update—never run `--apply` or modify skill files without explicit user confirmation. Once confirmed, run `python3 <skill_dir>/scripts/check_update.py --apply` (or the reported `update_cmd`) and re-read `SKILL.md`.

## First Principles (The Right Way)

- **Verified facts, single source of truth & zero magic numbers (`正见`)**: base every design, test, and review on verified code, protocol, and runtime facts. Consolidate split state into a single source of truth so invariants hold by design. Outside inherent protocol, hardware, or model-architecture constants, avoid hardcoded magic thresholds, arbitrary manual buckets, and guessed weights—prefer raw continuous observables, scale-invariant formulations, or leak-free data calibration, exposing any genuine tunable parameter in one config source backed by sensitivity or ablation evidence.
- **Independent thinking, Occam's razor & architecture stop-loss (`正思惟`)**: the main thread analyzes the root problem directly, decides ownership before diving into module internals, edits code directly when changes are pinpointed or scattered across many files, and evaluates every review finding independently. Measure progress by **root-cause clarity and lower system complexity**: when deeper investigation uncovers a more fundamental root cause—or when two consecutive local tweaks yield marginal gains and expose a representation or architectural ceiling—stop stacking local patches and rebuild cleanly at the right boundary.
- **Anti-Goodhart: real guardrails vs. pseudo-gates**: preserve genuine guardrails (external boundary parsing, causality and ordering invariants, resource headroom, behavioral/numerical equivalence, honest fail-fast error semantics, and public contracts) while rejecting both forward Goodharting (weakened assertions, post-hoc status backfilling, silent fallbacks) and reverse pedantic Goodharting (turning low-confidence auxiliary diagnostics into hard veto branches, splitting clear domain outcomes into contrived multi-tier buckets, or stacking internal malformed-input type checks inside already-trusted internal domains).
- **Role specialization & strict boundaries (`知人善任`)**:
  - **Main thread (`gemini-4-neon` / `gemini-4-carbon`)**: full-context root-cause investigation, urgent incident fixes, autonomous worktree track leadership, product/executive narrative and concrete case synthesis, architecture and routing decisions, direct edits for pinpointed or scattered cross-file fixes, post-worker cross-boundary facade/caller cleanup, and final review veto.
  - **`gpt-6.3-astra` (`codex`, or `gpt-6.2-sol` when a lighter pass fits)**: strictly a **leaf specialist** for a single cohesive, stateful backend/systems/algorithm module inside an external contract boundary, and **single-pass** deep bug, concurrency, or causality review backed by minimal reproductions. Never use `gpt-6.3-astra` as an autonomous project/track owner, open-ended product/narrative lead, or multi-round sign-off gatekeeper.
  - **`claude-sonnet-5-5` / `claude-opus-5-5` (`antigravity`)**: product UI/UX, visual hierarchy, and complete interactive flows built on clear data/API contracts. Reserve backend/systems module implementation for `gpt-6.3-astra` (or the main thread) and simplicity audits for cold `gemini-4-neon`.
  - **Cold `gemini-4-neon` (`antigravity`)**: independent read-only outside audit (or unanchored architectural investigation) of overall coherence, Occam's-razor simplicity, root-cause depth, pseudo-gate removal, and end-to-end correctness.
  - **`gemini-4-hydrogen` (`antigravity`)**: high-throughput execution on independent batch shards backed by deterministic validators.

## Models & Routing Reference

Before the first `delegate_task`, load the exact schemas via `tool_search` (`"orchestrator_capabilities delegate_task"`) and call `orchestrator_capabilities` once per thread (pass `search` only if a desired model is absent from the short list). Resolve live `providerInstanceId`, model IDs, and provider-specific `options` keys (`thought_level` on `antigravity`; `reasoningEffort` and `serviceTier` on `codex`)—reusing `inheritedProviderInstanceId` whenever targeting the main thread's `driverKind` rather than hardcoding an instance name.

| Role | Target (`driverKind` / `model` / `options`) | Best suited for |
|---|---|---|
| Main-thread Tech Lead & cold holistic reviewer | `antigravity` / `gemini-4-neon` or `gemini-4-carbon` (`thought_level: "high"`, or `"xhigh"` on `gemini-4-neon` for complex architecture/concurrency) | Root-cause investigation, urgent or scattered cross-file fixes, cross-boundary facade teardown, narrative/case synthesis, cold simplicity/pseudo-gate audits, and final review decisions |
| Cohesive backend builder & single-pass bug reviewer | `codex` / `gpt-6.3-astra` (or `gpt-6.2-sol`; `reasoningEffort: "medium"` for focused bug review, `"high"` for complex stateful/concurrency/protocol modules, `"xhigh"` for deep formal/algorithmic work; `serviceTier: "default"`) | A single cohesive, stateful backend/CLI/pipeline/algorithm module inside a fixed external contract; single-pass bug, concurrency, and causality review with minimal reproductions |
| Product UI and UX specialist | `antigravity` / `claude-sonnet-5-5` (or `claude-opus-5-5` for complex flagship UI; `thought_level: "high"`) | Layout, visual direction, typography, dashboards, and complete interactive states behind clear API contracts |
| Parallel shard worker | `antigravity` / `gemini-4-hydrogen` (`thought_level: "medium"` or `"high"`) | Independent data partitions, structured extraction, and lightweight read-only checks with deterministic validation |

Honor explicit model or effort preferences from the user. Keep `serviceTier: "default"` on Codex (`gpt-6.3-astra` / `gpt-6.2-sol`) unless requested otherwise, and treat live `orchestrator_capabilities` output as authoritative for available model IDs and options. If a target model or provider hits unavailability or account quota (`429` / quota exhausted), do not blindly spam sibling instances of the same provider that may share credential state—verify distinct live quota or report the block clearly before switching providers.

## Standard Engineering Workflow

```mermaid
flowchart TD
  Inquire["1. Verify Facts & Fast-to-Full Validation Funnel"]
  Dispatch["2. Single-Boundary Leaf Dispatch (GPT / Claude / Hydrogen)"]
  Maintain["3. Main-Thread Integration, Shim Teardown & Live Verification"]
  Review["4. Bounded Review & Main-Thread Veto (Neon / GPT)"]
  Ship(["Ship"])

  Inquire -->|"Pinpointed or scattered fixes"| Maintain
  Inquire -->|"Single cohesive module / UI / shards"| Dispatch
  Dispatch --> Maintain
  Maintain -->|"Contained & verified"| Ship
  Maintain -->|"Cross-cutting / stateful / causality risk"| Review
  Review -->|"Direct main-thread refinement / veto"| Ship
  Review -->|"Architecture ceiling or deeper root cause"| Inquire
```

1. **Investigate facts and run fast-to-full validation funnels**:
   - Trace real data/control flow, state lifecycles, callers, and runtime behavior until verified facts are separated from assumptions. Identify the simplest domain model and module ownership boundaries that solve the root problem directly.
   - For expensive builds, benchmarks, simulations, or training/evaluation runs, enforce a **3-stage fast-to-full funnel**: fast local invariant/smoke check -> representative subset single-factor validation (preserving structural distribution and prioritizing primary-path impact) -> single full-scale confirmation run once design settles. Never launch slow full-scale runs blindly during exploratory iteration.

2. **Decide ownership early, keep modules cohesive, and brief strictly at the external contract**:
   - **Stop-before-solving & anti-mega-batching fork**: decide module ownership *before* reading into internal implementation details. Execute localized fixes, scattered multi-file bug lists from repo-wide audits, and cross-module renames directly on the main thread. Delegate `role: "implementation"` only for a **single cohesive module or subsystem** where handing off full internal design brings genuine leverage—never bundle unrelated subsystems into a half-repository punch-list dump, and if investigation has already worked out the exact edits or equations, edit directly on the main thread.
   - **Zero partition-induced compatibility shims**: never instruct parallel workers to create backward-compatibility `re-export` facades, re-export private underscore helpers, or extract dormant dead code into standby modules just to avoid touching callers or brittle tests outside `Owned paths`. Either group a module with its direct callers/tests or complete the cross-boundary caller migration and shim deletion on the main thread right after workers return.
   - **External contract (`What`) vs. internal implementation (`How`)**:
     - Implementation briefs specify *only*—and *completely*, without arbitrary length caps or truncation—what crosses the boundary: problem & goal, owned paths, verified external/runtime facts, public interfaces/schemas/invariants that external callers depend on, and acceptance verification commands. Leave internal data structures, private symbols, decomposition, UI DOM/layout micro-choices, control flow, and expression-level logic entirely to the worker (never dictate internal `How` in code blocks or inline-backtick expressions). Workers keep existing tests outside their owned paths read-only so outdated assertions surface explicitly (`file:line`).
     - Review and open-investigation (`review` / `design` / `research`) briefs specify *only* the core question/goal, scope boundary, and pointers to ground-truth workspace files/artifacts—never re-narrate long reasoning histories or pre-feed favored hypotheses.

3. **Audit diffs, tear down transitional glue, verify end to end, and keep the host clean**:
   - Inspect `git diff` and `git status -s` directly on the main thread, removing any transitional compatibility facades or private-symbol re-exports across worker boundaries. When integrating worker code, explicitly check four recurring defect classes:
     1. **Boundary, null & sentinel semantics** (distinguishing valid zero/empty domain values from missing/uninitialized sentinels, and checking empty/off-by-one edge transitions);
     2. **Resource & lifecycle accounting** (accounting for pooled/cached runtime memory vs. physical host headroom, cancellation/timeout propagation, and clean teardown of temporary resources);
     3. **Cross-boundary schema & state parity** (sharing one canonical schema/key definition across producers and consumers or save/restore paths rather than duplicated string literals);
     4. **Behavioral vs. implementation-locked tests** (replacing brittle assertions on private fields, import/call order, or internal buffer sizes with observable contract tests).
   - Verify real behavior end to end, separating live entry-point verification (such as write-then-readback) from mocked or isolated checks. Route heavy compute loads to isolated remote workers when available; bound local concurrent memory/CPU use and terminate entire temporary child process trees, worktrees, and staging files before finishing or switching routes.

4. **Run bounded independent reviews and exercise main-thread veto**:
   - **Hard review cap (1 pass default, hard max 2—including under `/goal` and full-repo refactors)**: run at most one targeted review pass per milestone (plus at most one verification pass after major structural fixes). Fix localized findings directly on the main thread without re-delegating for `SIGN-OFF` ceremony—never treat a reviewer's literal `APPROVE` as a loop condition or enter multi-round `R1..RN` sign-off spirals.
   - Choose review lenses by risk, framing briefs in neutral engineering terms without main-thread changelogs or offensive security/exploit vocabulary (which can trip upstream safety classifiers on Codex):
     - **Cold `gemini-4-neon` review**: audits root-cause depth, Occam's-razor simplicity, state unification, and removal of pseudo-gates, compatibility facades, or dead complexity.
     - **Targeted `gpt-6.3-astra` review** (or `gpt-6.2-sol` for lighter diffs): single-pass check for reproducible `P0`/`P1` logic, concurrency, boundary/resource, mathematical, and causality/leakage defects backed by fast in-memory or `/tmp` counterexample probes (cleaned up before exit), written in direct declarative prose free of compliance disclaimers and repetitive hedging tails.
   - **Independent main-thread veto**: judge every finding against trusted-domain boundaries, primary-path impact, and system simplicity. Adopt genuine bug fixes by strengthening core invariants at the right boundary; firmly **veto** reviewer demands for malformed-input type guards inside already-parsed internal code, low-confidence heuristic fallback branches, arbitrary threshold gates, or contrived sub-tier splits.

## Workspace & Tool Mechanics

1. **Schema-verified dispatch & `target: null` guard**: load `orchestrator_capabilities` and `delegate_task` via `tool_search` first, then invoke `delegate_task` through `tool_call({ name: "delegate_task", arguments: { title, role, target: { providerInstanceId, model, options }, task } })` (or the T3 ACP CLI fallback `acp-mcp-call delegate_task ...` when MCP tools are absent; avoid passing large payloads with nested `target` objects through untyped `call_mcp_tool`, where nested `target` can collapse to `null` and silently fall back to the parent model). Match provider option keys strictly (`thought_level` on `antigravity`; `reasoningEffort` and `serviceTier` on `codex`). If a dispatch echo ever shows `target: null` or the wrong provider/model, call `task_cancel` immediately and re-dispatch with the explicit `target` object.
2. **Reactive wakeup without polling (including `/goal`)**: once async leaf tasks are running and no independent main-thread work remains, state the in-flight tasks concisely and end the turn so T3's reactive wakeup resumes execution upon completion. Never poll running child tasks via `task_status`, `t3_thread_read`, `sleep`, or `schedule` timers.
3. **Isolation & read-only verification**: keep `isolation: "shared"` write paths disjoint across parallel workers and scope worker checks to their owned files/tests, running cross-boundary cleanup and full-repo checks on the main thread once workers finish. Remember that `isolation: "worktree"` checks out the parent commit only (omitting uncommitted edits) and isolates only the current repository, and `role: "review"` / `"design"` / `"research"` has no read-only sandbox under `full-access`—always verify `git status`, workspace cleanliness, and lingering background processes after any worker completes.
4. Keep `.env*`, credentials, and secrets private and outside briefs and worker reads.

## Brief Templates

Read [references/brief-templates.md](references/brief-templates.md) before drafting delegation briefs for cohesive module implementation, unanchored investigation/design, cold holistic audits, single-pass bug reviews, UI work, or parallel shards.
