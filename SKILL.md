---
name: t3-multi-model-orchestration
version: 0.5.1 # Release version single source of truth; follow repo AGENTS.md before publishing
description: >-
  Coordinate a flagship Gemini main thread (Gemini 4 Neon or Carbon),
  GPT-6.3-Astra (Codex, default service tier, with GPT-6.2-Sol as lighter
  option), Claude Sonnet 5.5 / Opus 5.5 (via antigravity), and Gemini 4 Hydrogen
  in T3 Code. Based on first-principles reasoning, Occam's razor, anti-Goodhart
  guardrails, zero magic numbers, fast-to-full validation funnels, and
  contract-boundary Tech-Lead routing—executing pinpointed changes and track
  leadership on the main thread, delegating cohesive backend/systems/algorithm
  modules and single-pass reproducible bug reviews to GPT, product UI/UX to
  Claude, holistic simplicity audits to cold Neon, and parallel shards to
  Hydrogen. Use for multi-model engineering, deep refactoring, architecture/bug
  reviews, algorithm iteration, or batch pipelines (多模型协作、第一性原理重构、契约边界委派、前后端并行开发、独立冷审).
---

# Multi-Model Orchestration

Run a direct flagship Gemini model (`gemini-4-neon` or `gemini-4-carbon`) on the main thread as **Tech Lead, Router, and Primary Maintainer**—keeping analysis, routing, narrative synthesis, and direct editing in one main-thread model rather than wrapping the main thread in `Orchestrator (*)` delegation modes. Keep every delegated task a single leaf step (main thread -> worker).

## Update Check

When activating this skill, run `python3 <skill_dir>/scripts/check_update.py` once (24h local cache, 3s timeout, read-only, never blocks; set `MULTI_MODEL_ORCHESTRATION_NO_UPDATE_CHECK=1` to disable). Proceed silently on `UP_TO_DATE`, `CHECK_SKIPPED`, or `CHECK_DISABLED`. Only when it prints `UPDATE_AVAILABLE`, briefly inform the user of the current/latest versions and ask whether to update—never run `--apply` or modify skill files without explicit user confirmation. Once confirmed, run `python3 <skill_dir>/scripts/check_update.py --apply` (or the reported `update_cmd`) and re-read `SKILL.md`.

## First Principles (The Right Way)

- **Verified facts, single source of truth & zero magic numbers (`正见`)**: base every design, test, and review on verified code, protocol, and runtime facts. Consolidate split state into a single source of truth so invariants hold by design. Outside inherent protocol, hardware, or model-architecture constants, avoid hardcoded magic thresholds, arbitrary manual buckets, and guessed weights—prefer raw continuous observables, scale-invariant formulations, or leak-free data calibration, exposing any genuine tunable parameter in one config source backed by sensitivity or ablation evidence.
- **Independent thinking, Occam's razor & architecture stop-loss (`正思惟`)**: the main thread analyzes the root problem directly, decides ownership before diving into module internals, edits code directly when changes are pinpointed, and evaluates every review finding independently. Measure progress by **root-cause clarity and lower system complexity**: when deeper investigation uncovers a more fundamental root cause—or when two consecutive local tweaks yield marginal gains and expose a representation or architectural ceiling—stop stacking local patches and rebuild cleanly at the right boundary.
- **Anti-Goodhart: real guardrails vs. pseudo-gates**: preserve genuine guardrails (causality and ordering invariants, resource headroom, behavioral/numerical equivalence, honest fail-fast error semantics, and external contracts) while rejecting both forward Goodharting (weakened assertions, post-hoc status backfilling, silent fallbacks) and reverse pedantic Goodharting (turning low-confidence auxiliary diagnostics into hard veto branches, splitting clear domain outcomes into contrived multi-tier buckets, or adding speculative defensive branches for unsubstantiated inputs).
- **Role specialization & strict boundaries (`知人善任`)**:
  - **Main thread (`gemini-4-neon` / `gemini-4-carbon`)**: full-context root-cause investigation, urgent incident fixes, autonomous worktree track leadership, product/executive narrative and concrete case synthesis, architecture and routing decisions, direct edits once internal changes are clear, diff integration audit, and final review judgment.
  - **`gpt-6.3-astra` (`codex`, or `gpt-6.2-sol` when a lighter pass fits)**: strictly a **leaf specialist** for complex, stateful backend/systems/algorithm modules inside an external contract boundary, and **single-pass** deep bug, concurrency, or causality review backed by minimal reproductions. Never use `gpt-6.3-astra` as an autonomous project/track owner, open-ended product/narrative lead, or multi-round sign-off gatekeeper.
  - **`claude-sonnet-5-5` / `claude-opus-5-5` (`antigravity`)**: product UI/UX, visual hierarchy, and complete interactive flows built on clear data/API contracts. Reserve backend/architecture simplicity audits for cold `gemini-4-neon`.
  - **Cold `gemini-4-neon` (`antigravity`)**: independent outside audit of overall coherence, Occam's-razor simplicity, root-cause depth, pseudo-gate removal, and end-to-end correctness.
  - **`gemini-4-hydrogen` (`antigravity`)**: high-throughput execution on independent batch shards backed by deterministic validators.

## Models & Routing Reference

Call `orchestrator_capabilities` once per thread before the first `delegate_task` (pass `search` only if a desired model is absent from the short list). Resolve live `providerInstanceId`, model IDs, and options from its output—reusing `inheritedProviderInstanceId` whenever targeting the main thread's `driverKind` (e.g., `antigravity`) rather than hardcoding an instance name.

| Role | Target (`driverKind` / `model` / `options`) | Best suited for |
|---|---|---|
| Main-thread Tech Lead & cold holistic reviewer | `antigravity` / `gemini-4-neon` or `gemini-4-carbon` (`thought_level: "high"`, or `"xhigh"` on `gemini-4-neon` for complex architecture/concurrency) | Root-cause investigation, urgent fixes, autonomous track ownership, narrative/case synthesis, direct pinpointed edits, cold simplicity/pseudo-gate audits, and final review decisions |
| Bounded backend builder & single-pass bug reviewer | `codex` / `gpt-6.3-astra` (or `gpt-6.2-sol`; `reasoningEffort: "medium"` for focused bug review, `"high"` for complex stateful/concurrency/protocol modules, `"xhigh"` for deep formal/algorithmic work; `serviceTier: "default"`) | Substantial, stateful backend/CLI/pipeline/algorithm modules inside a fixed external contract; single-pass bug, concurrency, and causality review with minimal reproductions |
| Product UI and UX specialist | `antigravity` / `claude-sonnet-5-5` (or `claude-opus-5-5` for complex flagship UI; `thought_level: "high"`) | Layout, visual direction, typography, dashboards, and complete interactive states behind clear API contracts |
| Parallel shard worker | `antigravity` / `gemini-4-hydrogen` (`thought_level: "medium"` or `"high"`) | Independent data partitions, structured extraction, and lightweight read-only checks with deterministic validation |

Honor explicit model or effort preferences from the user. Keep `serviceTier: "default"` on Codex (`gpt-6.3-astra` / `gpt-6.2-sol`) unless requested otherwise, and treat live `orchestrator_capabilities` output as authoritative for available model IDs and options. If a target model or provider hits unavailability or account quota (`429` / quota exhausted), do not blindly spam sibling instances of the same provider that may share credential state—verify distinct live quota or report the block clearly before switching providers.

## Standard Engineering Workflow

```mermaid
flowchart TD
  Inquire["1. Verify Facts & Fast-to-Full Validation Funnel"]
  Dispatch["2. Contract-Boundary Leaf Dispatch (GPT / Claude / Hydrogen)"]
  Maintain["3. Main-Thread Integration Audit & Live Verification"]
  Review["4. Single-Pass Review & Independent Veto (Neon / GPT)"]
  Ship(["Ship"])

  Inquire -->|"Internals already clear / localized"| Maintain
  Inquire -->|"Stop at external interface"| Dispatch
  Dispatch --> Maintain
  Maintain -->|"Contained & verified"| Ship
  Maintain -->|"Cross-cutting / stateful / causality risk"| Review
  Review -->|"Direct main-thread refinement"| Ship
  Review -->|"Architecture ceiling or deeper root cause"| Inquire
```

1. **Investigate facts and run fast-to-full validation funnels**:
   - Trace real data/control flow, state lifecycles, callers, and runtime behavior until verified facts are separated from assumptions. Identify the simplest domain model and module ownership boundaries that solve the root problem directly.
   - For expensive builds, benchmarks, simulations, or training/evaluation runs, enforce a **3-stage fast-to-full funnel**: fast local invariant/smoke check -> representative subset single-factor validation (preserving structural distribution and prioritizing primary-path impact) -> single full-scale confirmation run once design settles. Never launch slow full-scale runs blindly during exploratory iteration.

2. **Decide ownership early and brief strictly at the external contract boundary**:
   - **Stop-before-solving fork**: delegation yields leverage only when handing off genuine internal implementation decisions (`implementation`) or obtaining an unanchored outside mind (`review` / `design` / `research`). Choose ownership *before* diving into module internals: if delegating implementation, **stop reading at the module's external interface**; once investigation has already worked out the internal data structures, state transitions, equations, or exact edits, **apply them directly on the main thread** rather than transcribing prose-disguised code for a worker.
   - **External contract (`What`) vs. internal implementation (`How`)**:
     - Implementation briefs specify *only*—and *completely*, without arbitrary length caps or truncation—what crosses the boundary: problem & goal, owned paths, verified external/runtime facts, public interfaces/schemas/invariants that external callers depend on, and acceptance verification commands. Keep each task cohesive around one boundary and leave internal state representation, private symbols, decomposition, control flow, and expression-level logic entirely to the worker (never dictate internal `How` in code blocks or inline-backtick expressions). Workers keep existing tests outside their owned paths read-only so outdated assertions surface explicitly (`file:line`).
     - Review and open-investigation (`review` / `design` / `research`) briefs specify *only* the core question/goal, scope boundary, and pointers to ground-truth workspace files/artifacts—never re-narrate long reasoning histories or pre-feed favored hypotheses.

3. **Audit diffs against universal integration blind spots, verify end to end, and keep the host clean**:
   - Inspect `git diff` and `git status -s` directly on the main thread. When integrating worker code, explicitly check four recurring defect classes:
     1. **Boundary, null & sentinel semantics** (distinguishing valid zero/empty domain values from missing/uninitialized sentinels, and checking empty/off-by-one edge transitions);
     2. **Resource & lifecycle accounting** (accounting for pooled/cached runtime memory vs. physical host headroom, cancellation/timeout propagation, and clean teardown of temporary resources);
     3. **Cross-boundary schema & state parity** (sharing one canonical schema/key definition across producers and consumers or save/restore paths rather than duplicated string literals);
     4. **Behavioral vs. implementation-locked tests** (replacing brittle assertions on private fields, import/call order, or internal buffer sizes with observable contract tests).
   - Verify real behavior end to end, separating live entry-point verification (such as write-then-readback) from mocked or isolated checks. Route heavy compute loads to isolated remote workers when available; bound local concurrent memory/CPU use and terminate entire temporary child process trees, worktrees, and staging files before finishing or switching routes.

4. **Run bounded independent reviews and exercise main-thread veto**:
   - **Cap review loops (1 pass default, hard max 2)**: run at most one targeted review pass per milestone (plus at most one verification pass after major structural fixes). Fix localized findings directly on the main thread without re-delegating for `SIGN-OFF` ceremony—never enter multi-round `R1..RN` sign-off loops.
   - Choose review lenses by risk, framing briefs neutrally without main-thread changelogs or design rationales:
     - **Cold `gemini-4-neon` review**: audits root-cause depth, Occam's-razor simplicity, state unification, and removal of pseudo-gates or dead complexity.
     - **Targeted `gpt-6.3-astra` review** (or `gpt-6.2-sol` for lighter diffs): single-pass check for reproducible `P0`/`P1` logic, concurrency, boundary/resource, mathematical, and causality/leakage bugs backed by fast in-memory or `/tmp` probes (cleaned up before exit), written in direct declarative prose free of compliance disclaimers and repetitive hedging tails.
   - **Independent main-thread veto**: judge every finding against primary-path impact, uncertainty, and system simplicity. Adopt real bug fixes by strengthening core invariants; firmly **reject** reviewer suggestions that add low-confidence heuristic fallback branches, arbitrary threshold gates, contrived sub-tier splits, or speculative defensive code.

## Workspace & Tool Mechanics

1. Dispatch cross-model leaf tasks with `delegate_task`—always passing an explicit `title`, `role`, `target` (`providerInstanceId`, `model`, `options`), and `task`—and wait for T3's reactive wakeup on completion. Never poll running child tasks (`t3_thread_read`, `task_status`, `sleep`), including during autonomous `/goal` sessions. Whenever `delegate_task` is absent from active tool declarations (including after compaction), invoke the T3 ACP CLI fallback (`T3_ACP_MCP_NODE` / `T3_ACP_MCP_CALL` with `acp-mcp-call delegate_task ...`; schema at `<appDataDir>/mcp/t3-code/delegate_task.json`); if unavailable, report the block directly.
2. Keep `isolation: "shared"` write paths disjoint across parallel workers and scope worker checks to their owned files/tests, running full-repo checks on the main thread once workers finish. Account for two harness realities: `isolation: "worktree"` checks out the parent commit only (omitting uncommitted edits) and isolates only the current repository—not sibling repos or remote hosts; and `role: "review"` / `"design"` has no read-only sandbox under `full-access`, so always verify `git status`, workspace cleanliness, and lingering background processes after any worker completes.
3. Keep `.env*`, credentials, and secrets private and outside briefs and worker reads.

## Brief Templates

Read [references/brief-templates.md](references/brief-templates.md) before drafting delegation briefs for module implementation, open investigation/design, cold holistic audits, single-pass bug reviews, UI work, or parallel shards.
