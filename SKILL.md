---
name: t3-multi-model-orchestration
version: 0.4.1 # Release version single source of truth; follow repo AGENTS.md before publishing
description: >-
  Coordinate a flagship Gemini main thread (Gemini 4 Neon or Carbon),
  GPT-6.3-Astra (Codex, default service tier, with GPT-6.2-Sol as lighter
  option), Claude Sonnet 5.5 / Opus 5.5 (via antigravity), and Gemini 4 Hydrogen
  in T3 Code. Based on first-principles reasoning, deliberate Tech-Lead routing,
  direct code maintenance, and independent judgment—executing clear fixes
  directly on the main thread, routing bounded complex backend modules and
  detailed bug review to GPT, product UI/UX implementation to Claude, holistic
  simplicity/correctness audits to cold Neon, and parallel shards to Hydrogen.
  Use for multi-model engineering, deep refactoring, parallel frontend and
  backend builds, architecture/bug reviews, or batch pipelines
  (多模型协作、第一性原理深度重构、前后端并行开发、独立审计、大规模并行处理).
---

# Multi-Model Orchestration

Run a direct flagship Gemini model (`gemini-4-neon` or `gemini-4-carbon`) on the main thread as **Tech Lead, Router, and Primary Maintainer**—keeping analysis, routing, and direct editing in one main-thread model rather than wrapping the main thread in `Orchestrator (*)` delegation modes. Keep every delegated task a single leaf step (main thread -> worker).

## Update Check

When activating this skill, run `python3 <skill_dir>/scripts/check_update.py` once (24h local cache, 3s timeout, read-only, never blocks; set `MULTI_MODEL_ORCHESTRATION_NO_UPDATE_CHECK=1` to disable). Proceed silently on `UP_TO_DATE`, `CHECK_SKIPPED`, or `CHECK_DISABLED`. Only when it prints `UPDATE_AVAILABLE`, briefly inform the user of the current/latest versions and ask whether to update—never run `--apply` or modify skill files without explicit user confirmation. Once confirmed, run `python3 <skill_dir>/scripts/check_update.py --apply` (or the reported `update_cmd`) and re-read `SKILL.md`.

## First Principles (The Right Way)

- **Verified facts & single source of truth (`正见`)**: base every design, test, and review on verified code, protocol, and runtime facts. Identify the right ownership boundary so split state consolidates into a single source of truth, invariants hold by design, errors surface explicitly, and every concept and line in the diff is necessary.
- **Independent thinking & simplification (`正思惟`)**: the main thread analyzes the root problem directly, chooses what to implement itself vs. delegate, edits code directly, and evaluates every review finding independently. Measure progress by **root-cause clarity and lower system complexity**: when deeper investigation uncovers a more fundamental root cause, replace earlier drafts cleanly at the right boundary; when an approach starts adding auxiliary state or workarounds for its own flaws, stop and rethink the underlying model.
- **Role specialization (`知人善任`)**: route work based on each model's practical strengths:
  - **Main thread (`gemini-4-neon` / `gemini-4-carbon`)**: full-context root-cause investigation, urgent incident fixes, cross-system scope and release pacing, architecture and routing decisions, direct targeted edits, diff cleanup, and final review judgment.
  - **`gpt-6.3-astra` (`codex`, or `gpt-6.2-sol` when a lighter pass fits)**: complex, stateful backend/systems modules within a clearly bounded scope, and detailed bug review backed by minimal isolated reproductions.
  - **`claude-sonnet-5-5` / `claude-opus-5-5` (`antigravity`)**: product UI/UX, visual hierarchy, and complete interactive flows built on clear data/API contracts.
  - **Cold `gemini-4-neon` (`antigravity`)**: independent outside audit of overall coherence, simplicity, root-cause depth, and end-to-end correctness.
  - **`gemini-4-hydrogen` (`antigravity`)**: high-throughput execution on independent batch shards backed by deterministic validators.

## Models & Routing Reference

Call `orchestrator_capabilities` once per thread before the first `delegate_task` (pass `search` only if a desired model is absent from the short list). Resolve live `providerInstanceId`, model IDs, and options from its output—reusing `inheritedProviderInstanceId` whenever targeting the main thread's `driverKind` (e.g., `antigravity`) rather than hardcoding an instance name.

| Role | Target (`driverKind` / `model` / `options`) | Best suited for |
|---|---|---|
| Main-thread Tech Lead & cold holistic reviewer | `antigravity` / `gemini-4-neon` or `gemini-4-carbon` (`thought_level: "high"`, or `"xhigh"` on `gemini-4-neon` for complex architecture/concurrency) | Root-cause investigation, urgent incident fixes, scope/release pacing, direct targeted changes, diff cleanup, cold holistic/simplicity audits, and independent review decisions |
| Bounded backend builder & detailed bug reviewer | `codex` / `gpt-6.3-astra` (or `gpt-6.2-sol`; `reasoningEffort: "medium"` for focused bug review, `"high"` for complex concurrency/state-machine/protocol modules, `"xhigh"` for deep formal/algorithmic work; `serviceTier: "default"`) | Substantial, stateful backend/CLI/pipeline/algorithm modules inside a fixed boundary; detailed bug review with minimal reproductions |
| Product UI and UX specialist | `antigravity` / `claude-sonnet-5-5` (or `claude-opus-5-5` for complex flagship UI; `thought_level: "high"`) | Layout, visual direction, typography, dashboards, and complete interactive states behind clear API contracts |
| Parallel shard worker | `antigravity` / `gemini-4-hydrogen` (`thought_level: "medium"` or `"high"`) | Independent data partitions, structured extraction, and lightweight read-only checks with deterministic validation |

Honor explicit model or effort preferences from the user. Keep `serviceTier: "default"` on Codex (`gpt-6.3-astra` / `gpt-6.2-sol`) unless requested otherwise, and treat live `orchestrator_capabilities` output as authoritative for available model IDs and options. If a target model is unavailable, stop and report it clearly before switching providers.

## Standard Engineering Workflow

```mermaid
flowchart TD
  Inquire["1. Investigate & Verify Runtime Facts"]
  Dispatch["2. Clear-Contract Dispatch (GPT / Claude / Hydrogen)"]
  Maintain["3. Main-Thread Integration & Real Verification"]
  Review["4. Independent Review & Decision (Neon / GPT)"]
  Ship(["Ship"])

  Inquire -->|"Clear / targeted / full-context"| Maintain
  Inquire -->|"Complex backend / UI / parallel shards"| Dispatch
  Dispatch --> Maintain
  Maintain -->|"Contained & verified"| Ship
  Maintain -->|"Cross-cutting / concurrency / protocol risk"| Review
  Review -->|"Direct main-thread refinement"| Ship
  Review -->|"Deeper root cause found"| Inquire
```

1. **Investigate and verify facts**:
   - Trace real data/control flow, state lifecycles, callers, and external/runtime behavior end to end until verified facts are clearly separated from assumptions.
   - Identify the simplest domain model and ownership boundaries that resolve the root problem directly. Once a slice is earmarked for delegation, stop specifying at its external contract boundary.

2. **Route by practical fit and brief at the contract boundary**:
   - Execute clear, targeted, or already-pinpointed changes—including urgent incident fixes, line-level refactors whose exact edits are already known from investigation, cross-system scope convergence, release/rollout trade-offs, and simple proxy/glue fixes—directly on the main thread where full context and delivery pacing live. Whenever briefing a worker would mean spelling out known code edits line by line, edit the files directly on the main thread.
   - Delegate with `role: "implementation"` when a clearly bounded single-repo module carries genuine internal engineering scope—routing substantive backend/systems/algorithm modules to `gpt-6.3-astra` (or `gpt-6.2-sol`), UI/UX design and implementation to `claude-sonnet-5-5` / `claude-opus-5-5`, and high-throughput shards to `gemini-4-hydrogen`—so specialist workers carry real build work alongside independent audits.
   - Keep briefs focused on the contract boundary: state a clear `title`, owned file paths, the core problem, verified runtime/external facts, cross-boundary contracts and invariants (such as shared wire/storage schemas between parallel workers), and the verification command. Leave internal module decomposition, private helper signatures, local data structures and constants, query/control-flow details, and UI layout proportions or pixel styling to the specialist worker, asking them to report if any stated premise causes unnecessary complexity. Workers stay inside the current workspace (leaving sibling repos, remote pushes/PRs, deployments, and persistent background processes to the main thread) and keep existing tests outside their allowlist read-only so outdated assertions surface explicitly (`file:line`).

3. **Review diffs directly and verify end to end**:
   - Inspect `git diff` and `git status -s` directly on the main thread: ensure the code solves the general problem directly, keeps one clear source of truth, fails fast on broken internal invariants, and removes unnecessary code or concepts. Simplify or refine directly on the main thread whenever a direct edit makes the result cleaner.
   - Verify real behavior end to end—running relevant test suites, checking callers, exercising live entry points where applicable, and explicitly separating live verification (e.g., write-then-readback) from mocked or intercepted checks. Before finishing, keep the environment clean: reconcile branches properly and remove temporary processes, worktrees, or staging directories.

4. **Run independent reviews and decide from first principles**:
   - Choose review lenses based on risk:
     - **Cold `gemini-4-neon` review**: checks whether the design solves the root cause directly, unifies state with minimal complexity, and maintains end-to-end correctness.
     - **Targeted `gpt-6.3-astra` review** (or `gpt-6.2-sol` for lighter diffs): checks subtle logic, concurrency, lifecycle, mathematical/algorithmic, and protocol bugs backed by minimal isolated reproductions, separating blocking real defects (`P0`/`P1`) from non-blocking theoretical edge cases (`P2`). Authorize fast in-memory or `/tmp` probes (cleaned up before exit) so cheap empirical checks run all the way to concrete numbers or counterexamples, and require direct conclusions free of compliance affidavits and repetitive hedging disclaimers.
     - Frame review briefs neutrally around the user problem, scope, and verified runtime facts, omitting main-thread changelogs and design justifications so reviewers evaluate the diff independently.
   - Evaluate every finding independently on the main thread against **root-cause clarity, runtime truth, and scope boundaries**: adopt valid findings (including deeper root-cause redesigns), fix real bugs by strengthening or simplifying invariants, dismiss claims unsupported by real runtime behavior, and log unrelated pre-existing issues as separate follow-ups.

## Workspace & Tool Mechanics

1. Dispatch cross-model leaf tasks with `delegate_task` and let T3 wake the main thread automatically on completion. Whenever `delegate_task` is absent from the active tool declarations (including after compaction), invoke the T3 ACP CLI fallback (`T3_ACP_MCP_NODE` / `T3_ACP_MCP_CALL` with `acp-mcp-call delegate_task ...`; schema at `<appDataDir>/mcp/t3-code/delegate_task.json`); if unavailable, report the block directly.
2. Keep `isolation: "shared"` write paths disjoint across parallel workers and scope worker checks to their owned files/tests, running full-repo checks on the main thread once workers finish. Account for two harness realities: `isolation: "worktree"` checks out the parent commit only (omitting uncommitted edits) and isolates only the current repository—not sibling repos or remote hosts; and `role: "review"` has no read-only sandbox under `full-access`, so always verify `git status` and workspace cleanliness after any worker or reviewer completes.
3. Keep `.env*`, credentials, and secrets private and outside briefs and worker reads.

## Brief Templates

Read [references/brief-templates.md](references/brief-templates.md) when preparing briefs for GPT backend modules, cold Neon holistic reviews, targeted GPT bug reviews, Claude UI work, or Hydrogen shards.
