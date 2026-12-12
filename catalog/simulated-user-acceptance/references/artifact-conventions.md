# 产物树、报告三态、跨轮交接与长链恢复规范

> 配套 SUA §2 至 §4。**优先级唯一口径**：SUA 安全/主证/三态/归因核心约束 > 任务书合法产物 profile 与扩展 > 本默认布局。格式缺口只降为 INTERIM，**任何格式或产物问题都不得阻止签发保底报告**。

## 1 目录结构与文件职责

```text
<report-root>/                        # 默认 tests/reports/<YYYY-MM-DD>-<domain>/（同日追加 -2、-3）
├─ execution-log.md                   # 必需：环境与 carrier_mode、授权对账卡、输入冻结、预算、断点、全义务对账、9 列当前判定与历史 Run、轮次门禁、收口回执、逻辑四态
├─ defects.md                         # 必需：已定性+待定性+风险接受+阻塞+结构化复现记录 RR（RR 全文同步入跨轮台账）
├─ final-report.md                    # FINAL / FINAL-WITH-GAPS（与 interim 二选一）
├─ interim-report-<YYYY-MM-DD>.md     # INTERIM（被替代历史阶段报告移入 appendix/）
├─ coverage-audit-<YYYY-MM-DD>.md     # DOC-only 或独立覆盖审计（非 UAT 三态）
├─ defect-ledger-<YYYY-MM-DD>.md      # 有台账义务时：带日期全量快照与本轮状态迁移
├─ evidence/                          # 必需：判定同时刻主证（>20 个或启用 profile 时附 manifest）
├─ imports/、exports/                 # 有上传/下载时：原件 + 五要素清单（文件名/字节/哈希/用途/AC）
├─ obs/
│  ├─ contract.md                     # 仅 PARALLEL_UNATTENDED：写者租约/CAS/物理四队列/接管
│  ├─ control-matrix.json             # 有 UI 涉验页时：控件 I/P/O/S/G 与稳定 control_id
│  └─ results.json                    # 采用机算时：与报告同源同值（无脚本手工对账留痕）
├─ cleanup-list.md                    # 有造数/清场债务时：对象/动作/状态（CLEARED/RESIDUAL）/验证
├─ coverage-table.md                  # 任务书要求或启用 coverage profile 时：Cell/Case/Run/明细
├─ appendix/                          # 被替代报告、上轮保底报告补落盘或扩展清单
├─ tooling/                           # 本轮工具快照与 ui-quirks.md（前端交互怪癖复用卡）
└─ exploration/                       # 可选：G0/SBTM 四栏探索笔记

<report-root>/../backlog.md           # 跨轮待办活文档（无跨轮台账节时唯一固定路径、只追加）
<report-root>/../rounds.md            # 轮次索引活文档（无看板索引节时唯一固定路径、每轮一行）
```

**命名与轻量模式**：
- 证据命名 `<AC-ID>_<英文步骤>_<yyyyMMddTHHmm>.<ext>`（采集失败用 `_captureFailure_` 留原始错误）；传输件 `<用途>_<AC-ID>_<时间戳>.<原扩展>`；缺陷 `DEF-<项目>-<日期>-<三位序号>`（待定性 `-P<两位>`，P 表示 Pending）。
- 单点小任务可用「轻量模式」：只留 execution-log、证据与台账末尾报告段，但任务 ID=轮次 ID、轮次门禁与轮次闭合状态三字段仍必写。
- 报告根不可写时不写未授权目录：按 §5.3 保底报告两级载体处理（任一获准位置写完整 `backfill-pending` 包，否则回复自含聊天版）。

## 2 GATE_BLOCKED 六类归因

| 归因 | 适用条件与必备证明 | 对三态影响 |
|---|---|---|
| `UNREACHABLE` | 外部条件不可达；有限努力证明=计划卡三路径（路径 1 两次无进展+换层、路径 2 换路径、路径 3 再试或排除依据）+ 单项预算 + 原始记录 | 可 FINAL-WITH-GAPS |
| `UNAUTHORIZED` | L2 未获确认（已异步请求未答复/真人动作未预配）或 L3/明示禁止；证明=授权缺口、受影响对象、通道结论 + 请求时间戳或明示禁止原文（L1 误记=执行偏离必 INTERIM；L2 未请求即记降 OMITTED） | 可 FINAL-WITH-GAPS（L1 误记除外） |
| `OBSERVABILITY_BLOCKED` | 产品可能可达但观测/留证失效；证明=工具原始错误或带时间戳结构化尝试记录 | 可 FINAL-WITH-GAPS |
| `DEFERRED` | 主动决定本轮不做；证明=决策记录、接受人、日期、理由、影响 | 可 FINAL-WITH-GAPS |
| `BUDGET_EXHAUSTED` | 宿主真实成本上限耗尽（非计划预算/时长/回合数）；证明=真实消耗、上限来源、剩余项 | 必须 INTERIM |
| `OMITTED` | 条件与预算具备却未做；须逐项举证（原操作/未做原因/补做尝试/无法补做依据，条件具备写 N/A 禁伪造外因）+ 补测任务单，禁批量归因 | 必须 INTERIM |

N/A 有存在性证据改归 `SKIP_EVIDENCED`；非豁免类 GATE_BLOCKED 另过三关并答全四问（`execution-ledgers.md` §2）。

## 3 报告三态、结论可用性与轮次闭合（唯一定义源）

**共同前置（阶段 A → 阶段 B 硬门禁）**：**只要 `STOP_GATE` 实算 `READY > 0` 且未命中四类真实硬停止，严禁进入 `JUDGING/REPORTING`、严禁创建或签发 `interim-report`/`final-report`、严禁输出收口回执**（保底 `INTERIM` 仅允许在 `READY == 0` 或命中四类真实硬停止后签发，绝不得作为提前下班通道；违者记 `EARLY_EXIT` 且所签报告作废）。解锁阶段 B 还须满足：至少一条真实 persona 产品旅程有定性结论（DOC-only 只能 `coverage-audit`，不套 UAT 三态）；全义务已逐项对账，每个计划产品 AC 为 DONE 或 GATE_BLOCKED 六类归因（启用 profile 时计划 Case 同步闭合）；SINGLE_WRITER 逻辑四态落 execution-log、批次全退出或归因、无活动 `PAUSED_AT_TURN` / 未补救 `EARLY_EXIT` / 未消费调度续跑；PARALLEL_UNATTENDED 另核 READY=0、WAITING=0。

**三态顺序判定（取首个命中）**：

| 顺序 | 条件 | 报告状态 | 文件 |
|---:|---|---|---|
| 1 | 任一 AC/Case PARTIAL、OMITTED、BUDGET_EXHAUSTED；任一 FAIL 缺三关或反证段；`PAUSED_AT_TURN` 待续或存在 `EARLY_EXIT`；任一强制义务未执行且未合法归因、无映射或被静态/外围/存量/批脚本退出码冒充；UI 主证或计划产物缺口；计划 Case 映射/孤儿主证缺口；HOLD_DECISION 缺要件；未关闭 `❓/⚠️/🚫` 治理事件；复测未更新当前判定、未完成回写四件套或报告不一致；L1 记 UNAUTHORIZED 或 L2 未请求即记；有显示环境静默降级无头；P=O+S+G 不成立或 S/G 缺映射；RG1 至 RG10 任一项未过 | `INTERIM` | `interim-report-<date>.md` |
| 2 | 不满足 INTERIM，且存在合法外部 GATE_BLOCKED（UNAUTHORIZED 附请求时间戳或明示禁止）、要件齐的 HOLD_DECISION 或合法控件 S/G（S 仅收已接受 DEFERRED，其余未操作计划控件入 G=P−O−S，均带稳定 `control_id` 与映射） | `FINAL-WITH-GAPS` | `final-report.md`（头声明全部缺口） |
| 3 | 不满足前两类；AC/Case 两层 GATE_BLOCKED=0、PARTIAL=0、待裁定 HOLD_DECISION=0、UI PASS>0 时对应主证=100%（=0 写 N/A+理由）、计划产物齐、S+G=0 且 O=P | `FINAL` | `final-report.md` |

- `FAIL` 不阻止 `FINAL`；无缺口禁止 `FINAL-WITH-GAPS`；`结论可用性` 与派生的 `轮次闭合状态`（`UNCLOSED/GAPPED/COMPLETE`）严格按 `icon-governance.md` §3.2 派生。
- **报告三节固定结构**：第一节「关键旅程结论」（逐 persona 写业务目标/路径/定性结论/可见结果/主证，不设旅程通过率 KPI）；第二节「用户语言缺陷与残余风险」（含任务书「未核实假设清单」点验结果，并固定声明**「本轮结论仅在已实际执行并留证的条款、字段、枚举与契约范围内成立；未发现缺陷不代表未覆盖区域无风险」**，TECH-OBS 单列）；第三节先列任务书全义务对账表（或 `execution-log#obligations` 完整锚），再列覆盖三度量 + 任务书颗粒度四维独立分母、授权对账与请求记录、9 列当前判定表与历史 Run 表、场景完成表、入口证据表、G0 记录、控件 I/P/O/S/G 与清场/下轮递单。

## 4 覆盖归格、9 列当前判定与复测回写四件套

- **按需 coverage profile 归格**：Run 主表一行一次执行（Run-ID 唯一），Run-Case 明细一行一个 `Run×Case` 逐断言留证；Case 状态表记录已执行 Case 及无产品执行 Run 的 SKIP_EVIDENCED/GATE_BLOCKED。同 Case 以本轮最新 FULL 有效 Run-Case 为基线（`NO_REPRO`/`INVALID` 不参与基线选择），较晚 PARTIAL 只补充或降级（部分 PASS 不整体改判通过，部分 FAIL 覆盖旧 PASS）。AC 聚合主/次全部计划断言，展示优先级 `FAIL→PARTIAL→HOLD_DECISION→GATE_BLOCKED→SKIP_EVIDENCED→全 PASS`，MIXED 保留完整 cause 集；凡被计划引用证据均须归格，改标 `UNMAPPED_OBSERVATION` 不豁免（合法探索观察仅限 `EXPLORATORY` 且无任何计划引用）。
- **9 列当前判定表与替代链**：字段与 `SUPERSEDED` 替代链遵循 `icon-governance.md` §4。判定原子性：无账本行的判定=未判定，不进报告计数；改判须追加判定变更行锚到冻结判据。
- **复测回写四件套（同回合原子完成，缺任一=复测判定未完成、报告失效）**：
  1. **当前判定**：新 FULL 有效基线更新当前判定并写 `supersedes_run_id`，旧基线标 `SUPERSEDED`（PARTIAL 记 `supplemental:<Run-ID>` 不建替代链；`NO_REPRO`/`INVALID` 保持原基线）。
  2. **复现记录复测段**：从跨轮台账读取原 RR，按原步骤执行并在「复测结果」追加 Run-ID、复测构建、变更依据、逐步结果与结论（不得另写脚本或改原步骤）。
  3. **台账状态迁移**：更新跨轮台账与 `defects.md`（属 L1；改写历史事实才属 L2）；看板嵌在历史报告时首次迁出独立并留指针。
  4. **报告重签**：更新受影响节并重算头部（报告状态、结论可用性、12 图标计数、轮次门禁、闭合状态），追加 `重签=<时间>｜覆盖 Run=<范围>｜变化=<AC>`。同状态族原地更新；跨状态族换新文件名签发，旧版整份移入 `appendix/` 原位留一行指针；重签只发生在本轮收口前（未签发前记「待收口签发」，首次签发不带重签头）。无关联 FAIL 的复测第②③件记 N/A。
- **一致性闸**：本轮报告根内，报告逐 AC 状态 == 当前判定表 `current_verdict` == 签发时刻台账状态聚合；跨轮复验在新轮落盘，旧轮冻结不回改。复测有效性三前置（原 RR 可得且前置可重建、复测构建已记、变更依据可得）见 `defect-classification.md` §3。

## 5 轮次契约、交付门禁、跨轮待办与保底报告

### 5.1 轮次契约与十项交付门禁（RG1–RG10）

一任务书即一轮（轮次 ID=任务书 ID，命名唯一不复用）：生成签发即轮次开始，中断按最小断点同轮同报告根续跑，收口后补测/复验由新任务书开新轮（默认只跑受影响项并留影响面分析，高风险域关联 AC 不得以「未受影响」排除；复验轻量书最少含通用头部、复验对象、环境构建、判据哈希、三层授权、批次表与 driver）。轮中修复部署只登记新构建号，其余输入变更登记偏离；绝不在已启动轮次内改任务书。每轮在 `rounds.md`（或看板索引节）维护一行（轮次 ID/类型/生成日/执行就绪/启动时间/报告根/运行态/报告态/闭合态/承接数/未闭合数/重签数，只改本轮行；不可写时报告头声明「轮次索引待登记」）。

签发前逐项核 **RG1 至 RG10**，结果写报告头 `轮次门禁=通过 N/未过 M（未过项 ID）`，任一未过报告必 INTERIM：
- **RG1 UAT 身份**：至少一条真实 persona 产品旅程有定性结论。
- **RG2 共同前置**：全义务对账、计划 AC/Case 闭合、批次全退出或归因、无活动 `PAUSED_AT_TURN` / 未补救 `EARLY_EXIT` / 未消费调度续跑、三本账逐对象对账、无冒充动态或抽样跳旅程。
- **RG3 判定与缺口**：未登记判定清零、9 列当前判定齐、无 PARTIAL/OMITTED/BUDGET_EXHAUSTED/缺三关反证/HOLD_DECISION 缺要件/L1 误记或 L2 未请求/UI 主证缺口/静默无头/S 或 G 缺映射。
- **RG4 复测闭环**：无复测，或复测有效性已核、四件套齐、重签头逐次追加、`NO_REPRO`/`INVALID` 未成基线。
- **RG5 一致性**：本轮报告根内逐 AC 状态 == 当前判定表 == 台账状态；无孤儿主证。
- **RG6 交付物闭环**：§1 适用产物齐全且各有终态；G0、DOC 等计划交付未做不写成已做。
- **RG7 清场闭环**：无造数，或 `cleanup-list.md` 项项终态（CLEARED 带回读验证 / RESIDUAL 带处置且已登记待办）。
- **RG8 待办交付**：全部 OPEN 未关闭项已写入跨轮待办标准载体（带稳定 ID、负责人、期限、关闭事件），非只写报告。
- **RG9 治理事件**：无未关闭 `❓/⚠️/🚫`。
- **RG10 产物格式**：命名可反查、Markdown 零断链、目录只含白名单产物。

收口包含执行结束、报告签发、风险接受、经验回灌四件事，前两件完成即 `CLOSED`；`execution-log` 末尾输出固定收口回执块，末行固定 `轮次闭合状态=<值>`。`UNCLOSED` 对外统一写「已收口·未闭合」（活动 `PAUSED_AT_TURN` 禁 CLOSED、只写「已暂停·未闭合」），严禁标记完成。

### 5.2 跨轮待办闭环（`backlog.md` 或跨轮台账节）

收口前把全部未关闭项写入跨轮待办（全项目唯一、只追加，多份时合并并原位留指针），条目只由对应关闭事件关闭（属 L1，不得因新轮结束或范围外自动关闭）：

| 条目类型 | 类别 | 关闭事件与下轮承接方式 |
|---|---|---|
| 补测任务单、未触项 | 测试缺口 | 承接 AC 在新轮登记 PASS/FAIL/SKIP_EVIDENCED 关闭（HOLD_DECISION 转待裁定，GATE_BLOCKED/PARTIAL 保持 OPEN）；下轮承接：新 AC / GATE_BLOCKED 挂链 / 三类合法 N/A（需求撤销附条款、已被他 AC 覆盖、裁定人书面关闭）/ 范围外·保持 OPEN（全域轮无范围外出口） |
| 待裁定 | 测试缺口 | 裁定落定并回写台账（裁定人/日期/依据/去向）；下轮承接同上四选一 |
| 治理事件（`⚠️/❓/🚫`） | 测试缺口 | 新任务书签发且映射表记「已解决（附核验锚）」，开局对账回写关闭 |
| 未签风险接受 | 外部关闭 | 接受/拒绝签署或操作者撤销（期限到期不关闭，按未接受展示）；下轮仅走「携带·保持 OPEN」或「新 AC」，禁记 N/A 或范围外 |
| 残留数据 | 外部关闭 | 清场回读 CLEARED 或风险接受签署；下轮仅走携带或新 AC |
| 下轮建议递单 | 外部关闭 | 被承接为 AC（开局对账回写）或接收方在条目上回执；下轮仅走携带或新 AC |
| 补落盘 | 外部关闭 | 报告与 execution-log 已补落盘、未关闭项与缺陷均已登记；下轮仅走携带或新 AC |

### 5.3 保底报告与补落盘规则

报告根不可写时执行仍可 CLOSED，保底结论恒只作审计（不作复测回写或加钻依据），但载体须同时包含报告正文、execution-log 最小快照、完整字段待办条目与未入台账缺陷十段式条目：①任一获准位置可写时落完整 `backfill-pending` 包（优先序：台账/backlog→缺陷队列→授权目录）并登记「补落盘」条目；②全部不可写则回复自含聊天版（恒 INTERIM，声明「待办未交付」），由操作者下轮启动指令携带全文。下轮开局先出对账卡再补落盘（写入本轮 `appendix/` 或声明的上轮原位）、登记条目与缺陷、关闭「补落盘」条目并在被补落盘报告头记时间，卡上追加新增条目数或「顺延」；来源不全记「有（不全）」异步请求、不引用正文。

### 5.4 精简 12 项执行自检表（报告前逐项核，格式缺口只降 INTERIM 不阻保底）

1. **UAT 身份与范围声明**：至少一条真实 persona 旅程有定性结论；DOC 独立审计；报告含颗粒度四维独立分母、未核实假设点验结论与「结论仅在已测范围内成立」声明。
2. **载体与入口纪律**：人类 GUI/TUI 优先可见窗口载体执行（`carrier_mode` 已记，无有显示环境静默无头）；AC 入口标识与形态未更改，无接口代 UI、批脚本退出码代判或合成事件冒充交互保真；证据与入口形态同类。
3. **B0 关门、两阶段硬隔离与长链守护**：B0 广域前置（主/低权账号、契约主体、造数与告警通道）已全清障或取铁证；多批次/AC >10 已在 B0 物化外部续跑守护并记 `trigger_id`（收口已删除守护）；每次回复前已跑 `STOP_GATE` 实算 `READY` 数，无 `READY > 0` 且无硬停止却提前进入 `REPORTING` / 创建 `interim-report` / 回复总结导致的未补救 `EARLY_EXIT`；活动 `PAUSED_AT_TURN` 或未消费调度续跑未 CLOSED；预算未耗尽未作收口理由。
4. **授权与零中断**：开局对账卡已落盘；L1 先执行后记录未被降只读或记 UNAUTHORIZED；L2 异步请求不等待走默认替代，同因缺口已发聚合请求；RUNNING 中无阻塞式提问或无故中断请示；重启只认执行前授权；错误后 60 秒禁中断已守。
5. **忠实执行与真实操作**：全义务逐项映射，动态操作真实发生，聚合 AC 已逐子项留证，对话框双路径与下载原件五要素齐，生成期抽样未跳过执行期计划项；UI PASS 主证判定时已落 `evidence/`。
6. **轻账与三本账闭合**：义务账、Case 账、缺陷账逐对象对账（无账本行判定未计入）；判定变更锚到冻结判据；数字单一来源；副作用账（`cleanup-list.md`）项项终态。
7. **非 PASS 论证闸**：异常候选先于判定；FAIL 过三关+探测矩阵+含反证段 RR（缺 RR 降 PARTIAL 登记 RR 待补）；非豁免 GATE_BLOCKED 过三关+四问（探索型含三路径）；PARTIAL 有补证或三类合法 N/A；HOLD_DECISION 过规范关；疑似间歇未洗成 PASS；OMITTED 逐项举证。
8. **图标与 9 列当前判定**：报告无 `○`；9 列当前判定字段齐；新 FULL 基线写 `supersedes_run_id`、旧基线标 `SUPERSEDED`，报告只读 `CURRENT`；未关闭 `❓/⚠️/🚫` 未进 FINAL 系。
9. **复测闭环与一致性**：复测有效性三前置已核，`NO_REPRO`/`INVALID` 未成基线；复测回写四件套同回合完成；逐 AC 状态 == 当前判定表 == 台账状态；重签遵循同族原地、跨族换名旧版入 `appendix/`。
10. **按需覆盖与控件审计**：启用 coverage profile 时 Cell/Case/Run 联合键唯一、计划 Case 全闭合、次断言失败阻 AC PASS、计划引用零孤儿证据；控件按 `control_id` 去重满足 P=O+S+G（S 仅收已接受 DEFERRED）。
11. **跨轮待办与补落盘**：全部 OPEN 项已入 `backlog.md` 或台账节且带关闭事件；上轮保底报告已先出卡后补落盘或记顺延；`rounds.md` 本轮行已更新或声明待登记。
12. **三态与轮次闭合**：RG1 至 RG10 逐项写入报告头，三态、结论可用性与轮次闭合状态派生一致；`UNCLOSED` 对外写「已收口·未闭合」（暂停写「已暂停·未闭合」），收口回执末行固定 `轮次闭合状态=<值>`。

## 6 自主长任务内核与并行扩展契约

### 6.0 模式边界与共享状态机

- **SINGLE_WRITER（默认，短长任务同权）**：execution-log 保留逻辑 READY/WAITING/BLOCKED/DONE、当前批次、当前步骤、下一动作、解除条件、`resumeAfter`、一次性收判、超时、预算、副作用与最小断点；不创建 `obs/contract.md`，不带租约/CAS/fencingToken；长窗原地 `RUNNING⇄WAITING` 续跑。
- **PARALLEL_UNATTENDED**：仅实际存在并行写者或外部接管时创建 `obs/contract.md`，另带租约、CAS、fencingToken、物理四队列、分片归并与触发器迁移。

```text
PREFLIGHT（B0 全清障+续跑守护） → 阶段 A：RUNNING（纯执行取证，禁碰报告） ⇄ WAITING
阶段 A（RUNNING/WAITING） → GLOBAL_NO_GO（四类硬停止之一） → 阶段 B：JUDGING → REPORTING → CLOSED
阶段 A（RUNNING/WAITING） → BUDGET_EXHAUSTED（仅宿主真实成本上限，附消耗记录） → 阶段 B：JUDGING → REPORTING → CLOSED
阶段 A（RUNNING/WAITING） ──STOP_GATE 确认 READY=0 且 WAITING=0──→ 阶段 B：JUDGING → REPORTING → CLOSED
阶段 A（RUNNING/WAITING） ──按第⑤种调度续跑结束（外部守护已物化且触发已登记）──→ 阶段 A（读断点续跑）
阶段 A（RUNNING/WAITING） ──宿主强制中断，或无法继续推进且无可用 driver──→ PAUSED_AT_TURN（检查点，非终态）
REPORTING ──报告落盘失败──→ CLOSED（保底包或聊天版 INTERIM）
```

WAITING 仅留给系统事件，活动 WAITING 须有一次性收判、解除事件与超时处置（无出口立即转有归因 BLOCKED）；进全局支路先把剩余 READY/WAITING 转有归因 BLOCKED；动作受阻按最小作用域（`ACTION/AC/SCENARIO/DOMAIN/GLOBAL`）冻结并选下一 READY（关键目标与高风险优先）。

### 6.1 PARALLEL_UNATTENDED 扩展契约（仅并行/接管模式）

`obs/contract.md` 必含：登记写者与租约（`writerId/leaseEpoch/fencingToken=leaseEpoch/acquiredAt/leaseExpiresAt/heartbeatAt`，主状态写入原子锁/CAS 校验 `fencingToken`）、状态源路径、运行状态与进度、未登记判定清单、物理四队列明细（每未完成 AC 21 断点字段：`AC-ID、queue、scope、currentStep、intent、acceptanceSignal、dependencies、blockCause、releaseCondition、resumeAfter、attemptCount、retryLevel、lastObservation、budgetUsed、sideEffectIds、idempotencyKeys、dataBaseline、reconciliationSource、nextAction、evidenceRefs、unregisteredJudgements`）、任务与下一拍、授权与红线、预算、用例间基线、最后新鲜观察、收判包（`triggerId/探针标识/期望判定要素/台账写入模板+路径/契约路径/leaseEpoch/fencingToken/resumeAfter/可选前置快照`，零上下文可执行）、报告与跨轮待办指针。

**失效接管顺序**：权威观察确认失效→CAS 取新 `leaseEpoch=fencingToken`→枚举并迁移/重建全部 pending `triggerId`（旧包先读当前契约安全重登记）→向 `reconciliationSource` 核 `sideEffectIds` 与基线（副作用不明禁盲目重放不可逆动作）→更新四队列续跑。旧 `fencingToken` 写入拒绝；无原子锁能力改单写者+只追加分片；无法迁移触发器则相关 WAITING 转有归因 BLOCKED 出 INTERIM 保底。

### 6.2 物理停止闸、外部续跑守护与五种合法回合结束（唯一定义源）

- **小步批次与外部续跑守护（B0 必物化）**：按 **3 至 5 条 AC/批** 切批（单场景超 5 条拆为连续子批 `S1-a/S1-b`，禁 15–20 条塞成一大批）。任务书声明 `driver`：`type`（多批次或 AC >10 **B0 必须实际调用宿主定时/调度机制如 `automation` 物化 `external_trigger`/`orchestrator`，每 5–10 分钟巡检，带 `expires` 上限并把真实 `trigger_id` 写入 `execution-log.md`；即使旧任务书写 `self_loop`，只要宿主具备定时能力也必须自动升级物化；仅宿主实测无定时能力才记报错降级 `self_loop`**）、自包含 `resume_prompt`（轮次 ID、报告根、execution-log 路径、「先跑 stop-gate 核 `READY` 数，读断点与 `tooling/ui-quirks.md` 从断点批次续跑，批间不输出总结文本、不重规划、不重复授权、不重跑已判项；`CLOSED` 后删除本守护」）、`cadence`、`owner`、`fallback`（`PAUSED_AT_TURN` 报「已暂停·未闭合」）。单场景且 ≤5 条短任务写 N/A（`self_loop`）。轮次 `CLOSED` 时同回合删除守护任务并留痕。
- **两阶段硬隔离与回复前停止闸（Pre-Reply Stop-Gate）**：阶段 A（`RUNNING`）只做执行取证与 1 行紧凑记录；每次准备向用户回复前，必须先实算当前 `coverage-table.md`/`execution-log.md`（可经 `.tmp/stop-gate` 脚本）输出 `STOP_GATE: DONE=x | READY=y | WAITING=z | BLOCKED=w`。**`READY > 0` 且无四类真实硬停止时，物理禁止进入 `JUDGING/REPORTING`、严禁创建或写入 `interim-report`/`final-report`、严禁输出收口回执与阶段总结**（违者记 `EARLY_EXIT` 且所签报告作废），必须同一步触发下一批首个工具动作；仅当 `READY == 0` 或命中四类真实硬停止才解锁阶段 B 集中判定与签发报告。
- **防上下文耗尽二选一**：①宿主支持且操作者未禁用子代理时，父会话管 B0/三本账/收口，按 3–5 条小批派发独立子代理（handoff 固定九字段：`batch_id/scope/frozen_criteria_ref/auth_snapshot/obligation_subset/evidence_dir/judgment_table/exit_condition/next_batch`，子代理只回结论、判定表与证据路径，不复制历史正文）；②禁用子代理时，由 B0 物化的外部续跑守护分段跨回合自动接力至 `READY=0`。
- **每回合收尾**：动作四件套（①进度对账 ②判定登记清零 ③断点与队列更新 ④一次性收判触发器或 N/A）落入 `execution-log` 七项字段（`batch= / state= / next_action= / resume= / remaining_obligations= / evidence_landed= / cleanup_debt=`），禁「请说继续」。
- **回合内持续推进义务（长链核心）**：只要 `READY > 0` 且剩余项不全是系统事件 WAITING，严禁以进度汇报、发现缺陷先同步、询问是否继续、请示是否先修缺陷或精简步骤、预算阈值结束回合。回合只允许五种结束：①全部批次退出或合法归因进 REPORTING/CLOSED；②仅剩系统事件 WAITING 且一次性收判已登记；③硬停止（L3 动作、安全 NO_GO、操作者显式停止、宿主真实成本上限；L3 或通道不可用仅全部剩余项均受影响才可结束，否则最小作用域阻塞并继续）；④宿主强制中断（上下文压缩/会话断开/通道断开，写 `PAUSED_AT_TURN` 与自包含 `resume=`，与③同成立按④处理）；⑤调度续跑（B0 外部守护已物化验证且下一回合触发已登记、七项字段齐，仅本回合已推进全部可推进项且有真实进展可用，相同 READY 项无新观察禁连用两次，活动调度续跑禁 CLOSED/FINAL 系）。
- **`EARLY_EXIT` 与 `PAUSED_AT_TURN`**：不满足五种结束即记 `EARLY_EXIT`，报告必 INTERIM、结论可用性 RETEST_REQUIRED、轮次 UNCLOSED；未补救（续跑完成全部剩余可执行项或合法归因并登记）前 RG2/RG3 不过且禁 CLOSED；补救后 RG2/RG3 可过并可 CLOSED，但报告仍 INTERIM、轮次仍 UNCLOSED。`PAUSED_AT_TURN` 仅宿主强制中断或当前回合无法推进且无可用 driver 时写入（单回合仍可推进时禁借口无外部触发器写入），活动态禁 CLOSED/FINAL 系，对外只写「已暂停·未闭合」。
