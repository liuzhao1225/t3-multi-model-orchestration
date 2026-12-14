---
name: t3-multi-model-orchestration
version: 0.5.0 # Release version single source of truth; follow repo AGENTS.md before publishing
description: >-
  Coordinate a flagship Gemini main thread (Gemini 4 Neon or Carbon),
  GPT-6.3-Astra (Codex, default service tier, with GPT-6.2-Sol as lighter
  option), Claude Sonnet 5.5 / Opus 5.5 (via antigravity), and Gemini 4 Hydrogen
  in T3 Code. Based on first-principles reasoning, Occam's razor, anti-Goodhart
  guardrails, zero magic numbers, tiered experiment funnels, and deliberate
  Tech-Lead routing—executing clear fixes and track leadership on the main
  thread, routing bounded backend/algorithm code modules and single-pass
  reproducible bug/leakage reviews to GPT (never multi-round sign-off loops or
  pseudo-gates), product UI/UX to Claude, holistic simplicity/pseudo-gate audits
  to cold Neon, and parallel shards to Hydrogen. Use for multi-model
  engineering, deep refactoring, algorithm iteration, architecture/bug reviews,
  or batch pipelines (多模型协作、第一性原理深度重构、算法分层消融、前后端并行开发、独立冷审).
---

# Multi-Model Orchestration

Run a direct flagship Gemini model (`gemini-4-neon` or `gemini-4-carbon`) on the main thread as **Tech Lead, Router, and Primary Maintainer**—keeping analysis, routing, narrative synthesis, and direct editing in one main-thread model rather than wrapping the main thread in `Orchestrator (*)` delegation modes. Keep every delegated task a single leaf step (main thread -> worker).

## Update Check

When activating this skill, run `python3 <skill_dir>/scripts/check_update.py` once (24h local cache, 3s timeout, read-only, never blocks; set `MULTI_MODEL_ORCHESTRATION_NO_UPDATE_CHECK=1` to disable). Proceed silently on `UP_TO_DATE`, `CHECK_SKIPPED`, or `CHECK_DISABLED`. Only when it prints `UPDATE_AVAILABLE`, briefly inform the user of the current/latest versions and ask whether to update—never run `--apply` or modify skill files without explicit user confirmation. Once confirmed, run `python3 <skill_dir>/scripts/check_update.py --apply` (or the reported `update_cmd`) and re-read `SKILL.md`.

## First Principles (The Right Way)

- **Verified facts, single source of truth & zero magic numbers (`正见`)**: base every design, test, and review on verified code, protocol, and runtime facts. Consolidate split state into a single source of truth so invariants hold by design. Outside inherent protocol, hardware, or pretrained-architecture constants, avoid hardcoded magic thresholds, arbitrary manual buckets, and guessed conversion weights—prefer raw continuous observables, scale-invariant quantities, or leak-free prefix calibration (empirical Bayes, quantile anchoring, cross-validation), exposing any genuine hyperparameter in one config source backed by single-factor ablation.
- **Independent thinking, Occam's razor & architecture stop-loss (`正思惟`)**: the main thread analyzes the root problem directly, chooses what to implement itself vs. delegate, edits code directly, and evaluates every review finding independently. Measure progress by **root-cause clarity and lower system complexity**: when deeper investigation uncovers a more fundamental root cause—or when two consecutive local single-axis tweaks yield marginal gains and expose a representation or architectural ceiling—stop stacking local patches and rebuild cleanly at the right boundary.
- **Anti-Goodhart: real guardrails vs. pseudo-gates**: preserve genuine guardrails (temporal causality and leak-free splits, physical RAM/VRAM/tmpfs headroom, bit-exact `0.0 ULP` parity where required, honest fail-fast error semantics, and frozen external contracts) while rejecting both forward Goodharting (relaxing assertions, post-hoc result flag backfilling, silent fallbacks) and reverse pedantic Goodharting (elevating auxiliary or counterfactual diagnostics into zero-standard-error hard veto/fallback branches, splitting clear domain outcomes into bureaucratic multi-tier buckets for arithmetic ceremony, or adding speculative filesystem gymnastics for hypothetical inputs).
- **Role specialization & strict boundaries (`知人善任`)**:
  - **Main thread (`gemini-4-neon` / `gemini-4-carbon`)**: full-context root-cause investigation, urgent incident fixes, autonomous worktree track leadership, executive/product narrative and concrete case synthesis, architecture and routing decisions, direct targeted edits, diff cleanup, and final review judgment.
  - **`gpt-6.3-astra` (`codex`, or `gpt-6.2-sol` when a lighter pass fits)**: strictly a **leaf specialist** for complex, stateful backend/systems/algorithm modules inside a fixed contract boundary, deterministic artifact/deck build scripts (with final copy de-slopped on the main thread), and **single-pass** deep bug, concurrency, or temporal-leakage review backed by minimal reproductions. Never use `gpt-6.3-astra` as an autonomous project/track owner, open-ended product/narrative lead, or multi-round sign-off gatekeeper.
  - **`claude-sonnet-5-5` / `claude-opus-5-5` (`antigravity`)**: product UI/UX, visual hierarchy, and complete interactive flows built on clear data/API contracts. Reserve backend/algorithm simplicity cold audits for cold `gemini-4-neon`.
  - **Cold `gemini-4-neon` (`antigravity`)**: independent outside audit of overall coherence, Occam's-razor simplicity, root-cause depth, pseudo-gate removal, and end-to-end correctness.
  - **`gemini-4-hydrogen` (`antigravity`)**: high-throughput execution on independent batch shards backed by deterministic validators.

## Models & Routing Reference

Call `orchestrator_capabilities` once per thread before the first `delegate_task` (pass `search` only if a desired model is absent from the short list). Resolve live `providerInstanceId`, model IDs, and options from its output—reusing `inheritedProviderInstanceId` whenever targeting the main thread's `driverKind` (e.g., `antigravity`) rather than hardcoding an instance name.

| Role | Target (`driverKind` / `model` / `options`) | Best suited for |
|---|---|---|
| Main-thread Tech Lead & cold holistic reviewer | `antigravity` / `gemini-4-neon` or `gemini-4-carbon` (`thought_level: "high"`, or `"xhigh"` on `gemini-4-neon` for complex architecture/concurrency) | Root-cause investigation, urgent incident fixes, autonomous track ownership, narrative/case synthesis, direct targeted edits, cold simplicity/pseudo-gate audits, and final review decisions |
| Bounded backend builder & single-pass bug/leakage reviewer | `codex` / `gpt-6.3-astra` (or `gpt-6.2-sol`; `reasoningEffort: "medium"` for focused bug review, `"high"` for complex concurrency/state-machine/protocol modules, `"xhigh"` for deep formal/algorithmic work; `serviceTier: "default"`) | Substantial, stateful backend/CLI/pipeline/algorithm modules inside a fixed boundary; single-pass bug, concurrency, and temporal-leakage review with minimal reproductions |
| Product UI and UX specialist | `antigravity` / `claude-sonnet-5-5` (or `claude-opus-5-5` for complex flagship UI; `thought_level: "high"`) | Layout, visual direction, typography, dashboards, and complete interactive states behind clear API contracts |
| Parallel shard worker | `antigravity` / `gemini-4-hydrogen` (`thought_level: "medium"` or `"high"`) | Independent data partitions, structured extraction, and lightweight read-only checks with deterministic validation |

Honor explicit model or effort preferences from the user. Keep `serviceTier: "default"` on Codex (`gpt-6.3-astra` / `gpt-6.2-sol`) unless requested otherwise, and treat live `orchestrator_capabilities` output as authoritative for available model IDs and options. If a target model or provider hits unavailability or account quota (`429` / quota exhausted), do not blindly spam sibling instances of the same provider that may share credential state—verify distinct live quota or report the block clearly before switching providers.

## Standard Engineering Workflow

```mermaid
flowchart TD
  Inquire["1. Verify Facts & Tiered Fast-to-Full Funnel"]
  Dispatch["2. Contract-Boundary Leaf Dispatch (GPT / Claude / Hydrogen)"]
  Maintain["3. Main-Thread Blind-Spot Audit & Live Verification"]
  Review["4. Single-Pass Review & Independent Veto (Neon / GPT)"]
  Ship(["Ship"])

  Inquire -->|"Clear / targeted / full-context"| Maintain
  Inquire -->|"Bounded complex module / UI / shards"| Dispatch
  Dispatch --> Maintain
  Maintain -->|"Contained & verified"| Ship
  Maintain -->|"Cross-cutting / concurrency / leakage risk"| Review
  Review -->|"Direct main-thread refinement"| Ship
  Review -->|"Architecture ceiling or deeper root cause"| Inquire
```

1. **Investigate facts and run tiered experiment funnels**:
   - Trace real data/control flow, state lifecycles, callers, and runtime behavior end to end until verified facts are separated from assumptions. Identify the simplest domain model and ownership boundaries that solve the root problem directly.
   - For algorithm and data-intensive work, enforce a **Tier-0 -> Tier-1 -> Tier-3 funnel**: **Tier-0** (second-level synthetic invariants and overfit sanity) -> **Tier-1** (high-fidelity fast subset single-factor ablations that preserve shared entity/exposure distributions, prioritized by primary-battlefield traffic × upside ROI rather than marginal edge slices) -> **Tier-3** (single full-scale confirmation run once architecture and hyperparameters settle). Never launch slow full-dataset runs blindly during exploratory iteration.

2. **Route by practical fit and brief strictly at the contract boundary**:
   - Execute clear, targeted, or already-pinpointed changes—urgent incident fixes, line-level refactors whose exact edits are known, cross-system scope convergence, release pacing, and executive/user-facing narrative polish—directly on the main thread.
   - Delegate with `role: "implementation"` when a bounded single-repo module carries genuine internal engineering scope—routing backend/systems/algorithm modules to `gpt-6.3-astra` (or `gpt-6.2-sol`), UI/UX implementation to `claude-sonnet-5-5` / `claude-opus-5-5`, and high-throughput shards to `gemini-4-hydrogen`.
   - **Zero prose-disguised pseudocode**: keep module briefs concise (typically 1,500–3,500 chars) and stop at the external contract boundary—owned paths, core problem, verified runtime facts, cross-boundary schemas/invariants, and verification command. Never spell out layer constructors (such as `` `nn.Sequential(...)` ``), private helper/attribute names, tensor axis choreography, or stream-of-consciousness scratch derivations via inline backticks; if exact lines are already decided, edit the files directly on the main thread. Workers stay inside the current workspace and keep existing tests outside their allowlist read-only so outdated assertions surface explicitly (`file:line`).

3. **Audit diffs against known blind spots, verify end to end, and keep the host clean**:
   - Inspect `git diff` and `git status -s` directly on the main thread. When integrating `gpt-6.3-astra` code, explicitly check four recurring blind spots:
     1. **Sentinel & padding collisions** (e.g., zero-padding index tensors when ID `0` is a real entity instead of `-1` plus an explicit mask);
     2. **Allocator & host-memory reality** (e.g., querying raw `cuda.mem_get_info` without accounting for framework caching pools, bypassing intermediate RAM caches on eviction, or subtracting fixed multi-GiB constants that starve 32 GiB hosts);
     3. **Cross-script persistence & `--resume` key parity** (share one constant between writer and reader rather than re-typed string literals);
     4. **Implementation-locked unit tests** (replace brittle checks on `sys.modules` import order, private fields, or arbitrary buffer byte sizes with behavioral contract tests).
   - Verify real behavior end to end, separating live entry-point verification (such as write-then-readback) from mocked or intercepted checks. Schedule heavy training and multi-GiB matrix sweeps on isolated remote GPUs whenever available; cap local concurrent RSS and terminate entire temporary process groups (including `multiprocessing.spawn` worker trees), worktrees, and staging files before finishing or switching routes.

4. **Run bounded independent reviews and exercise main-thread veto**:
   - **Cap review loops (1 pass default, hard max 2)**: run at most one targeted review pass per milestone (plus at most one verification pass after major structural fixes). Fix localized findings directly on the main thread without re-delegating for `SIGN-OFF` ceremony—never enter multi-round `R1..RN` sign-off loops.
   - Choose review lenses by risk, framing briefs neutrally without main-thread changelogs or design rationales:
     - **Cold `gemini-4-neon` review**: audits root-cause depth, Occam's-razor simplicity, state unification, and removal of pseudo-gates or dead complexity.
     - **Targeted `gpt-6.3-astra` review** (or `gpt-6.2-sol` for lighter diffs): single-pass check for reproducible `P0`/`P1` logic, concurrency, sentinel/allocator, mathematical, and temporal-leakage bugs backed by fast in-memory or `/tmp` probes (cleaned up before exit), written in direct declarative prose free of compliance affidavits and hedging tails.
   - **Independent main-thread veto**: judge every finding against primary-battlefield ROI, statistical uncertainty, and system simplicity. Adopt real bug and leakage fixes by strengthening core invariants; firmly **reject** reviewer suggestions that add zero-standard-error hard fallback branches, arbitrary threshold gates, bureaucratic multi-tier splits, or speculative defensive code.

## Workspace & Tool Mechanics

1. Dispatch cross-model leaf tasks with `delegate_task` and let T3 wake the main thread automatically on completion. Whenever `delegate_task` is absent from the active tool declarations (including after compaction), invoke the T3 ACP CLI fallback (`T3_ACP_MCP_NODE` / `T3_ACP_MCP_CALL` with `acp-mcp-call delegate_task ...`; schema at `<appDataDir>/mcp/t3-code/delegate_task.json`); if unavailable, report the block directly.
2. Keep `isolation: "shared"` write paths disjoint across parallel workers and scope worker checks to their owned files/tests, running full-repo checks on the main thread once workers finish. Account for two harness realities: `isolation: "worktree"` checks out the parent commit only (omitting uncommitted edits) and isolates only the current repository—not sibling repos or remote hosts; and `role: "review"` has no read-only sandbox under `full-access`, so always verify `git status`, workspace cleanliness, and lingering background processes after any worker or reviewer completes.
3. Keep `.env*`, credentials, and secrets private and outside briefs and worker reads.

## Brief Templates

Read [references/brief-templates.md](references/brief-templates.md) when preparing briefs for GPT backend modules, cold Neon holistic reviews, targeted GPT bug/leakage reviews, Claude UI work, or Hydrogen shards.
