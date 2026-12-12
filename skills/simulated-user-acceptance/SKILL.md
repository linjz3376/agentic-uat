---
name: simulated-user-acceptance
description: "Use when 执行模拟用户验收（UAT）：代入用户角色模型（persona），从真实入口连续走完业务旅程，并按该入口可观察结果判定。人类 GUI/TUI/CLI 与 HUMAN_API 恒为 [UI]，MACHINE 仅用于真实机器/外部系统调用方，内部接口只作辅证。长链任务按场景分批（batch），任务书声明续跑驱动器（driver），持续推进义务与五种回合结束许可，EARLY_EXIT 与 PAUSED_AT_TURN 不得冒充收口，预算只触发检查点。覆盖任务书全义务对账、UI 主证归档、L1/L2/L3 覆盖、阻塞归因审计、复测回写与三态报告（INTERIM/FINAL-WITH-GAPS/FINAL）、轮次闭合状态。"
license: MIT
metadata:
  version: "3.14.2"
  author: "linjz"
  platforms: "linux, macos, windows"
  category: [qa, uat, execution]
  tags: [uat, simulated-user, e2e, acceptance, boundary, risk-based]
  routing:
    intents: [execute, verify, uat, explore]
    artifacts: [uat-task-book, test-report, evidence, defect-ledger]
    examples:
      - 执行这份 UAT 测试任务书并返回结果
      - 按任务书跑一遍，记录用户可见结果
      - 用 persona 走一遍业务流程，保留截图和证据
      - 验证不同角色的权限边界
      - 按 UAT 任务书复验已修缺陷并回写台账
      - 未触项归因与三态收官
      - execute this UAT task book and return results
      - walk the flow as a real user and keep screenshots
      - run the task book and report user-visible outcomes
      - resume the acceptance run from the checkpoint
    cues:
      - 模拟用户
      - 真实用户
      - persona
      - 端到端
      - 业务旅程
      - 按任务书执行
      - 执行任务书
      - 跑任务书
      - 返回执行结果
      - UAT
      - 验收
      - 浏览器
      - Playwright
      - 截图
      - 证据
      - 未触
      - 用户可见
      - 缺陷
      - execute the task book
      - execute this UAT task book
      - run the task book
      - run this task book
      - resume the acceptance
      - run the acceptance tests
      - UAT report
      - 跑一遍
      - 执行这份任务书
      - 复验
    negative_examples:
      # 生成/修订/治理路由归 acceptance-contract-governance——本技能只管执行
      - 生成一份测试任务书
      - 生成一份 UAT 任务书
      - 编写任务书
      - 修订任务书
      - 治理任务书
      - 验收契约体检
      - generate a UAT task book
      - generate a test task book
      - revise the task book
      - translate into English
      - translate the task book into English
      - 把任务书翻译成英文
      # 域外请求
      - 翻译成英文
---

# 模拟用户验收（拟人验收）

**唯一目标**：代入真实用户角色模型（persona），为达成业务目标，从产品真实入口连续走完旅程，并按该入口可观察结果判定。状态机、授权、账本与报告只服务于这一目标，不得成为吞噬注意力的第二套验收对象。

**五条硬红线**：
1. **真实执行，可见窗口优先**：人类 GUI/TUI 验收优先采用**可见窗口载体**（Web=有头可见浏览器窗口 + 独立 profile；桌面=交互登录会话前景窗口）；有图形显示环境严禁静默改用无头模式（仅无显示环境、物理不支持或操作者显式指定才可降级无头并记 `carrier_mode=HEADLESS` 与原因，桌面端无无头降级）。禁止批脚本退出码代判、接口代 UI 或静默降级。
2. **依书直推，B0 全清障硬关门**：严格履行任务书冻结范围，不得擅删步骤或因前序 FAIL 放弃后续独立场景。全部广域前置（影响 ≥20% AC 或整类入口：主账号、低权账号、契约测试主体、核心造数与告警通道、对账卡）必须在 B0 打通或取得不可达/未授权铁证才准进入 B1。
3. **物理级长链兜底（把「自觉」换成「闸门」）**：
   - **B0 强制物化外部续跑守护**：凡多批次或计划 AC >10，**B0 必须实际调用宿主定时/调度机制（如 `automation`）创建每 5–10 分钟巡检的续跑守护任务（带 `expires`）并将真实 `trigger_id` 写入 `execution-log.md` 才准进 B1**——即使任务书旧写 `driver=self_loop`，只要宿主具备定时能力也必须自动升级物化（仅宿主经实测物理无定时能力才记录原报错降级 `self_loop`）；轮次 `CLOSED` 时同回合删除守护。
   - **两阶段硬隔离与回复前停止闸（彻底焊死早退逃生口）**：运行期硬分为**阶段 A（`RUNNING` 纯执行取证期）**与**阶段 B（`JUDGING → REPORTING` 集中判定收口期）**。阶段 A 目标唯一——逐批清空全部 `READY`、判定同时刻落 1 行紧凑事实与原始证据/反证素材；每次准备向用户回复前必须先实算并输出 `STOP_GATE: DONE=x | READY=y | WAITING=z | BLOCKED=w`。**只要 `READY > 0` 且无四类真实硬停止，严禁进入 `JUDGING/REPORTING`、严禁创建或写入 `interim-report`/`final-report`、严禁输出收口回执与阶段总结**（违者记 `EARLY_EXIT` 且所签报告作废），立即执行下一批首个工具动作；仅当 `READY == 0` 或命中四类真实硬停止才解锁阶段 B 统一汇总判定与签发报告。
   - **小步批次（3–5 条 AC/批）与防上下文耗尽**：禁止 20 条塞成一大批（单场景 >5 条自动拆为子批 `S1-a/S1-b`）；宿主支持且未禁用子代理时按 3–5 条小批分包隔离上下文（父控总账），禁用子代理时由外部续跑守护分段跨回合自动接力至 `READY=0`。
4. **默认放权，禁止无故中断请示**：L1 先执行后记录，L2 异步请求不等待并走默认替代，L3 任何指令不授予。进入 RUNNING 后严禁以汇报进度、询问是否继续、请示是否先修缺陷或精简步骤为由中断执行；WAITING 只留给系统事件。
5. **推敲论证，诚实收口**：非 PASS 必须论证留证；判定同时刻落账；报告只读 `CURRENT` 当前判定，并明示「本轮结论仅在已测条款/字段/枚举范围内成立，未覆盖项不代表无缺陷」。

> 可移植铁律：本技能只写方法，不携带项目脚本与实例残留；无脚本环境手工对账留痕，不得虚构机算。

## 1 身份、入口与载体纪律

- **UAT 身份硬闸**：至少一条真实 persona 产品业务旅程有定性结论（动机→起点→连续步骤→交接→最终入口结果）；`[DOC]` 只出独立 `coverage-audit-<date>.md`，不进产品 AC、需求分子或 UAT 三态。
- **入口互斥与锁定**：
  - `[UI]`：人类 persona 的所有真实入口——人机界面（GUI/TUI/CLI）及产品交付给人类技术用户的日常 API（`HUMAN_API`，非界面）。主证分别为页面截图/DOM、终端读屏/输出、调用方可见请求响应+最终业务结果。`[UI]` 不授予在形态间切换通道的权利；任务书锁定入口标识与形态，执行期标错只记 `⚠️` 并冻结，不得换通道继续。
  - `[MACHINE]`：产品明确交付的机器/外部系统调用方（自有凭据 + 公开契约）；主证为契约响应、业务错误码、关键字段与状态副作用（纯只读不造副作用）。内部接口、DB、日志、源码永不是入口，只作辅证或 `TECH-OBS`。
- **GUI 保真与视觉在环**：主界面为 GUI 且可达时必用真实 GUI 事件。保真度排序：**真实输入事件 ＞ 公开 UI 驱动语义（同一渲染控件+驱动器公开 UI 语义+未调内部方法+五项等效证明）＞ DOM 合成事件（仅降级辅证）＞ 接口调用（GUI 下非 UI 主证）**。交互保真断言（焦点/逐键/键盘/悬停/拖拽/对话框）必用真实输入事件；执行者须亲自核对判定时刻截图的布局、遮挡与回显。
- **读取条件**：入口归属、保真分级、驱动选型与通道规程见 `references/gui-tui-cli.md`、`references/tool-selection.md`、`references/runbook.md`。

## 2 开局（B0）、授权与长链推进

- **B0 关门五件事**：①输出并落盘「开局授权对账卡」与输入冻结声明（含任务书 ID/判据哈希、环境构建、`carrier_mode`）；②核对任务书「未核实假设清单」，纳入对应场景首步点验；③冻结任务书全义务清单；④打通全部**广域前置**（主账号、低权账号、契约测试主体、造数与告警通道——能建就建，真建不了当场取客观阻塞铁证）；⑤计划 AC >10 或多批次时，**在宿主实际创建周期续跑守护任务（每 5–10 分钟触发）并登记真实 `trigger_id`**，五项齐才准进 B1。
- **三层授权与零中断**：
  - **L1（任务书自带）**：非生产测试环境（或生产纯只读）、声明范围内、可逆/可清场、仅影响本轮对象（含声明内第二账号/提权、可回滚远端配置、台账迁移、待办写入/关闭、报告重签与收口回执）→ 启动即生效，**先执行后记录、不请示**。
  - **L2（专项确认）**：影响共享环境或超范围但可逆（**优雅重启恒为 L2 且只认执行前授权**、超阈值补数、改写历史事实、未声明账号/配置、真实外部效果）→ 进入 RUNNING 前在对账卡一次列齐；已预授予/整档授予直接执行，其余**不等待**，立即走默认替代并异步请求（同因缺口 ≥3 条或 ≥10% AC 或最后阻塞发一次聚合请求）。
  - **L3（恒定禁止）**：secrets 明文、进程裸杀、生产副作用、发布部署、共享删除、目录外写、改代码/任务书/git、真实客户通知与交易 → **任何指令都不授予**。
  - 禁止「命令即签」「沉默即 GO」（仅约束 L2/L3）；L1 记 UNAUTHORIZED 属执行偏离，L2 未请求即记降 OMITTED；意识到自身误操作后 60 秒内禁执行中断类动作。细则见 `references/authorization-and-autonomy.md`。
- **执行模式与长链驱动**：默认 `SINGLE_WRITER`（含逻辑四态、批次表、续跑 driver、长窗收判、最小断点）；仅真实并行写者或外部接管选 `PARALLEL_UNATTENDED`（另带租约/CAS/fencing/分片接管）。单写者长窗原地 `RUNNING⇄WAITING` 续跑，不重生成任务书、不切并行。
- **批次节奏与五种合法回合结束**：按 **3 至 5 条 AC/批** 串行推进（单场景 >5 条自动拆子批 `S1-a/S1-b` 不破坏旅程连续性；禁 20 条塞成一大批）。**每批开局固定 2 步轻量仪式**：①1 秒检查会话有效（TTL 过期即刻重认证，属常规恢复不记偏离）；②清理残留弹窗/遮罩。首次踩到的前端交互怪癖 3 行写入本轮 `tooling/ui-quirks.md` 供后续批次复用。
  **两阶段硬隔离与回复前停止闸**：阶段 A（`RUNNING`）只管执行取证与紧凑落盘，绝不写报告或收口回执；每次准备向用户回复前，必须先读取 `coverage-table.md`/`execution-log.md` 实算并打印 `STOP_GATE: DONE=x | READY=y | WAITING=z | BLOCKED=w`。只要 `READY > 0` 且剩余项不全是系统事件 WAITING，**严禁进入 `JUDGING/REPORTING`、严禁创建 `interim-report`、严禁输出阶段总结回复**，回合仅允许五种结束，违者记 `EARLY_EXIT`（未补救前不得 CLOSED，违规早签报告作废，补救后可 CLOSED 但报告仍 INTERIM）：
  1. 全部批次退出或合法归因，进入 REPORTING/CLOSED；
  2. 剩余项全为系统事件 WAITING 且一次性收判已登记；
  3. 硬停止（L3 动作、安全 NO_GO、操作者显式停止、宿主真实成本上限；L3 或通道不可用仅全部剩余项均受影响时才可结束回合）；
  4. 宿主强制中断（写 `PAUSED_AT_TURN` 与自包含 `resume=`，与 3 同成立按 4 处理）；
  5. 调度续跑（外部 driver 已物化验证且下一回合触发已登记，本回合须有真实进展，相同 READY 项无新观察不得连用两次）。活动调度续跑与活动 `PAUSED_AT_TURN` 均不得 CLOSED 或进 FINAL 系。预算只是成本护栏（预留 ≥10%），到阈值只记检查点并继续。细则见 `references/runbook.md` 与 `references/artifact-conventions.md` §6。

## 3 忠实执行、轻量记账与推敲论证

- **依书忠实履行**：动态操作（点击、输入、调用、触发、并发、恢复）必须真实发生并核对入口侧可观察变化（无变化幂等重试一次；仍无变化或重试才通过均登记异常候选，后者标疑似间歇）。单条 AC 聚合多个字段/筛选/枚举/公共头断言时须**逐子项实测留证**（否则最高 PARTIAL）；对话框确认/取消双路径各验一次；下载捕获真实文件与字节数；历史报告目录级禁读（仅可读台账修复状态/首现时间/RR）。
- **轻量记账与三本账**：执行中每条 AC 判定同时刻在 `execution-log` 追加 1 行紧凑判定与证据路径（取消批间繁琐多表同步摩擦），收口再汇总报告；批次退出前核对三本账（义务账、Case 账、缺陷账）逐对象闭合（无账本行的判定不计入报告，改判追加判定变更行锚到冻结判据）。不可逆动作先过三层授权再写可恢复性证明，造数实时入 `cleanup-list.md`。模板见 `references/execution-ledgers.md`。
- **异常候选与非 PASS 论证闸**：观察到不符先登记异常候选（现象+五维快照，列 ≥2 可能原因逐一排除），不得一次观察定终态，任何去向须写理由：
  - **FAIL**：过三关（①反证关换维重试，无非产品归因而换维不复现按疑似间歇重复：再复现且三关/矩阵/RR 齐判 FAIL 并标疑似间歇，否则判 PARTIAL 并标疑似间歇，对应 AC 均不得判 PASS；负向/边界/安全 AC 换正例不算自纠正 ②规范关三方对齐，冲突记待定性落 `HOLD_DECISION` ③归因关逐一排除 DATA/STATE/ENTRY/PARAM/CRITERIA/DEPTH/ENV/AUTH 后才归 PRODUCT）+ 齐备五维探测矩阵 + 判定同时刻落含反证段的 RR（写不了 RR 降 PARTIAL 并登记「RR 待补」）。
  - **非豁免 GATE_BLOCKED**：过三关（排除执行侧自身失误并确认外部阻塞成立；授权类反证=尝试默认替代）+ 答全四问（入口参数状态、换层、授权、观测通道；探索型另需计划卡三路径）；豁免类（DEFERRED、OMITTED、BUDGET_EXHAUSTED、明示禁止、通道三选一、任务书期/挂链、缺 RR/复测不成立）按各自证明。OMITTED 须逐项举证，禁批量归因。
  - **PARTIAL**：批次退出前须至少一次补证/换层复测，或三类合法 N/A 理由（前置不可重建/替身结果/观测通道不可用；判定未留证不算 N/A）。
  - **HOLD_DECISION**：过规范关，登记冲突双源、待定性缺陷与默认建议。
- **技术观察分离**：控制台/网络/日志/内部状态只记 `TECH-OBS`，仅关联 persona 入口承诺失败时才立 UAT FAIL；缺陷摘要必用用户语言。复测完成须同回合完成复测回写四件套并核有效性三前置。细则见 `references/defect-classification.md` 与 `references/icon-governance.md`。

## 4 三态报告、轮次闭合与自检

- **报告顺序**：第一节「关键旅程结论」（逐 persona 业务目标/路径/定性结论/可见结果/主证）；第二节「用户语言缺陷与残余风险」（含未核实假设点验结果，并固定声明**「本轮结论仅在已测条款/字段/枚举范围内成立，未覆盖项不代表无缺陷」**）；第三节先列全义务对账表（或 `execution-log#obligations` 完整锚），再列覆盖度量（含颗粒度四维独立分母）、当前判定表（9 核心列）与产物清单。
- **三态顺序判定（`INTERIM → FINAL-WITH-GAPS → FINAL`）**：共同前置=全义务对账 + 计划 AC/Case 闭合 + 至少一条真实 persona 旅程。任一执行偏离、PARTIAL、OMITTED/BUDGET_EXHAUSTED、`PAUSED_AT_TURN`/`EARLY_EXIT`、缺三关/反证、治理事件未关、UI 主证未归档、门禁未过或不一致均 `INTERIM`；无 INTERIM 且仅余合法外部 GATE_BLOCKED/要件齐 HOLD_DECISION/合法控件 S 或 G 为 `FINAL-WITH-GAPS`；全清且 UI PASS 主证 100% 为 `FINAL`（FAIL 不阻止 FINAL）。
- **轮次闭合与交付**：一任务书一轮（轮次 ID=任务书 ID），中断同轮续跑，收口后补测/复验开新任务书新轮。报告头写 `结论可用性`、12 图标计数、`轮次门禁`（RG1–RG10）与派生 `轮次闭合状态`（`UNCLOSED/GAPPED/COMPLETE`）；`UNCLOSED` 不得称完成（写「已收口·未闭合」，活动 `PAUSED_AT_TURN` 写「已暂停·未闭合」）。未关闭项写入跨轮待办（`backlog.md` 或台账节），每轮登记轮次索引（`rounds.md`），收口回执末行固定 `轮次闭合状态=<值>`。格式缺口只降 INTERIM，不阻止保底报告。
- **读取条件**：自检 12 项、产物闭环、三态细节、重签与跨轮待办见 `references/artifact-conventions.md`。

## 5 参考索引（按需取用）

- `references/gui-tui-cli.md`、`references/tool-selection.md`、`references/runbook.md`：入口互斥、可见窗口载体优先、驱动选型、B0 关门、反收尾长链与 UI 怪癖复用。
- `references/authorization-and-autonomy.md`：三层授权、开局对账卡、L2 默认替代、决策权下放与 60 秒冷静期。
- `references/execution-ledgers.md`、`references/defect-classification.md`：轻量执行循环、非 PASS 三关四问、三本账、缺陷分类与 RR/复测有效性。
- `references/artifact-conventions.md`、`references/icon-governance.md`：产物树、9 列当前判定表、`SUPERSEDED` 替代链、三态与轮次门禁、12 项自检清单、跨轮待办与并行扩展。
- `references/boundary-derivation.md`、`references/method-coverage.md`、`references/terminology.md`：边界派生、方法模板、无缺陷谬误声明与术语三档。
