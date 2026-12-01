# t3-multi-model-orchestration

A first-principles **Agent Skill** for [T3 Code](https://github.com/pingdotgg/t3code) that turns a direct flagship Gemini main thread (**Gemini 4 Neon** or **Gemini 4 Carbon**) into a sovereign **Tech Lead, Router, and Chief Maintainer** orchestrating specialized leaf models:

- **Main Thread (`gemini-4-neon` / `gemini-4-carbon`, direct flagship mode)**: full-context root-cause inquiry, urgent stabilization, cross-system scope & release pacing, direct surgical edits, hands-on diff refinement, and sovereign review judgment.
- **GPT-6.2-Astra / GPT-6.2-Sol (`codex`, default tier)**: complex stateful backend/systems modules within a settled boundary, and microscopic bug-hunting backed by minimal isolated reproductions (selected by the main thread).
- **Claude Sonnet 5.5 / Opus 5.5 (`antigravity`)**: product UI/UX, visual hierarchy, and rich interactive flows behind clear API contracts.
- **Cold Gemini 4 Neon (`antigravity`)**: independent outside audit focused on root-cause clarity, honest simplicity, entropy reduction, and end-to-end correctness.
- **Gemini 4 Hydrogen (`antigravity`)**: high-throughput execution on independent parallel shards backed by deterministic validators.

## Design Philosophy

1. **Grounded Reality & Unified Truth (`正见`)**: anchor every design, test, and review in verified code, protocol, and runtime facts; collapse split state into a single source of truth so invariants hold by construction.
2. **Sovereign Thinking & "Aha!" Clarity (`正思惟`)**: judge progress by depth of insight and falling system entropy—gladly rebuilding cleanly at the right boundary when a deeper root cause emerges, and rethinking the model whenever complexity begins compounding around its own seams.
3. **Deliberate Routing (`知人善任`)**: execute clear, surgical, or full-context fixes directly on the main thread; delegate leaf tasks only where domain specialization or genuine parallelism adds leverage.
4. **Maintainer Craftsmanship & Independent Judgment**: inspect worker diffs directly on the main thread, refine to clean essence, prove real behavior end to end, and weigh every review finding independently against runtime reality.

## Orchestration Rhythm

```mermaid
flowchart TD
  Inquire["1. Inquire & Ground in Verified Reality"]
  Dispatch["2. Clear-Contract Dispatch (GPT / Claude / Hydrogen)"]
  Craft["3. Main-Thread Craftsmanship & Real Proof"]
  Review["4. Independent Review & Sovereign Judgment (Neon / GPT)"]
  Ship(["Ship"])

  Inquire -->|"Clear / surgical / full-context"| Craft
  Inquire -->|"Hard backend / UI craft / parallel shards"| Dispatch
  Dispatch --> Craft
  Craft -->|"Contained & verified"| Ship
  Craft -->|"Cross-cutting / concurrency / protocol risk"| Review
  Review -->|"Clean main-thread refinement"| Ship
  Review -->|"Deeper 'Aha!' root cause"| Inquire
```

## Repository Structure

```text
.
├── SKILL.md                        # Core orchestration principles, routing table, and T3 Code mechanics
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
  ~/.gemini/config/skills/multi-model-orchestration
```

Then run T3 Code with a direct flagship Gemini model (`Gemini 4 Neon` or `Gemini 4 Carbon`) on the main thread and invoke `$multi-model-orchestration` (or ask the agent to coordinate multi-model engineering, deep refactoring, parallel frontend/backend builds, or independent audits).

---

## 中文简介

面向 **T3 Code** 的第一性原理多模型编排 Skill，以直连的旗舰 Gemini 主线程（`Gemini 4 Neon` / `Gemini 4 Carbon`）作为**主脑、路由器与核心维护者**，按真实场景动态调度各专才模型：

- **主线程（`gemini-4-neon` / `gemini-4-carbon`）**：全局根因探明、紧急止血与跨系统范围/发布节奏掌控、清晰修改亲自操刀、Diff 精修与独立裁决；
- **`gpt-6.2-astra` / `gpt-6.2-sol`（Codex 默认档，由主线程自主选用）**：在锁死边界内攻坚重状态/复杂后端系统模块，以及带最小隔离复现脚本的并发、状态机、协议微观 Bug 深度排查；
- **`claude-sonnet-5-5` / `claude-opus-5-5`（Antigravity）**：在清晰契约之上雕琢前端交互与视觉质感；
- **冷启动 `gemini-4-neon`（Antigravity）**：跳出局部盲区，从第一性原理审视根因深度、代码纯粹度、系统降熵与正确性；
- **`gemini-4-hydrogen`（Antigravity）**：配合确定性校验器执行大规模独立分片任务。

详细编排原则见 [`SKILL.md`](./SKILL.md)，各角色派工与审阅模板见 [`references/brief-templates.md`](./references/brief-templates.md)。

## License

[MIT](./LICENSE)
