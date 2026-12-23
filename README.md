# Agentic UAT

**UAT by AI agents — 驾驭 AI 执行体完成验收测试，人类只做裁判。**

[English](#english) | [中文](#中文)

---

## English

Agentic UAT is a two-skill methodology package for AI-agent-era user acceptance testing:

- **acceptance-contract-governance** (v1.16.3) turns an intent such as "test feature X thoroughly" into one sharp, self-contained, executable UAT task book whose body reserves 85% of its space for real persona journeys, concrete steps, field/filter/enum/header/response assertions, and machine-checkable criteria. It reads live PRD/design/contract/source text deeply into an independent `.tmp/` `REQ-ID` ledger first (preventing template-first grids, file-level shallow recon, and self-referential denominators), reports four-dimension granularity denominators transparently, runs bidirectional random sampling checks, folds entry evidence directly into the AC table (zero "ditto" omissions), runs 5 crisp pre-delivery checks, and embeds visible-window carrier priority, upfront wide-prerequisite clearance, no-interruption queue discipline (forbidding mid-run report edits), and five-dimension analytical testing.
- **simulated-user-acceptance** (v3.16.3) executes that frozen task book as real users from start to finish without external watchdogs or bureaucratic state machines, centered on two iron laws—**Never Interrupt** and **Think Multi-Dimensionally**: during execution it maintains only a minimal `.tmp/uat-queue.txt` and one-line appends to `execution-log.md` while strictly forbidding creating/patching any report file or summary totals until the queue hits zero (cutting off the mid-run sign-off reflex), falls back immediately to a local visible Playwright/CDP window if a built-in browser tool flickers, pierces false-green passes (verifying reload echo, defaults, operator, and task-book-declared downstream field parity), requires three-path proof before any `⛔ BLOCKED`, fans out across five testing dimensions, re-verifies failures before logging user-language defects, and, after every item is dispositioned, emits one final report (`FINAL` / `FINAL-WITH-GAPS`), verifies cleanup and handoff, and includes an explicit tested-scope boundary statement.

**What it is not**: this is not a framework for testing agent harnesses, and it is not a unit-test generator. It is a pure, portable methodology for letting AI agents perform thorough user acceptance testing while humans retain judgment.

### How the two skills work together

```text
Your intent             Generation-side governance        Execution-side UAT             Feedback
"Test XX thoroughly" →  acceptance-contract-governance  →  simulated-user-acceptance  →  Project knowledge
                        ├─ Live sources deep read (.tmp)    ├─ Real persona journeys       (B hypotheses,
                        ├─ Scenarios + AC-ID points         ├─ Visible-window UI proof      fixtures/playbooks,
                        ├─ Self-contained task book         ├─ Failure re-verification      new AC proposals,
                        └─ Quantified criteria & scope      └─ Single final report          next generation)
                        Generation ≠ Execution              Runtime = this task book + this run's evidence
```

The following division of labor has a single source in `references/skill-interface.md` inside the governance skill:

| Concern | Owner | What it means |
|---|---|---|
| Live-source deep read, AC-IDs, and coverage formulas | Governance | `coverage-metrics.md` is the only authority |
| Execution flow, failure re-verification, artifact tree, and final report | Execution | `artifact-conventions.md` is the only authority |
| Rules used during execution | Self-contained task book | Zero runtime external spec pointers; stricter host safety rules always win |
| Generation versus execution | Strictly separated | A task book is generated and reviewed first; generation and execution are never merged |

A typical flow is: state an intent such as "test module XX thoroughly" or "test the whole project in depth" → governance deep-reads live sources into `.tmp/` and produces a self-contained task book → any execution carrier picks up the book, clears wide prerequisites once, executes every reachable scenario and AC continuously through visible real entries, and emits one final report with evidence and cleanup verification.

### Coverage and execution discipline

- **Anti-self-referential requirement coverage**: governance extracts an independent `.tmp/` `REQ-ID` ledger across six specification units (filters/lists, entity fields, hierarchy/state operations, common headers/parameters, response structures, and business enum domains) before designing ACs, keeping `.tmp/` out of the task-book body while reporting four granularity denominators and bidirectional random sampling checks.
- **Risk-based combinations & 11-dimension depth**: D1 content/data verification leads every test plan, paired with D2–D11 failure-mode probing, boundary derivation, and on-demand Pairwise combinations (high-risk security/permission/irreversible rejections are never sampled away).
- **Single-finish-line execution**: no mid-run progress stops, no asking "should I continue", and no premature `final-report.md` sign-offs while executable items remain. Local hard blockers are logged with objective proof as `⛔ BLOCKED`, and execution immediately proceeds through all remaining scenarios until every queue item is dispositioned and summarized in one final report. Execution is strictly non-interruptible and defines no exit or waiting path: the next action follows immediately until queue disposition, final report, cleanup, and handoff are all complete. GUI/TUI-CLI/HUMAN_API/MACHINE evidence is reported separately, controls use stable control IDs, partially executed B-points never count as complete, key screenshots are read back as viewable assets, and every defect summary must be supported verbatim by raw evidence.

### Compatible execution carriers

Any agent harness providing task injection, filesystem access for artifacts, and a real UI/API execution channel (browser automation, desktop automation, or CLI/API) can execute a frozen task book directly without requiring these skills to be installed on the runner.

| Carrier | Carrier form | Status |
|---|---|---|
| OpenCode | Native skill discovery + interactive or headless CLI | ✅ Verified; the methodology's home carrier |
| Claude Code | Skills + CLI + browser/desktop automation | Architecture-compatible |
| Codex CLI / ChatGPT | Non-interactive or agent execution mode | Architecture-compatible |
| Gemini CLI | CLI agent execution | Architecture-compatible |
| Cursor / Copilot (VS Code) | Agent mode | Architecture-compatible |
| OpenClaw / WorkBuddy / Hermes Agent | Host agents with CLI or gateway entry | Architecture-compatible |

### Design tenets

- **Testing craft over bureaucracy**: 85% of the task book and methodology focuses on real user goals, concrete steps, visual verification, and finding real product defects—never drowning the runner in administrative state machines.
- **Human-first judgment**: human GUI/TUI/CLI interfaces and `HUMAN_API` workflows stay under `[UI]`; `[MACHINE]` is reserved for genuine machine/external-system callers with their own credentials and public contracts; internal APIs remain auxiliary.
- **Visible-window priority & GUI fidelity**: prefer visible headed browser windows and foreground desktop windows in graphical environments; require real input events, post-action observable changes, and judge-in-the-loop screenshots; never substitute API calls or batch-script exit codes for UI passes.
- **Bounded interaction control**: fresh perception → authoritative verification → 2-attempt no-progress escalation (re-observe → change path → minimal-scope `⛔ BLOCKED` and continue) prevents blind retries and stalls.
- **Re-verify before blaming**: before logging `❌ FAIL`, re-check with alternate samples/states and align against specs (conflicting specs become `⏸️ HOLD`); separate `TECH-OBS` from user-language defects.
- **Carrier neutrality & standards alignment**: pure portable markdown methodology aligned with ISO/IEC/IEEE 29119-3 and 29148, with zero external plugin or watchdog dependencies.

### Install

Choose one of three equivalent installation routes.

**Route A — HTTP catalog (native, zero copy)**

Add the catalog URL to `opencode.json(c)`. This release is pinned to `v1.2.0`:

```jsonc
{
  "$schema": "https://opencode.ai/config.json",
  "skills": ["https://cdn.jsdelivr.net/gh/linjz3376/agentic-uat@v1.2.0/catalog/"]
}
```

**Route B — npm**

Windows Command Prompt:

```bat
npm i -g @linjz/agentic-uat@1.2.0
xcopy /E /I "%APPDATA%\npm\node_modules\@linjz\agentic-uat\skills\*" "%USERPROFILE%\.config\opencode\skills\"
```

macOS / Linux:

```sh
npm i -g @linjz/agentic-uat@1.2.0
mkdir -p ~/.config/opencode/skills
cp -R "$(npm root -g)/@linjz/agentic-uat/skills/." ~/.config/opencode/skills/
```

**Route C — git**

```sh
git clone --branch v1.2.0 --depth 1 https://github.com/linjz3376/agentic-uat
# Add this to opencode.json(c):
# "skills": ["/absolute/path/to/agentic-uat/skills"]
```

After installation, an intent such as "test module XX thoroughly" routes to the governance skill for task-book generation; executing that book routes to the execution skill.

### Repository layout and versions

```text
skills/   The two portable skills in directory form
catalog/  HTTP catalog for Route A: index.json plus the files for each skill
README.md Complete English and Chinese documentation
LICENSE   MIT license
```

- Bundle package version: **1.2.0**
- acceptance-contract-governance: **1.16.3** ([changelog](skills/acceptance-contract-governance/references/changelog.md))
- simulated-user-acceptance: **3.16.3** ([changelog](skills/simulated-user-acceptance/references/changelog.md))

The package semver tracks the bundle. Each skill maintains its own version history in its changelog.

### License

MIT © linjz. See [LICENSE](LICENSE).

---

## 中文

Agentic UAT 是面向 AI 智能体时代的用户验收测试双技能方法学包：

- **acceptance-contract-governance**（v1.16.3）把「重点测 XX」转换为一份锋利、自包含、85% 篇幅聚焦业务主菜的 UAT 任务书：先打开 PRD/设计/契约/源码正文抽取独立的 `.tmp/` 原子条款底稿（`REQ-ID`，覆盖筛选列表、实体字段、层次操作、契约公共头与参数、响应结构、枚举值域六类规格单元），再由底稿派生真实用户场景、可执行步骤与量化判据（彻底防模板先行、文件层浅侦察与自证分母）；透明报出颗粒度四维独立分母并做双向随机抽样反查，把入口形态与可达实证直接写进 AC 主表 1 列（零「其余同构」省略），以 5 项直白交付自检把关，并内联可见窗口优先、开局一次清障、「不可中断」线性队列与「多维思考」执行纪律。
- **simulated-user-acceptance**（v3.16.3）以纯方法、零外挂依赖的方式代入真实用户角色把任务书一口气测到底，紧扣**「不可中断」**与**「多维思考」**两条最高铁律：执行期只维护极简队列 `.tmp/uat-queue.txt` 与 `execution-log.md` 单行追加，队列清零前严禁建/改任何报告文件或对平总计数（从根上斩断中途改报告诱发停手反射）；主浏览器工具闪断立刻切本机 Playwright/CDP 有头可见窗口；坚持穿透假绿（追验回显、默认值、操作人与任务书声明的下游逐字段一致）、三路径破假阻塞（禁一次观察记 `⛔`）、横向五面发散与失败推敲复核，队列与逐条落判依据闭合后一次性出最终报告（`FINAL` / `FINAL-WITH-GAPS`），完成清场回读与收口交接，并固定声明「结论仅在已实际执行并留证的范围内成立」。

**不是什么**：不是用于搭建测试智能体的框架，也不是单元测试生成器；它是纯方法、零外挂依赖、让 AI 执行体踏实做透用户验收测试并由人类保留裁判权的方法学。

### 两技能如何协作

```text
你说出意图             生成侧治理                        执行侧验收                    闭环回灌
「重点测 XX」  →      acceptance-contract-governance → simulated-user-acceptance → 项目侧知识
                     ├─ 活源正文深读（.tmp 底稿）        ├─ 用户角色真实连续旅程       （B 表变异假设、
                     ├─ 场景建模 + AC-ID 验收点          ├─ 可见窗口 UI 主证            fixtures/playbooks、
                     ├─ 自包含任务书（85% 业务）         ├─ 失败复核与用户语言缺陷       新验收点建议、
                     └─ 量化判据与清晰范围               └─ 执行到底一次性终报          下一轮生成）
                     生成任务 ≠ 执行任务                     执行期只看本轮任务书+本轮实测
```

以下分工以治理技能内 `references/skill-interface.md` 为单源：

| 关注点 | 归属 | 含义 |
|---|---|---|
| 活源深读、AC-ID、覆盖公式 | 生成侧治理 | `coverage-metrics.md` 是唯一权威 |
| 交互控制流、失败复核、产物树与终报 | 执行侧验收 | `artifact-conventions.md` 是唯一权威 |
| 执行期使用的规范 | 自包含任务书 | 零运行时外部规范指针；宿主更严安全红线始终优先 |
| 生成任务与执行任务 | 严格分离 | 任务书先生成并经评审再执行；生成与执行不合并为一步 |

典型流程：你说「重点测 XX 模块」或「全项目深度测一遍」→ 治理技能深读活源正文到 `.tmp/` 并产出自包含任务书 → 任意执行体拿书开局一次清障，以可见窗口真实入口连续测完所有可执行场景与 AC，最后一次性落最终报告并清场验证。

### 覆盖与执行纪律

- **反自证需求覆盖**：生成 AC 前先打开活源正文抽齐六类规格单元写入 `.tmp/` 独立 `REQ-ID` 底稿（不塞进任务书正文吃篇幅），透明报出颗粒度四维独立分母并完成双向随机抽样反查，确保需求四桶「纯未覆盖=0」真实可核。
- **风险组合与十一维深度**：D1 内容与数据对比永远先行，配合 D2–D11 失效模式事前加钻、边界值派生与按需 Pairwise（高风险越权/安全/不可逆拒绝组合绝不抽样跳过）。
- **不可中断（唯一结束条件）**：队列逐项落判、证据要件齐全、终报落盘、清场回读与收口交接完成之前，任务没有结束——绝不中途发阶段总结、绝不请示「要不要继续」、队列清零前绝不碰 `final-report.md`；局部客观阻塞留铁证记 `⛔ BLOCKED` 后立刻接着测其余项。执行不可中断、严禁退出，不设退出或等待口径，动作直连直至队列、终报、清场与收口全部完成。GUI/TUI-CLI/HUMAN_API/MACHINE 分组报主证覆盖，控件按 control_id 对账，B 点部分执行不计完成，关键截图以图片资产读回查看，缺陷摘要逐句回链原始证据。

### 兼容执行载体

任何支持任务输入、文件系统产物读写与真实 UI/API 驱动通道（浏览器、桌面或 CLI/API）的 AI 执行体，都可直接拿自包含任务书开测，无需安装特定外挂或调度插件。

| 载体 | 形态 | 状态 |
|---|---|---|
| OpenCode | 原生技能发现 + 交互或无头 CLI | ✅ 已实证，方法学的原生载体 |
| Claude Code | Skills + CLI + 浏览器/桌面驱动 | 架构兼容 |
| Codex CLI / ChatGPT | 非交互或智能体执行模式 | 架构兼容 |
| Gemini CLI | CLI 智能体执行 | 架构兼容 |
| Cursor / Copilot（VS Code） | Agent 模式 | 架构兼容 |
| OpenClaw / WorkBuddy / Hermes Agent | 带 CLI 或 gateway 入口的宿主 agent | 架构兼容 |

### 设计原则

- **测试手艺高于官僚制度**：85% 篇幅聚焦真实业务目标、具体步骤、视觉核对与真实缺陷挖掘，不让繁杂状态机与半途退场手册切碎测试心流。
- **人类判断优先**：人类 GUI/TUI/CLI 界面与 `HUMAN_API` 始终归 `[UI]`；`[MACHINE]` 仅限产品明确交付的机器调用方；内部接口只作辅证。
- **可见窗口优先与 GUI 拟真**：有图形显示环境优先有头可见浏览器与前景桌面窗口，坚持真实输入事件、操作后验证变化与视觉判断在环，严禁接口代 UI 或批脚本退出码代判。
- **有界交互控制流**：新鲜感知 → 权威求证 → 两次无进展升级（换层→换路径→最小作用域 `⛔ BLOCKED` 并继续下一项），既不盲目死磕也不半途停摆。
- **失败复核再定性**：判 `❌ FAIL` 前先换样本/状态复核并核对三方规范（冲突判 `⏸️ HOLD`），把 `TECH-OBS` 与用户语言缺陷分离。
- **纯方法可移植与标准对齐**：零外挂依赖，对齐 ISO/IEC/IEEE 29119-3 与 29148。

### 安装

以下三种方式等价，任选其一。

**方式 A：HTTP catalog（原生零拷贝）**

在 `opencode.json(c)` 中加入 catalog 地址。本发布固定为 `v1.2.0`：

```jsonc
{
  "$schema": "https://opencode.ai/config.json",
  "skills": ["https://cdn.jsdelivr.net/gh/linjz3376/agentic-uat@v1.2.0/catalog/"]
}
```

**方式 B：npm**

Windows 命令提示符：

```bat
npm i -g @linjz/agentic-uat@1.2.0
xcopy /E /I "%APPDATA%\npm\node_modules\@linjz\agentic-uat\skills\*" "%USERPROFILE%\.config\opencode\skills\"
```

macOS / Linux：

```sh
npm i -g @linjz/agentic-uat@1.2.0
mkdir -p ~/.config/opencode/skills
cp -R "$(npm root -g)/@linjz/agentic-uat/skills/." ~/.config/opencode/skills/
```

**方式 C：git**

```sh
git clone --branch v1.2.0 --depth 1 https://github.com/linjz3376/agentic-uat
# 在 opencode.json(c) 中加入：
# "skills": ["/absolute/path/to/agentic-uat/skills"]
```

安装后，「重点测 XX 模块」会路由到治理技能生成任务书；执行该任务书会路由到执行技能。

### 仓库结构与版本

```text
skills/   两个可移植技能的目录形态
catalog/  方式 A 的 HTTP catalog：index.json 与各技能文件
README.md 可独立阅读的中英文完整文档
LICENSE   MIT 许可证
```

- 整包版本：**1.2.0**
- acceptance-contract-governance：**1.16.3**（[变更记录](skills/acceptance-contract-governance/references/changelog.md)）
- simulated-user-acceptance：**3.16.3**（[变更记录](skills/simulated-user-acceptance/references/changelog.md)）

整包按语义化版本（semver）演进，两个技能分别在各自变更记录中维护独立版本历史。

### 许可

MIT © linjz，详见 [LICENSE](LICENSE)。
