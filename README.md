# t3-multi-model-orchestration

A first-principles **Agent Skill** for [T3 Code](https://github.com/pingdotgg/t3code) that uses a direct flagship Gemini main thread (**Gemini 4 Neon** or **Gemini 4 Carbon**) as **Tech Lead, Router, and Primary Maintainer** to coordinate specialized leaf models:

- **Main Thread (`gemini-4-neon` / `gemini-4-carbon`, direct flagship mode)**: full-context root-cause investigation, urgent or scattered cross-file fixes, autonomous worktree track ownership, executive/product narrative & concrete case synthesis, post-worker cross-boundary facade teardown, integration audit, and final review veto.
- **GPT-6.3-Astra (`codex`, default tier; `gpt-6.2-sol` for lighter passes)**: strictly a leaf specialist for a single cohesive, stateful backend/systems/algorithm module within an external contract boundary, and single-pass bug, concurrency, or causality review backed by minimal isolated reproductions.
- **Claude Sonnet 5.5 / Opus 5.5 (`antigravity`)**: product UI/UX, visual hierarchy, and complete interactive flows built on clear API contracts.
- **Cold Gemini 4 Neon (`antigravity`)**: independent read-only outside audit focused on root-cause depth, Occam's-razor simplicity, transitional-shim/pseudo-gate pruning, and end-to-end correctness.
- **Gemini 4 Hydrogen (`antigravity`)**: high-throughput execution on independent parallel shards backed by deterministic validators.

## Design Philosophy

1. **Verified Facts, Single Source of Truth & Zero Magic Numbers (`正见`)**: base every design, test, and review on verified code, protocol, and runtime facts; consolidate split state into a single source of truth; favor continuous observables, scale-invariant formulations, or leak-free data calibration over hardcoded magic cutoffs and manual buckets.
2. **Independent Thinking, Occam's Razor & Architecture Stop-Loss (`正思惟`)**: judge progress by root-cause clarity and lower system complexity—stopping local patch stacking when two consecutive local tweaks hit a representation or architectural ceiling, and rebuilding cleanly at the right boundary.
3. **Anti-Goodhart: Real Guardrails vs. Pseudo-Gates**: preserve true guardrails (external boundary parsing, causality and ordering invariants, resource headroom, behavioral/numerical equivalence, fail-fast invariants, public contracts) while rejecting both forward Goodharting and reverse pedantic pseudo-gates (low-confidence heuristic veto/fallback branches, contrived multi-tier buckets, internal malformed-input type gymnastics inside already-trusted domains).
4. **Cohesive External-Contract Delegation & Anti-Involution Review Cap (`知人善任`)**: decide module ownership before reading into internal details—execute pinpointed or scattered multi-file fixes and cross-boundary shim removal directly on the main thread, delegate only single cohesive modules at external interfaces (`What` + `Boundary`) without compatibility-facade bloat, verify non-null dispatch targets via `tool_search` + `tool_call`, yield for reactive wakeup without status polling, and cap reviews to a single pass (hard max two) with independent main-thread veto instead of multi-round sign-off spirals.

## Orchestration Workflow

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

## Repository Structure

```text
.
├── SKILL.md                        # Core orchestration principles, routing table, version, and T3 Code mechanics
├── scripts/
│   └── check_update.py             # Read-only throttled update checker & opt-in updater (zero dependencies)
├── references/
│   └── brief-templates.md          # Role-specific delegation, investigation, and review brief templates
├── README.md
└── LICENSE
```

## Installation

### Option 1: Register a non-dotdir clone via `~/.gemini/config/skills.json` (Recommended for T3 Code + Antigravity)

Cloning into a standard workspace directory (such as `~/Code/t3-multi-model-orchestration`) and registering it in `~/.gemini/config/skills.json` ensures Antigravity's `read_file` can open `SKILL.md` and `references/brief-templates.md` from any project workspace without hitting hidden dot-directory protection boundaries:

```bash
git clone https://github.com/liuzhao1225/t3-multi-model-orchestration.git \
  ~/Code/t3-multi-model-orchestration
```

Add `~/Code` (with `include_only`) to `~/.gemini/config/skills.json`:

```json
{
  "entries": [
    {
      "path": "~/Code",
      "include_only": ["t3-multi-model-orchestration"]
    }
  ]
}
```

### Option 2: Install via `skills` CLI or direct clone

```bash
npx skills add liuzhao1225/t3-multi-model-orchestration
```

Then run T3 Code with a direct flagship Gemini model (`Gemini 4 Neon` or `Gemini 4 Carbon`) on the main thread and invoke `$t3-multi-model-orchestration`.

## Automatic Update Check

When activated, the skill runs `scripts/check_update.py` (read-only, cached for 24 hours, 3-second timeout, zero external dependencies):

- Automatically detects how the skill was installed (`git clone`, `npx skills`, LimHub, or standalone folder) and checks the matching upstream source.
- Never modifies files silently—when a newer version is found, the agent informs you and updates only after you confirm (`python3 scripts/check_update.py --apply`).
- Force an immediate check: `python3 scripts/check_update.py --force`
- Disable update checks: export `MULTI_MODEL_ORCHESTRATION_NO_UPDATE_CHECK=1`

---

## 中文简介

面向 **T3 Code** 的第一性原理多模型编排 Skill，以直连的旗舰 Gemini 主线程（`Gemini 4 Neon` / `Gemini 4 Carbon`）担任 **Tech Lead、路由决策者与主维护者**，按专长调度叶子模型并严守奥卡姆剃刀、反 Goodhart（区分真护栏与伪门禁）、零魔法数字、快慢分层验证漏斗与单一内聚契约边界委派：

- **主线程（`gemini-4-neon` / `gemini-4-carbon`）**：全局根因排查、紧急故障与零散跨文件局部修复、多工作树分轨主导、产品/汇报叙事与具体个案提炼、跨分区兼容门面去壳收口、合入四类通用盲区核查与评审独立否决权；
- **`gpt-6.3-astra`（Codex 默认档，轻量任务可选 `gpt-6.2-sol`）**：严格限定为叶子专才——在外部契约边界内独立承担**单一高内聚**后端/系统/算法模块的内部设计与实现，以及执行带最小复现反例的**单轮** Bug、并发与因果不变量审查（严禁拼凑半仓杂烩工单、任自治分轨主力或陷入多轮签收循环）；
- **`claude-sonnet-5-5` / `claude-opus-5-5`（Antigravity）**：基于清晰接口契约实现产品 UI/UX 与完整交互流；
- **冷启动 `gemini-4-neon`（Antigravity）**：独立只读冷审架构根因深度、奥卡姆剃刀简洁性、过渡兼容壳/伪门禁清理及端到端正确性；
- **`gemini-4-hydrogen`（Antigravity）**：配合确定性校验器执行大规模独立分片任务。

详细编排原则见 [`SKILL.md`](./SKILL.md)，各角色派工、独立取证与审阅模板见 [`references/brief-templates.md`](./references/brief-templates.md)。Skill 激活时会通过 [`scripts/check_update.py`](./scripts/check_update.py) 自动执行轻量版本检测（24 小时本地缓存、3 秒超时、只读不静默覆盖），检测到新版本时提示用户确认后再更新；设置 `MULTI_MODEL_ORCHESTRATION_NO_UPDATE_CHECK=1` 可关闭检测。

## License

[MIT](./LICENSE)
