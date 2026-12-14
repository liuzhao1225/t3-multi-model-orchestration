# t3-multi-model-orchestration

A first-principles **Agent Skill** for [T3 Code](https://github.com/pingdotgg/t3code) that uses a direct flagship Gemini main thread (**Gemini 4 Neon** or **Gemini 4 Carbon**) as **Tech Lead, Router, and Primary Maintainer** to coordinate specialized leaf models:

- **Main Thread (`gemini-4-neon` / `gemini-4-carbon`, direct flagship mode)**: full-context root-cause investigation, urgent incident fixes, autonomous worktree track ownership, executive/product narrative & concrete case synthesis, direct targeted edits, diff cleanup, and final review judgment.
- **GPT-6.3-Astra (`codex`, default tier; `gpt-6.2-sol` for lighter passes)**: strictly a leaf specialist for complex stateful backend/systems/algorithm modules within a fixed contract boundary, and single-pass bug, concurrency, or temporal-leakage review backed by minimal isolated reproductions.
- **Claude Sonnet 5.5 / Opus 5.5 (`antigravity`)**: product UI/UX, visual hierarchy, and complete interactive flows built on clear API contracts.
- **Cold Gemini 4 Neon (`antigravity`)**: independent outside audit focused on root-cause depth, Occam's-razor simplicity, pseudo-gate pruning, and end-to-end correctness.
- **Gemini 4 Hydrogen (`antigravity`)**: high-throughput execution on independent parallel shards backed by deterministic validators.

## Design Philosophy

1. **Verified Facts, Single Source of Truth & Zero Magic Numbers (`正见`)**: base every design, test, and review on verified code, protocol, and runtime facts; consolidate split state into a single source of truth; favor continuous observables, scale-invariant formulations, or leak-free prefix calibration over hardcoded magic cutoffs and manual buckets.
2. **Independent Thinking, Occam's Razor & Architecture Stop-Loss (`正思惟`)**: judge progress by root-cause clarity and lower system complexity—stopping local patch stacking when two consecutive single-axis tweaks hit a representation or architectural ceiling, and rebuilding cleanly at the right boundary.
3. **Anti-Goodhart: Real Guardrails vs. Pseudo-Gates**: preserve true guardrails (temporal causality, physical memory headroom, `0.0 ULP` numerical parity, fail-fast invariants, frozen contracts) while rejecting both forward Goodharting and reverse pedantic pseudo-gates (zero-standard-error hard veto/fallback branches, bureaucratic sub-tier splits, speculative filesystem gymnastics).
4. **Contract-Boundary Delegation & Bounded Single-Pass Reviews (`知人善任`)**: execute clear or localized fixes directly on the main thread; brief leaf workers strictly at external contracts without inline pseudocode; audit worker diffs for sentinel, allocator, save/resume-key, and brittle-test blind spots; cap reviews to a single pass (hard max two) with independent main-thread veto instead of unbounded sign-off loops.

## Orchestration Workflow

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

面向 **T3 Code** 的第一性原理多模型编排 Skill，以直连的旗舰 Gemini 主线程（`Gemini 4 Neon` / `Gemini 4 Carbon`）担任 **Tech Lead、路由决策者与主维护者**，按专长调度叶子模型并严守奥卡姆剃刀、反 Goodhart（区分真护栏与伪门禁）、零魔法数字与快慢分层实验漏斗：

- **主线程（`gemini-4-neon` / `gemini-4-carbon`）**：全局根因排查、紧急故障修复、多工作树分轨主导、产品/汇报叙事与具体个案提炼、已定位改动直接落盘、合入盲区核查与评审独立否决权；
- **`gpt-6.3-astra`（Codex 默认档，轻量任务可选 `gpt-6.2-sol`）**：严格限定为叶子专才——在固定契约边界内实现复杂后端/系统/算法模块，以及执行带最小复现探针的**单轮** Bug、并发与数据时间穿越红队审查（严禁任自治分轨主力或陷入多轮连续 `SIGN-OFF` 签收循环）；
- **`claude-sonnet-5-5` / `claude-opus-5-5`（Antigravity）**：基于清晰接口契约实现产品 UI/UX 与完整交互流；
- **冷启动 `gemini-4-neon`（Antigravity）**：独立冷审架构根因深度、奥卡姆剃刀简洁性、伪门禁与冗余分支清理及端到端正确性；
- **`gemini-4-hydrogen`（Antigravity）**：配合确定性校验器执行大规模独立分片任务。

详细编排原则见 [`SKILL.md`](./SKILL.md)，各角色派工与审阅模板见 [`references/brief-templates.md`](./references/brief-templates.md)。Skill 激活时会通过 [`scripts/check_update.py`](./scripts/check_update.py) 自动执行轻量版本检测（24 小时本地缓存、3 秒超时、只读不静默覆盖），检测到新版本时提示用户确认后再更新；设置 `MULTI_MODEL_ORCHESTRATION_NO_UPDATE_CHECK=1` 可关闭检测。

## License

[MIT](./LICENSE)
