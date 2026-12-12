# 术语表（中文化政策与推荐译名）

> 目的：技能正文整体中文化，机读契约与必要专业术语保留英文。
> 原则：**叙述用中文，契约用英文**——任何 agent 读得懂方法，机算与跨轮引用又对得上字段。
> 适用范围：两技能正本、catalog 镜像与部署副本，以及由模板生成的任务书与报告。

## 1 三档政策

| 档位 | 处理 | 判据 |
|---|---|---|
| A 保留英文 | 原样书写，不译、不改大小写 | 机读契约字面量：枚举值、状态码、字段名、文件名、ID 形态 |
| B 中文化 | 正文直接用中文 | 叙述性概念，译后不产生歧义 |
| C 双语并置 | 在该术语的**定义处**写「中文（English）」，其余位置单用中文或英文之一 | 专业术语，需要与国际文献对齐 |

落地纪律：
- 同一份文档内同一术语只选一种后文形态，不来回切换。
- A 档一律不译；B 档不残留英文；C 档每份文档只并置一次，位置是该术语被定义或被赋予判据的地方，不是它在文中最早被提及的地方；早于定义处的提及保持英文原样，不算违规。
- 复合术语可各自定义：例如「用户角色模型（persona）」与「用户模型卡（persona 卡）」是两个定义点，各自并置一次不视为重复。
- frontmatter 的 `description` 与 `routing` 不因术语批改动；需要改动时先跑路由回归。

## 1.1 大小写规范（形态即语义，不要一律大写）

| 形态 | 适用 | 示例 |
|---|---|---|
| 全大写加下划线 | 机读常量：执行模式、运行状态、报告状态、结论与闭合、GATE_BLOCKED 归因、执行偏离 | SINGLE_WRITER、PAUSED_AT_TURN、FINAL、OMITTED、EARLY_EXIT |
| 大写前缀加连字符或数字 | 对象 ID 与门禁、授权层编号 | AC-ID、S-ID、AUDIT-ID、RR-ID、RG1、L1 |
| 小写 snake_case | 字段名与 driver 取值 | current_judgment、resume_prompt、cleanup_debt、self_loop |
| 小写或连字符小写 | 文件名与普通术语 | execution-log、final-report.md、driver、handoff、persona |
| 首字母大写 | 方法、产品、标准专名 | Pairwise、Playwright、OpenCode |

- 全大写只用于机读常量；把普通术语写成 PERSONA、DRIVER、HANDOFF 会让它们看起来像状态码，属于误用。
- 既有字面量的大小写一律不改：字段名 snake_case、文件名小写、枚举值全大写都是机读锚点。
- 中文译名不涉及大小写；并置时英文部分按本表形态书写。

## 2 A 档：保留英文（禁译清单）
| 类别 | 字面量 |
|---|---|
| 执行模式 | SINGLE_WRITER、PARALLEL_UNATTENDED |
| 运行状态 | PREFLIGHT、RUNNING、WAITING、REPORTING、CLOSED、GLOBAL_NO_GO、BUDGET_EXHAUSTED、PAUSED_AT_TURN |
| 续跑驱动 | driver 的取值 self_loop、external_trigger、orchestrator；字段 resume_prompt、cadence、owner、fallback |
| 执行偏离 | EARLY_EXIT |
| 报告状态 | INTERIM、FINAL-WITH-GAPS、FINAL |
| 结论与闭合 | CONCLUSION_USABLE、RETEST_REQUIRED、UNCLOSED、GAPPED、COMPLETE |
| 授权层 | L1、L2、L3 |
| 验收对象 | AC-ID、REQ-ID、Case、Run、Cell、S-ID、G0、SBTM、TECH-OBS、AUDIT-ID、RR-ID |
| 入口标识 | `[UI]`、`[MACHINE]`、`[DOC]` |
| 载体形态 | `carrier_mode` 及取值 VISIBLE_WINDOW、HEADLESS |
| GATE_BLOCKED 归因 | UNREACHABLE、UNAUTHORIZED、OBSERVABILITY_BLOCKED、DEFERRED、BUDGET_EXHAUSTED、OMITTED |
| 门禁 | RG1 至 RG10 |
| 判定字段 | current_judgment、current_run_id、current_verdict、observed_at、evidence_ref、attribution_or_cause、supersedes_run_id、entry_and_fidelity、history_status、retest_reason、retest_outcome |
| 每回合收尾字段 | batch、state、next_action、resume、remaining_obligations、evidence_landed、cleanup_debt |
| 交接包字段 | batch_id、scope、frozen_criteria_ref、auth_snapshot、obligation_subset、evidence_dir、judgment_table、exit_condition、next_batch |
| 文件与目录 | execution-log、evidence/、defects.md、cleanup-list.md、backlog.md、rounds.md、tooling/ui-quirks.md、final-report.md、interim-report-<date>.md、coverage-audit-<date>.md、appendix/ |
| 状态图标 | ✅ ❌ ◐ ⏭️ ⏸️ ⛔ 👀 ❓ ⚠️ 🚫 📝 🔧 与任务书侧 ○ |
| 图标字典 status_code | PLANNED、PASS、FAIL、PARTIAL、SKIP_EVIDENCED、HOLD_DECISION、GATE_BLOCKED、PROHIBITED、WAITING、NEEDS_CLARIFICATION、REVISION_REQUIRED、NOTE、TECH_OBS；执行就绪 READY_TO_EXECUTE、PARTIAL_READY（另四值与状态码同名）；Run 与复测 SUPERSEDED、CURRENT、STILL_FAIL、NO_REPRO、INVALID、REVERIFY |

## 3 B 档：正文直接用中文

| 概念 | 统一用词 |
|---|---|
| task book | 任务书 |
| acceptance / UAT | 验收 / 模拟用户验收 |
| journey | 旅程 |
| entry | 入口 |
| evidence | 证据 |
| defect ledger | 缺陷台账 |
| coverage | 覆盖 |
| risk | 风险 |
| blocked | 阻塞 |
| cleanup | 清场 |
| batch | 批次 |
| checkpoint | 检查点 |
| retest / reverify | 复测 / 复验 |
| backlog | 跨轮待办 |
| round | 轮次 |
| closure | 闭合 |

状态码的中文状态名（中文句取词用；正文里的状态词仍写英文状态码）：

| 状态码 | 中文状态名 |
|---|---|
| PASS | 通过 |
| FAIL | 失败 |
| PARTIAL | 部分通过 |
| GATE_BLOCKED | 闸门阻塞 |
| HOLD_DECISION | 待裁定 |
| SKIP_EVIDENCED | 有证不适用 |
| PROHIBITED | 禁止执行 |
| WAITING | 等待收判 |
| NEEDS_CLARIFICATION | 待澄清 |
| REVISION_REQUIRED | 待修订 |
| NOTE | 备注 |
| TECH_OBS | 技术观察 |
| PLANNED | 已计划 |


## 4 C 档：定义处双语并置

| 英文 | 首现写法 | 后文推荐 | 说明 |
|---|---|---|---|
| persona | 用户角色模型（persona） | 用户模型 或 persona | **不得写成「角色」**：「角色」已用于业务角色与权限角色（角色别名、提权）；persona 含动机、知识、习惯、入口与起止状态 |
| persona 卡 | 用户模型卡（persona 卡） | 用户模型卡 | 独立复合术语，指 persona 的结构化卡片，与 persona 的定义点各自并置一次 |
| driver | 续跑驱动器（driver） | driver | 取值保留英文 |
| handoff | 交接包（handoff） | 交接包 | 字段名保留英文 |
| test basis | 测试依据（test basis） | 测试依据 | 四活源的唯一来源口径 |
| coverage profile | coverage profile | coverage profile | 涉及时不译 Cell/Case/Run |
| golden set | 黄金集（golden set） | 黄金集 | AI/LLM 判据资产 |
| Pairwise | 成对组合（Pairwise） | Pairwise | 组合抽样方法名 |
| single writer | 单写者 | 单写者 | 模式枚举仍写 SINGLE_WRITER |
| simulated user | 模拟用户 | 模拟用户 | 技能名保留英文 |
| UI | 人机界面（GUI/TUI/CLI） | 人机界面 | UI 只指界面形态；标识 `[UI]` 表示人类入口身份，不等于「API 也是界面」 |
| HUMAN_API | 人类 API 形态（HUMAN_API） | 人类 API | 人类技术用户的编程入口，不是界面；主证为调用方可见响应与最终业务结果 |
| MACHINE_API | 机器 API 形态（MACHINE_API） | 机器 API | 产品明确交付的机器调用方，身份 `[MACHINE]` |

## 5 常见误用

| 误用 | 正确 |
|---|---|
| 把 persona 译成「角色」，与权限角色混用 | 用户角色模型（persona），后文用户模型 |
| 把 PAUSED_AT_TURN、EARLY_EXIT 译成中文写进报告头 | 状态码原样保留，解释文字用中文 |
| 把 execution-log、cleanup_debt 中文化 | 文件名字段名原样保留 |
| 同一文档里「批次/batch」「交接/handoff」来回切换 | 定义处并置后只选一种 |
| 把「定义处并置」理解成「文中最早提及处并置」，为迁就位置来回搬术语 | 并置点在该术语被定义或赋予判据的位置，早于定义处的英文提及保持原样 |
| 把 persona、driver、handoff 写成 PERSONA、DRIVER、HANDOFF | 普通术语不全大写；全大写只用于机读常量，字段名保持 snake_case、文件名保持小写 |
| 为「全中文」改掉 frontmatter 的 description/routing | 本批不动；确需改动先跑路由回归 |

## 6 规程自造词

正文里的自造简称，释义以本表为准；首现处可加括注，不必每次重复。

| 简称 | 释义 |
|---|---|
| 上收 | 把原本可自主执行的动作（授权 L1）改成需要确认的项 |
| 窗口包 | 确属不可自助的外部资源依赖预案（如重启窗、未声明的账号、隔离栈、停机）；登记前必须先过自助化分级，执行期对操作者资源走异步请求加默认替代，WAITING 仅留给系统事件，不得原地等待操作者 |
| 递单 | 下轮建议递单：写给下一轮的建议条目，属外部关闭类待办，被承接为验收点或接收方在条目上回执后关闭 |
| 挂链 | GATE_BLOCKED 挂链：测试缺口类待办条目的一种承接方式，把条目挂到被阻塞的验收点上并保持 OPEN，阻塞解除后继续 |
| 裸杀 | 不走优雅停止、直接杀死进程 |
| 超阈值补数 | 造数量超过任务书声明上限时的补充造数，属授权 L2 |
| 通道三选一 | 入口不存在、入口不可用并附原因、入口未授权，三种结论取其一 |
| P/O/S/G | 计划操作控件数、已完成数、获接受 DEFERRED 数、其余计划缺口数，满足 P=O+S+G |
| 四条件动作 | 同时满足非生产测试环境、任务书声明范围内、可逆或可清场、只影响本轮对象四个条件的动作，默认归授权 L1 |
| 状态族 | 报告三态各自的文件族：INTERIM、FINAL-WITH-GAPS、FINAL；重签只在同一状态族内原地更新 |
| 核验锚 | 治理事件记为已解决时所附的核验依据，即该 N/A 理由的附件 |
| 全局支路 | 整轮停止时走的分支（如全局 NO_GO、预算真实耗尽、操作者显式停止）；进入后先把剩余 READY/WAITING 逐项转有归因 BLOCKED |
| 无 UI 面理由 | 说明某台账条目没有用户可见界面的理由，用于该条目无法挂到验收点时的显式 N/A |
| 场景八要素 | persona、动机、业务目标、入口、基本流、备选流、异常流、交接 |
| 十段式 | 已定性缺陷表的十列：编号、级别、类别、域、用户摘要、关联 AC、复现记录、影响、证据、技术诊断 |
