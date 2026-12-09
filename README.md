# t3-multi-model-orchestration

A first-principles **Agent Skill** for [T3 Code](https://github.com/pingdotgg/t3code) that uses a direct flagship Gemini main thread (**Gemini 4 Neon** or **Gemini 4 Carbon**) as **Tech Lead, Router, and Primary Maintainer** to coordinate specialized leaf models:

- **Main Thread (`gemini-4-neon` / `gemini-4-carbon`, direct flagship mode)**: full-context root-cause investigation, urgent incident fixes, cross-system scope & release pacing, direct targeted edits, diff cleanup, and final review decisions.
- **GPT-6.2-Astra / GPT-6.2-Sol (`codex`, default tier)**: complex stateful backend/systems modules within a fixed boundary, and detailed bug review backed by minimal isolated reproductions (selected by the main thread).
- **Claude Sonnet 5.5 / Opus 5.5 (`antigravity`)**: product UI/UX, visual hierarchy, and complete interactive flows built on clear API contracts.
- **Cold Gemini 4 Neon (`antigravity`)**: independent outside audit focused on root-cause clarity, simplicity, lower system complexity, and end-to-end correctness.
- **Gemini 4 Hydrogen (`antigravity`)**: high-throughput execution on independent parallel shards backed by deterministic validators.

## Design Philosophy

1. **Verified Facts & Single Source of Truth (`正见`)**: base every design, test, and review on verified code, protocol, and runtime facts; consolidate split state into a single source of truth so invariants hold by design.
2. **Independent Thinking & Simplification (`正思惟`)**: judge progress by root-cause clarity and lower system complexity—rebuilding cleanly at the right boundary when a deeper root cause is found, and rethinking the model whenever complexity starts growing through workarounds.
3. **Role Specialization & Contract-Level Delegation (`知人善任`)**: execute clear, targeted, or already-pinpointed fixes directly on the main thread; when delegating leaf tasks, freeze external contracts and invariants while leaving internal implementation and visual craft to the specialist model.
4. **Direct Maintenance & Independent Judgment**: inspect worker diffs directly on the main thread, remove unnecessary complexity, verify real behavior end to end, and evaluate every review finding independently against runtime reality.

## Orchestration Workflow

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

## Repository Structure

```text
.
├── SKILL.md                        # Core orchestration principles, routing table, version, and T3 Code mechanics
├── scripts/
│   └── check_update.py             # Read-only throttled update checker & opt-in updater (zero dependencies)
├── references/
│   └── brief-templates.md          # Role-specific delegation & review brief templates
├── README.md
└── LICENSE
```

## Installation

### Option 1: Install via `skills` CLI

```bash
npx skills add liuzhao1225/t3-multi-model-orchestration
```

### Option 2: Clone directly into your skills directory

Clone into your Antigravity / Gemini skills directory (or symlink from your workspace):

```bash
git clone https://github.com/liuzhao1225/t3-multi-model-orchestration.git \
  ~/.gemini/config/skills/t3-multi-model-orchestration
```

Then run T3 Code with a direct flagship Gemini model (`Gemini 4 Neon` or `Gemini 4 Carbon`) on the main thread and invoke `$t3-multi-model-orchestration` (or ask the agent to coordinate multi-model engineering, deep refactoring, parallel frontend/backend builds, or independent audits).

## Automatic Update Check

When activated, the skill runs `scripts/check_update.py` (read-only, cached for 24 hours, 3-second timeout, zero external dependencies):

- Automatically detects how the skill was installed (`git clone`, `npx skills`, LimHub, or standalone folder) and checks the matching upstream source.
- Never modifies files silently—when a newer version is found, the agent informs you and updates only after you confirm (`python3 scripts/check_update.py --apply`).
- Force an immediate check: `python3 scripts/check_update.py --force`
- Disable update checks: export `MULTI_MODEL_ORCHESTRATION_NO_UPDATE_CHECK=1`

---

## 中文简介

面向 **T3 Code** 的第一性原理多模型编排 Skill，以直连的旗舰 Gemini 主线程（`Gemini 4 Neon` / `Gemini 4 Carbon`）负责**分析、路由与核心维护**，按任务性质调度各专才模型：

- **主线程（`gemini-4-neon` / `gemini-4-carbon`）**：全局根因排查、紧急故障修复、跨系统范围与发布节奏控制、清晰或已定位改动直接实现、跨模型边界契约定义、Diff 整理与独立评审决策；
- **`gpt-6.2-astra` / `gpt-6.2-sol`（Codex 默认档，由主线程自主选用）**：在明确边界内实现复杂/有状态后端系统模块，以及带最小隔离复现脚本的并发、状态机、协议缺陷深度排查；
- **`claude-sonnet-5-5` / `claude-opus-5-5`（Antigravity）**：基于清晰接口契约实现前端交互与界面视觉；
- **冷启动 `gemini-4-neon`（Antigravity）**：从外部独立视角审查根因解决程度、设计简洁性、系统复杂度与端到端正确性；
- **`gemini-4-hydrogen`（Antigravity）**：配合确定性校验器执行大规模独立分片任务。

详细编排原则见 [`SKILL.md`](./SKILL.md)，各角色派工与审阅模板见 [`references/brief-templates.md`](./references/brief-templates.md)。Skill 激活时会通过 [`scripts/check_update.py`](./scripts/check_update.py) 自动执行轻量版本检测（24 小时本地缓存、3 秒超时、只读不静默覆盖），检测到新版本时提示用户确认后再更新；设置 `MULTI_MODEL_ORCHESTRATION_NO_UPDATE_CHECK=1` 可关闭检测。

## License

[MIT](./LICENSE)
