# 产物树、报告与执行恢复规范

> 配套 `simulated-user-acceptance` §4 至 §6。目标：任何项目、任何执行者均可检索、审计、恢复和终止。
> **优先级唯一口径**：SUA 的安全/主证/三态/归因核心约束 > 任务书选择的目录 profile 与项目扩展 > 本默认布局。任务书不得降低核心约束；两者冲突时记录偏差并采用更安全、证据更完整的一侧，不触发热切换判据。

## 1 目录结构

```text
<report-root>/                        # 默认 tests/reports/<YYYY-MM-DD>-<domain>/
├─ execution-log.md                   # 必需：环境/预算/最小断点/逐 AC 当前判定（CURRENT/SUPERSEDED）；profile 启用时含 Run 主表/Run-Case 明细；逻辑四态所有模式
├─ defects.md                         # 必需：已定性+待定性+风险接受+阻塞
├─ final-report.md                    # FINAL / FINAL-WITH-GAPS
├─ interim-report-<YYYY-MM-DD>.md     # INTERIM，与 final 二选一
├─ coverage-audit-<YYYY-MM-DD>.md      # 独立 DOC 审计；非 UAT 报告
├─ defect-ledger-<YYYY-MM-DD>.md      # 有台账义务时必需： dated snapshot
├─ evidence/                          # 必需；无能采集时含失败记录
├─ imports/                           # 有上传动作时必需
├─ exports/                           # 有下载动作时必需
├─ obs/
│  ├─ contract.md                     # 仅 PARALLEL_UNATTENDED 时必需
│  ├─ control-matrix.json             # 有 UI 涉验页时必需
│  └─ results.json                    # 使用机算结果文件时采用；非唯一载体
├─ cleanup-list.md                    # 有造数/清场债务时必需
├─ coverage-table.md                  # 任务书要求时必需；coverage profile 启用时含 Cell/Case、Run 主表、Run-Case 明细与当前状态
├─ appendix/                          # 可选扩展与清单
├─ tooling/                           # 项目授权内的本轮工具快照
└─ exploration/                       # 可选 G0/SBTM

<report-root>/../backlog.md           # 跨轮待办（台账类活文档）：固定路径、全项目唯一、只追加、不随轮分文件；无跨轮台账且有未关闭项时必需；任务书头部声明
```

- 目录按适用条件创建；任务书可增加产物或选择等效布局，但必须在头部给出映射。
- `backlog.md` 不随轮分文件：默认落在报告根上一级（如 `tests/reports/backlog.md`），路径由任务书头部声明；有跨轮台账时写其「跨轮待办」节而不建此文件。发现多份时合并对账：以任务书声明的一份为准，其余文件中仍 OPEN 且条目 ID 不在其中的条目迁入并保留来源轮次，原文件首行留「已迁入 <路径>」指针（规则见 §5.4）。
- `results.json` 不是强制文件名；无脚本环境按覆盖公式手工对账并留痕，禁止虚构机算。
- 最终报告与阶段报告同根二选一；历史阶段报告须移入任务书声明的 appendix，不得让读者误认当前结论。回测后旧基线 Run 标 `SUPERSEDED`（§4.6），只作审计索引，不参与当前覆盖率、结论或三态。

## 2 文件职责

| 文件 | 必须包含 | 禁止包含 |
|---|---|---|
| `execution-log.md` | 环境闸、三层授权快照引用、开局授权对账卡、执行模式、预算、最小断点、逐 AC 状态/证据/缺陷、当前判定表与历史 Run 表（CURRENT/SUPERSEDED）、造数与恢复；coverage profile 启用时含 Run 主表、Run-Case 明细和 Case 当前状态；所有模式始终记录逻辑 READY/WAITING/BLOCKED/DONE；物理四队列/租约仅 PARALLEL_UNATTENDED | 大段报告正文；凭据；SINGLE_WRITER 伪造并行租约；以 REVERIFY 文件数冒充 Case 数 |
| `defects.md` | 已定性表、待定性表、统计、风险接受清单、阻塞项、该轮新增十段式副本、结构化复现记录（含复测段） | 无留痕关闭项；凭据 |
| `final-report.md` | 报告状态、结论可用性与图标计数、未触核验、总览/域/维度、缺陷、对账、当前判定表与历史 Run 表、残留、结论、重签头（有复测时） | 与当前 interim 并存 |
| `interim-report-<date>.md` | 结论可用性与图标计数、未触/预算/证据缺口、未关闭治理事件、补测任务单、已完成结论、final 暂缓原因、重签头（有复测时） | 冒充产品已验收 |
| `evidence/` | 判定同时刻截图/DOM/网络/机器响应/对账；失败时原始错误与结构化尝试记录 | 事后补拍冒充；无关个人数据 |
| `imports/`、`exports/` | 原始文件及五要素清单 | 二次编辑冒充原件 |
| `obs/contract.md` | 仅 PARALLEL_UNATTENDED：本文 §6.1 至 §6.4 的租约、物理队列、接管与收判包；§6.0 共享内核仍写 execution-log | 硬编码密钥；SINGLE_WRITER 创建此文件 |
| `obs/control-matrix.json` | 有 UI 涉验页时：清单控件 I、计划操作 P、已完成 O、获接受 DEFERRED 的 S、其余缺口 G，逐控件稳定 control_id 与操作后观察 | 以动作行数冒充控件数；缺 control_id |
| `obs/results.json` | 采用机算文件时：覆盖三度量与派生指标的输入分母/分子、公式版本、生成时间；与报告数值同源同值 | 无脚本环境虚构机算；与报告数值不一致 |
| `coverage-table.md` | 任务书要求的需求对账；coverage profile 启用时含维度/约束、Cell/Case、Run 主表/Run-Case 明细/Case 当前状态、派生度量和未覆盖债务 | 先定 Case 数量；历史 PASS 拼接；孤儿证据计入覆盖 |
| `coverage-audit-<date>.md` | 范围与来源、需求四桶与路由对账、已核/未核清单（未核项带去向）、审计结论 | 冒充 UAT 报告；未核项无去向 |
| `defect-ledger-<date>.md` | 带日期后缀的全量快照、来源横幅、本轮状态迁移 | 与活源同名；无来源的快照 |
| `cleanup-list.md` | 对象、前缀、归属、创建时间、清场动作、风险、状态（CLEARED/RESIDUAL）、验证证据 | 清他人数据；RESIDUAL 无原因与建议处置 |
| `backlog.md`（固定路径）或跨轮台账「跨轮待办」节 | 每条：条目 ID（`BL-<序号>` 或等效稳定键）、条目类型（补测/未触/待裁定/治理事件/风险接受/残留/递单）、关联 AC/DEF、前置、负责人、期限、触发器、状态（OPEN 或 关闭+关闭事件）、来源轮次 | 只写在报告里；无待办仍建空文件；用 N/A 表达范围外；无关闭事件改状态 |

## 3 命名细则

### 3.1 证据文件

```text
<AC-ID>_<步骤>_<yyyyMMddTHHmm>.<ext>
例：AC-NMPOOL-002_emptySearch_20261027T1135.png
```

- 步骤用英文短词，避免空格与中文；同一 AC 多张证据按步骤区分，不覆盖。
- 允许 png/json/txt/md/pdf/bin/xlsx 等任务书声明格式；无法采集时使用 `<AC-ID>_captureFailure_<时间戳>.txt` 留原始错误。
- 启用 coverage profile 时，证据 manifest 或等效索引必须引用 Run×Case×assertion，并可追溯 Run 主表的 run_kind、reverify_of、环境、判据哈希和观测时刻；文件名保留 AC 规则即可，不因场景重排改 Case。`REVERIFY-*` 仅是执行索引，必须回挂原 Case/AC，不能独立提供覆盖 credit。
- 共享证据须逐 Case/AC 映射到具体可区分断言；无法证明同一事实支持多个断言时，只归其实际证明的 Case/AC，禁止批量挂账或事后改标 UNMAPPED_OBSERVATION 规避。

### 3.2 导入/导出与报告

```text
<用途>_<AC-ID>_<yyyyMMddTHHmm>.<原扩展名>
interim-report-<YYYY-MM-DD>.md；同日多份追加 -2、-3 并登记
```

保留源文件名时必须在清单登记映射。缺陷编号采用 `DEF-<项目>-<YYYYMMDD>-<三位序号>`，待定性采用 `-P<两位序号>`。

## 4 覆盖、归因与降级

### 4.1 环境、写入与轻量模式

| 情形 | 处理 |
|---|---|
| 任务书指定产物树 | 可改目录布局或扩展，不得降低 SUA 核心约束；映射写入报告 |
| 未指定报告根 | 仅从已获写授权的候选中依次选择项目声明验收目录、现有验收 reports 目录、任务书获准等效目录；默认 `tests/reports/<date>-<domain>/` 也须已有写授权，否则直接回复最小报告 |
| 报告根不可写 | 不请求任意新目录，不向未授权位置落盘；在已有获准位置写最小报告，或直接回复完整最小报告并注明落盘失败，并按 §5.4「保底报告规则」留补落盘指针 |
| 单点小任务 | 可只保留 execution-log 与证据，报告并入台账末尾并标「轻量模式」；未关闭项直接写跨轮台账「跨轮待办」节，免建 backlog.md |
| 格式/命名/链接失败 | 记报告合规性偏差并降 INTERIM；**始终允许签发保底报告** |

### 4.2 BLOCKED 归因六分法

| 归因 | 适用条件 | 必备证明 | 对报告状态的影响 |
|---|---|---|---|
| UNREACHABLE | 外部条件不可达 | 有限努力证明：两次无进展、换层、换路径或排除依据、单项预算、原始记录 | 可 FINAL-WITH-GAPS |
| UNAUTHORIZED | 入口/动作存在但属 L2 未获确认（含已异步请求未答复、平台物理强制项未预配真人），或属 L3 被红线禁止 | 授权清单缺口、受影响对象、通道结论、已发出的异步请求与时间戳（或任务书/启动指令/红线明示禁止） | 可 FINAL-WITH-GAPS（L1 误记除外） |
| OBSERVABILITY_BLOCKED | 产品可能可达，但观测或留证通道失效 | 工具原始错误；无响应时带时间戳的结构化尝试记录 | 可 FINAL-WITH-GAPS |
| DEFERRED | 主动决定本轮不做 | 决策记录、接受人、日期、理由、影响 | 可 FINAL-WITH-GAPS |
| BUDGET_EXHAUSTED | 已声明预算截止 | 预算快照、消耗、剩余项、下一估计 | 必须 INTERIM |
| OMITTED | 条件具备且预算可用却未做 | 补测任务单；不得伪造外部原因 | 必须 INTERIM |

- N/A 有功能不存在证据时改 ⏭️，不计 BLOCKED。
- L1 任务书自带授权的动作不得记 UNAUTHORIZED（执行偏离，报告 INTERIM 且不得 WITH-GAPS）；L2 未请求即记=举证不合格降 OMITTED；同一授权缺口影响 ≥3 条或 ≥10% AC 或为最后剩余阻塞时必须先发聚合请求，不中断、按默认替代继续，未发请求前不得收口，收口仍未答复记 ⛔ UNAUTHORIZED（见 authorization-and-autonomy.md §6、§7）。
- UNREACHABLE 不要求换人、换时间或穷尽所有合法手段；替代努力到 §4 的有限边界即可停止当前项。
- 同域同条件已有成功而差异不明→先重观察；仍无法说明且本可执行→OMITTED，不得滥用 UNREACHABLE。

### 4.3 报告三态（共同前置+顺序判定）

UAT 身份前置=至少一条真实 persona 产品旅程有定性结论，DOC 不参与。所有模式共同前置=每个计划产品 AC 均为 DONE（✅/❌/PARTIAL/⏭️/⏸️）或六类 BLOCKED；启用 coverage profile 时计划 Case 也全部终态/归因闭合。SINGLE_WRITER 另核逻辑四态已落 execution-log、最小断点无待续/可执行独立项，不创建并行写者契约；PARALLEL_UNATTENDED 另核 READY=0、WAITING=0、DONE+BLOCKED=产品 AC 总数。按顺序取首个命中：

| 顺序 | 条件 | 状态 | 文件 |
|---:|---|---|---|
| 1 | 任一 AC/Case PARTIAL；或任一 AC/Case OMITTED/BUDGET_EXHAUSTED；或 UI 主证/计划产物缺口；或计划 Case 映射/证据要件缺失、范围内孤儿证据被用作主证；或 ⏸️ 缺待定性/默认建议；或未关闭 ❓/⚠️/🚫 治理事件或回测未更新当前判定；或 L1 动作被记 UNAUTHORIZED（执行偏离）或 L2 未请求即记；或复测后未完成回写四件套或报告与当前判定表/台账不一致；或 P=O+S+G 不成立；或任一 S/G 缺稳定 ID、证据或合法映射 | INTERIM | `interim-report-<date>.md` |
| 2 | 不满足 INTERIM，且任一 AC/Case 存在合法外部 BLOCKED、未裁定 ⏸️或控件 S/G；BLOCKED 全为合法外部归因（UNAUTHORIZED 须附请求时间戳或明示禁止）或获接受 DEFERRED；⏸️ 要件齐；S/G 逐项有同类合法映射 | FINAL-WITH-GAPS | `final-report.md`，头部声明全部 BLOCKED/⏸️/S/G 缺口 |
| 3 | 不满足前两类；AC/Case 两层均 BLOCKED=0、PARTIAL=0、未裁定 ⏸️=0、UI PASS=0 时主证覆盖率=N/A+理由，UI PASS>0 时对应入口主证=100%、计划产物完整、S+G=0 且 O=P | FINAL | `final-report.md` |

- ❌ 不阻止 FINAL：产品失败不等于执行未完成。
- 自主模式全项有证据且无缺口可 FINAL；有未裁定 ⏸️、外部 BLOCKED 或合法控件缺口时不得 FINAL。只有 ⏸️ 或 S/G、没有 BLOCKED 也可 FINAL-WITH-GAPS；完全没有缺口时禁止 WITH-GAPS。
- INTERIM 可签发并 CLOSED；补测和签收受后续任务管理，不阻止本轮结束。
- FINAL-WITH-GAPS 头部必须有缺口数、归因分布、影响、解除条件；DEFERRED 另附接受人。
- 报告头部必须有 `结论可用性=CONCLUSION_USABLE|RETEST_REQUIRED` 与 12 图标计数；INTERIM 不得标 CONCLUSION_USABLE（判定顺序与当前判定字段见 §4.6）。

### 4.4 补测状态机

```text
BLOCKED → 归因审计
  ├─ OMITTED → OMITTED-PENDING → 补测 → ✅/❌/PARTIAL 或合法转归因
  ├─ BUDGET_EXHAUSTED → 下轮预算任务单 → 补测
  ├─ UNREACHABLE/UNAUTHORIZED/OBSERVABILITY_BLOCKED → 解除条件/触发器 → 收判或 FINAL-WITH-GAPS
  └─ DEFERRED → 接受记录+影响评估 → 保持 FINAL-WITH-GAPS；不得伪装外部触发器
```

- OMITTED 优先补不依赖外部条件的项；补测不改原标准。
- OMITTED-PENDING 不得进入 FINAL 系；可以带补测任务单进入 INTERIM 并 CLOSED。
- 补测任务单字段：AC、前置、预计耗时、负责人、期限、状态、触发器或 N/A；启用 coverage profile 时另带 Cell/Case，复验沿用原 Case 并新建 Run。收口时未关闭的补测任务单写入跨轮待办（§5.4，条目类型=补测任务单），下轮必须逐条承接，承接 AC 完成回写四件套时关闭该条目。
- UNREACHABLE 防伪抽查只复现有证据的路径；观测通道失效不得要求伪造截图。
- 回测/补测完成即按 §4.6 更新当前判定；只追加 Run 不更新当前判定=回测闭环未完成，按 INTERIM 口径处理。

### 4.5 覆盖格、子用例与复验归格

任务书启用 coverage profile 时，以其冻结 Cell/Case/派生公式为唯一本轮口径，不在执行侧另造分母或热追随技能新版：

1. **三层执行记录**：Run 主表一行一次执行，Run-ID 唯一，记录 run_kind/reverify_of/environment/criteriaHash/observed_at；Run-Case 明细一行一个 Run×Case，联合键唯一，逐断言 verdict/evidence；Case 状态表记 currentRun-ID/N/A、当前判定和证明。S-ID 只负责旅程映射，场景重排不改 Case/Cell/AC。
2. **当前 Run 与复验**：同 Case 以本轮同环境同判据的最新完整 FULL Run-Case 作基线，REVERIFY 以 reverify_of 核原 Case/AC/Cell。较晚 PARTIAL Run-Case 只补充或降级：部分 ✅不得整体翻绿，部分 ❌必须覆盖旧 ✅并阻止 Case/AC ✅；无完整基线时部分 ✅只能 PARTIAL。INITIAL❌→FULL REVERIFY✅可更新，INITIAL❌→PARTIAL ✅仍 ❌，INITIAL✅→FULL/PARTIAL ❌均 ❌；所有 Run 与部分断言保留，跨轮原 Run 仅作身份索引。
3. **状态适配证据**：✅/❌/PARTIAL/⏸️ 必须有实际 Run-Case 和对应主证；⏭️ 可以无产品执行 Run但须有存在性/通道证据；BLOCKED 可以 Run=N/A，以归因证明和解除条件闭合，DEFERRED/OMITTED 不伪造执行 Run。Evidence 引用 Run×Case×assertion，重复复用也逐断言登记。
4. **AC 聚合**：Case 聚合自身全部断言，AC 聚合所有主/次关联计划断言；次断言失败必须阻止对应 AC ✅。展示优先级为 ❌→PARTIAL→⏸️→BLOCKED→⏭️→全 ✅才 ✅，混合通过+外部阻塞保持 BLOCKED 而非 PARTIAL；MIXED 必须附完整 cause 集合/断言链接，缺明细保守 INTERIM，含 BUDGET/OMITTED 必 INTERIM，其余残余状态仍留台账并参与报告。
5. **引用决定分类**：凡被计划 Run-Case、Case 状态、AC 判定、报告主证表或覆盖分子引用的证据均须归格，改标 UNMAPPED_OBSERVATION 或撤销声明不能豁免。只有 EXPLORATORY、Case/AC/Cell=N/A 且无任何计划引用的观察才合法 UNMAPPED_OBSERVATION；普通无引用附件记 UNREFERENCED_ARTIFACT，不机械改变三态但也零 credit。被计划引用后自动转待归格，映射不全为孤儿、零 credit，充作主证则 INTERIM。复杂/高风险 BLOCKED 必须挂 Cell/Case/AC、归因、解除条件和残余风险。
6. **CLOSED 与三态**：CLOSED 只要求 AC/Case 均终态或归因、判定登记、缺口记录和保底报告签发，证据完整性不另作 CLOSED 前置。仍 READY 的 Case 先续跑，无法续跑则转有归因 BLOCKED。三态同时检查计划 AC 与计划 Case：PARTIAL、OMITTED/BUDGET、映射/主证要件缺失、未关闭 ❓/⚠️/🚫 治理事件或回测未更新当前判定、L1 动作被记 UNAUTHORIZED（执行偏离）或 L2 未请求即记、复测后未完成回写四件套或报告与当前判定表/台账不一致→INTERIM；合法外部 BLOCKED（UNAUTHORIZED 须附请求时间戳或明示禁止）/要件齐的 ⏸️→WITH-GAPS；两层均 BLOCKED=0、PARTIAL=0、未裁定 ⏸️=0且证据完整才 FINAL。执行期新发现设计缺 Cell 时登记生成缺陷并尽量映射，无法修复则 INTERIM+CLOSED。

历史 profile、Run 和证据只作独立治理 crosswalk/复验索引，不自动成为本轮证据；每轮重新执行并计算本轮指标，禁止跨轮拼接。

### 4.6 当前判定与历史 Run 替代链

图标只是展示，`status_code` 是判据；字典全文见 `icon-governance.md`。每次有效 Run 完成后立即更新当前判定，不等报告签发：

| 字段 | 必填 | 口径 |
|---|---|---|
| `current_run_id` | 是 | 最新完整 FULL 基线 Run；无完整基线时为最新 PARTIAL Run |
| `current_verdict` | 是 | PASS/FAIL/PARTIAL/HOLD_DECISION/GATE_BLOCKED/SKIP_EVIDENCED/WAITING；执行层 verdict 可写 `BLOCKED=<归因>`，与 GATE_BLOCKED 同码 |
| `observed_at`、`evidence_ref` | 是 | 判定时刻与入口主证；SKIP_EVIDENCED 用存在性证据 |
| `attribution` | GATE_BLOCKED 必填 | 六类归因之一 |
| `retest_reason` | 回测时必填 | FIX_VERIFICATION/EVIDENCE_COMPLETION/REGRESSION/DECISION_REQUIRED/OTHER |
| `supersedes_run_id` | 新基线替代旧基线时必填 | 被替代的上一基线 Run；较晚 PARTIAL 不写此字段 |
| `history_status` | 是 | CURRENT；每个 AC/Case 只有一条 |

规则：

1. 新完整 FULL Run 取代旧基线时写 `supersedes_run_id`；旧基线在历史 Run 表标 `history_status: SUPERSEDED` 并写 `superseded_by_run_id`，Run、证据与判定不删除、不改写。
2. 较晚 PARTIAL Run 只补充或降级当前判定（部分 ✅不整体翻绿，部分 ❌必须覆盖旧 ✅），不建立替代链、不冒充新基线。
3. 每个 AC/Case 同时只有一条 `CURRENT`；报告、覆盖率分子与三态判定只读 `CURRENT`，历史 report 只作审计/索引。
4. 回测 Run 未写 `supersedes_run_id`，或当前判定缺 `current_run_id`/证据，视为回测闭环未完成，按映射/证据要件缺失进入 INTERIM。
5. 结论可用性按顺序取首个命中：任一 ◐、活动 👀、未关闭 ❓/⚠️/🚫、孤儿证据被用作主证、计划 Case 映射/证据要件缺失、⛔ OMITTED/BUDGET_EXHAUSTED、复测后未重签或报告与当前判定表/台账不一致为 RETEST_REQUIRED（报告 INTERIM）；任一 ⏸️ 缺待定性/默认建议或 ⛔ 缺六类归因为 RETEST_REQUIRED；否则 FINAL/FINAL-WITH-GAPS 为 CONCLUSION_USABLE。RETEST_REQUIRED 泛指需要补证、裁定或回测之一，不等于必须重跑。
6. 回测决策：❌ 修复后必须回测；◐ 必须补证/补跑；⏸️ 先裁定、不默认回测；⛔ 解除后回测；👀 等收判不回测；✅/⏭️ 默认不回测；❓/⚠️ 先澄清/修订；🚫 先处理治理事件。
7. 复测回写：复测 Run 完成即判定，必须同回合完成 §4.7 的复测回写四件套；缺任一=复测判定未完成（等同未登记判定）。

### 4.7 复测回写四件套与报告重签

复测（REVERIFY，含跨轮复验）完成即判定，必须同回合原子完成：

1. **当前判定**：新完整基线 Run 写入当前判定表，`supersedes_run_id` 指向旧基线，旧基线标 `SUPERSEDED`（§4.6）。
2. **复现记录复测段**：在原复现记录（defect-classification「复现记录」节）追加「复测结果」：复测 Run-ID、时间、按原步骤逐步结果与证据、结论（通过/仍失败/部分通过）；不得另写脚本。
3. **台账状态迁移**：跨轮台账该缺陷状态更新为 复测通过/仍失败/部分通过，附 Run-ID 与时间（活源不可达时用头部快照并注明）；本轮 defects.md 同步。状态迁移写入属 L1；改写跨轮历史事实才属 L2「跨轮台账改写」。
4. **报告重签**：同文件原地更新受影响节（逐 AC 状态、缺陷节、关键旅程结论、覆盖三度量、当前判定表与历史 Run 表），头部追加 `重签=<ISO-8601>｜覆盖 Run=<范围>｜变化=<AC 列表>`；不得只在聊天、新文件或口头报告复测结果。

规则：

- 复测回写四件套缺任一 = 复测判定未完成，自检不通过，报告视为失效且结论可用性为 RETEST_REQUIRED。无关联 ❌ 的复测（◐ 补证、⛔ 解除后复验）第 2/3 件记 N/A；PARTIAL 复测不建新基线，按 §4.6 规则 2 落 `supplemental_run_ids`，第 1 件以补充记录满足。
- 报告一致性闸（按 AC 粒度）：报告「逐 AC 状态」== 当前判定表 `current_verdict`（逐行）；当前判定表 == execution-log 最新完整基线 Run-Case；台账按关联缺陷聚合到 AC——该 AC 关联缺陷全部「复测通过」则报告中不得仍为 ❌，任一缺陷仍失败或 open 则不得为 ✅，「部分通过」时当前判定按 §4.5 规则 6 保持、不视为不一致。任一不一致=报告失效。
- 台账类活文档须独立成文件；看板已嵌在历史报告内的项目，首次复测回写时把它迁出为独立文件并在原处留指针（属 L1 报告根与台账写入），不改写历史报告正文，也不另起双源。历史报告只读、禁改，例外只有「为本轮报告重签而更新本轮报告」与「更新独立的台账类活文档」（复测回写、跨轮待办条目的写入与关闭、看板；均属 L1）；跨轮总览/状态看板同样在复测回写四件套内更新。
- 本轮报告由当前判定生成；复测次数不限，每次都重签，重签头逐次追加，后一次不得覆盖前一次。

## 5 场景、主证与产物闸

### 5.1 报告必须有的三张执行表

**身份与叙事前置**：UAT 报告至少一条真实 persona 产品旅程，否则只能 coverage-audit。报告首节先列「persona｜业务目标｜实际连续路径｜完成/失败/受阻｜用户可见结果｜主证」，不设旅程通过率 KPI；DOC 不进 AC/场景/需求分子/UAT 三态，TECH-OBS 与 UAT 缺陷分开。

1. **场景完成表**：S-ID/persona/基本流/备选流/异常流/交接/挂靠 AC/完成状态/证据；每场景一句「作为 persona，我能/不能完成业务目标」。
2. **入口证据表**：仅列 UI 与 MACHINE；UI 记 AC 数/PASS 数/有对应入口主证的 PASS 数/覆盖率，MACHINE 列契约证据。DOC 对账只进 coverage-audit，UAT 报告最多附「不计入 UAT」的明确链接。
3. **G0/SBTM 记录**：时间盒、四栏笔记、新增 B 点/缺陷/未覆盖。

规则：UI PASS 必须有该形态对应主证——GUI=判定时截图/DOM，TUI/CLI=终端读屏/输出，人类 API=调用方可见响应+最终业务结果；缺对应主证才降 PARTIAL。MACHINE PASS 须有契约响应与内容断言，状态变更另核副作用，纯只读不得造副作用；DOC 只在独立 coverage-audit 判对账。事后补证保留事实但不升级原判定。

### 5.2 产物完整性与保底报告

出报告前检查以下项；失败时修复可修部分，无法修复则记录偏差并出 INTERIM（DOC-only 审计没有三态：缺口写入审计结论并逐项带去向），**任何一项都不得阻止保底报告**：

1. 实际树与任务书 profile 映射一致；必需文件按适用条件存在。
2. 根目录仅含任务树或本规范白名单；扩展集中 obs/appendix/tooling。
3. 证据命名与 AC/步骤/时间戳可反查；启用 coverage profile 时另与 Run×Case×assertion 可反查，计划引用孤儿证据 credit=0，合法无计划引用探索观察例外。
4. 脚本只在 tooling 或任务书指定目录并登记。
5. 证据超过 20 个或启用 coverage profile 时生成 manifest 或等效索引。
6. 报告附录声明扩展产物、脚本目录和 manifest。
7. Markdown 相对链接零断链；树外引用有相对路径和「树外」标注。
8. 台账快照有日期后缀及来源；活源不可达时按任务书头部快照和本轮新增重建。
9. 缺陷十段式唯一事实源为跨轮台账；defects.md 为本轮汇总及新增副本。
10. 修复产物缺口后全扫同类实例；校验器须通过一正一反样例才可采信。
11. 启用 coverage profile 时，必需 Cell→Case 双向对账，Run-ID 唯一、Run×Case 联合键唯一；已执行 Case 有 Run-Case/主证，⏭️ 有存在性证据，BLOCKED 有归因证明而不强制 Run；计划 Case 全闭合，计划引用无孤儿证据，高风险未覆盖格和探索转化债务有清单，无固定 Case 数目标或跨轮 credit。
12. 清场闭环：本轮有造数即必有 cleanup-list，且项项终态（CLEARED 带验证证据 / RESIDUAL 带原因、风险、建议处置）；RESIDUAL 已进报告 §5.3-9 与跨轮待办。
13. 审计闭环：DOC-only 或独立审计的 coverage-audit 含已核/未核清单，每个未核项带去向（跨轮待办或显式 N/A+理由）。
14. 跨轮待办闭环：所有未关闭的补测任务单、未触项、待裁定、治理事件、未签风险接受、残留数据与下轮建议递单已写入跨轮待办（§5.4：跨轮台账节或固定路径 backlog.md），每条带条目 ID 与关闭事件，报告头部声明其路径；无待办不建文件，报告头声明「无」。
15. 执行记录闭环：execution-log 含开局授权对账卡、当前判定表（§4.6 字段）与历史 Run 表；有复测时报告含重签头。

### 5.3 报告内容 15 项

1. 系统/版本/环境/执行时间、角色账户矩阵（不含凭据）；报告头部的运行状态、结论可用性与 12 图标计数。
2. 每场景 persona、目标、完成情况、用户感受、关键证据。
3. 每 AC 终态及入口主证；当前判定表（§4.6 字段）与历史 Run 表（SUPERSEDED 保留审计）；重签头（有复测时，§4.7）。
4. BLOCKED 清单：归因、证明、解除条件、影响；授权对账卡与异步请求/答复时间戳，L1/L2/L3 执行分布。
5. 补测审计：OMITTED、预算耗尽、已补测、残余 PENDING 及任务单。
6. 覆盖 L1/L2/L3、计划 B 点执行率、方法覆盖回执。
7. 用户语言缺陷（persona+目标+入口+实际/预期）、双口径统计、风险接受；TECH-OBS 单列。
8. 路由、需求、不变量、数量对账。
9. 残留数据与清场：cleanup-list 终态汇总（CLEARED/RESIDUAL 条数）、残留对象与建议处置、验证证据。
10. 缺陷集群、下轮建议、未覆盖和残余风险；下轮建议按递单格式（去向=生成侧/playbook/fixtures/工程；类型；内容；来源证据）并同时写入跨轮待办。
11. 场景完成表。
12. 入口证据表；UI PASS 主证不足直接 INTERIM。
13. G0/SBTM 记录。
14. 基础覆盖度量三行；启用 coverage profile 时另列必需格归格率、计划子用例执行覆盖率/闭合率、高风险未覆盖格、孤儿证据数与探索转化债务。机算优先，工具缺失按内联公式手工对账并留痕，分母 0 标 N/A+理由，不以派生指标设产品质量及格线。
15. 控件清单与计划操作：同时列 I/P/O/S/G、原始 O/P、O/(P-S)、每个 S/G 的 control_id+证据+归因。S 只收获接受 DEFERRED；外部不可达/未授权/观测限制的未操作项进入 G。FINAL 要 S+G=0 且 O=P；S/G 逐项有合法映射才可达 FINAL-WITH-GAPS；缺证明、无映射、OMITTED/BUDGET_EXHAUSTED 均 INTERIM。执行前未纳入 P 的探索档候选不算缺口，禁止执行后改列抽样或 S。

控件统一按稳定 `control_id` 去重，动作行数不等于控件数：`I`=范围内清单控件数，`P`=执行前锁定的计划操作控件数，`O`=P 中完成有效操作的唯一控件数（计划外操作另列），`S`=P 中获接受 DEFERRED 的唯一控件数，`G=P\(O∪S)`=其余计划缺口的唯一控件集合。必须满足 P=O+S+G，O/S/G 互斥。未授权、不可达、观测受限未操作项进 G 并带对应归因，不得挤入 S。清单覆盖率=已落 AC/N/A 的唯一控件数/I；操作率同时展示原始 O/P 与 `O/(P-S)`，分母 0 标 N/A+理由，不得只展示扣除后的 100%。DOM、a11y、视觉按稳定键合并，a11y 只提供差集线索。

### 5.4 交付物闭环矩阵

每个交付物按五维闭环：产生条件、必含内容、签发前闸、消费者与去向、终态/退出。矩阵逐条覆盖 §1 树（同族产物可合并成行，但每个条目的产生条件必须在行内写明）；新增产物必须同时补行；缺任一维、或「签发前闸」不能解析到真实闸项（§5.2 项号、自检号、§4.7、defect-classification §6）即视为未闭环。

| 交付物 | 产生条件 | 必含内容 | 签发前闸 | 消费者与去向 | 终态/退出 |
|---|---|---|---|---|---|
| `execution-log.md` | 一切执行 | 环境闸、授权快照引用、对账卡、执行模式、预算、断点、逐 AC、当前判定表（§4.6 字段）与历史 Run 表、造数与恢复、逻辑四态 | §5.2-1/15；自检 #21/#25/#26 | 报告（当前判定、一致性闸）、恢复（断点）、审计 | 随 CLOSED 冻结；只追加不改写 |
| `defects.md` | 一切执行 | 已定性/待定性/统计/风险接受/阻塞项、十段式副本、复现记录（含复测段） | defect-classification §6 自检闸 1 至 10 | 报告第 2 节；跨轮台账（十段式唯一事实源） | 随 CLOSED 冻结、只追加；缺陷自身的 发现→定性→修复→复测→关闭 是产品闭环（defect-classification §4 状态机），裁定回写台账 |
| `final-report.md` / `interim-report-<date>.md` | 三态判定；final 与 interim 二选一 | 共同：结论可用性与图标计数、当前判定表、重签头（有复测时）；final 另含报告状态、未触核验、总览/域/维度、对账、残留、结论；interim 另含未触/预算/证据缺口、未关闭治理事件、补测任务单、final 暂缓原因 | 三态共同前置、§4.7 一致性闸、结论可用性、自检表 | 操作者/产品/负责人；发布决策 | 签发即 CLOSED；重签逐次追加；风险接受/回灌为后续独立闭环 |
| `coverage-audit-<date>.md` | DOC-only 或独立审计 | 范围与来源、需求四桶与路由对账、已核/未核清单（未核项带去向）、审计结论 | §5.2-13 | 操作者；未核项→跨轮待办 | 已核/未核；未核项进跨轮待办，不参与 UAT 三态 |
| `defect-ledger-<date>.md` | 有台账义务 | 带日期后缀的全量快照、来源横幅、本轮状态迁移 | §5.2-8/9 | 下轮生成（修复状态/首现时间/编号）；复测回写重建源 | 快照冻结；活源走状态迁移 |
| `evidence/`（含 manifest） | 一切执行 | 判定同时刻证据、失败记录、manifest | §5.2-3/5；自检 #19 | 报告主证、一致性闸、复验索引 | 随 CLOSED 冻结；事后补证单独标记 |
| `imports/`、`exports/` | 有上传/下载 | 原件 + 五要素清单 | 自检 #19 | 报告传输清单；审计 | 随 CLOSED 冻结 |
| `obs/contract.md` | 仅 PARALLEL_UNATTENDED | §6.1 十二字段（外部待办只写指向跨轮待办的指针） | 自检 #21（并行双空） | 接管/恢复 | CLOSED 后冻结 |
| `obs/control-matrix.json` | 有 UI 涉验页 | 清单控件 I、计划操作 P、完成 O、获接受 DEFERRED 的 S、缺口 G，逐控件稳定 control_id 与操作后观察 | §5.3-15；自检 #17 | 报告控件节（P=O+S+G 与主证覆盖） | 随 CLOSED 冻结 |
| `obs/results.json` | 采用机算文件时 | 覆盖三度量与派生指标的输入分母/分子、公式版本、生成时间；与报告数值同源同值 | §5.3-14；自检 #15–16 | 报告度量节 | 随 CLOSED 冻结 |
| `cleanup-list.md` | 有造数/清场债务 | 对象、前缀、归属、创建时间、清场动作、风险、状态、验证证据 | §5.2-12 | 报告 §5.3-9；残留→跨轮待办 | 签发前执行并回读验证；CLEARED 或 RESIDUAL（原因+风险+建议处置，且已登记待办条目） |
| `coverage-table.md` | 任务书要求或 profile 启用 | 需求对账、Cell/Case、Run 主表/明细、派生度量、未覆盖债务 | §5.2-11 | 报告审计节 | 随 CLOSED 冻结 |
| `backlog.md`（固定路径）或跨轮台账「跨轮待办」节 | 存在未关闭的补测任务单/未触项/待裁定/治理事件/未签风险接受/残留/递单 | 每条：条目 ID、类型、关联 AC/DEF、前置、负责人、期限、触发器、状态与关闭事件、来源轮次 | §5.2-14 | 下轮生成逐条承接（映射表）；新轮执行按关闭事件回写 | 条目 OPEN→关闭，只由对应关闭事件触发（见下表）；无待办不建文件，报告头声明「无」 |
| `appendix/`、`tooling/`、`exploration/` | appendix：有被替代阶段报告或扩展清单时；tooling：用脚本时；exploration：有 G0/SBTM 记录时 | 扩展与清单、脚本快照、G0/SBTM 记录 | §5.2-2/4/6 | 报告附录 | 随 CLOSED 冻结 |

**跨轮待办规则**：

- 收口前把所有未关闭项写入跨轮待办：补测任务单（六类 BLOCKED 相关）、未触项、待裁定（⏸️ 与待定性缺陷）、治理事件（⚠️/❓/🚫）、未签风险接受、残留数据、下轮建议递单。待办条目是**执行缺口与裁定需求**：它决定下轮范围（必须承接），不是历史缺陷内容或分布（不决定加钻深度，加钻仍只由 PRD+十一维+现行侦察推导）；待裁定条目只带缺陷编号与待裁定点，不带历史缺陷内容。
- 载体与路径：有跨轮台账时写其「跨轮待办」节；无台账义务、或台账活源不可达/不可写时写固定路径 `backlog.md`（报告根上一级，任务书头部声明，全项目唯一、只追加）；轻量模式直接写台账节。两者都是台账类活文档，须独立成文件、不并入报告；报告头部声明实际路径。发现多份时合并对账：以任务书声明的一份为准，其余文件中仍 OPEN 且条目 ID 不在其中的条目迁入并保留来源轮次，原文件首行留「已迁入 <路径>」指针。
- 写入与关闭都属 L1（本轮对象的状态迁移）：写入在收口前完成；关闭只由对应关闭事件触发，由新轮执行方在收口时按任务书内联的承接映射表逐条回写。任何条目不得因「新轮结束」「已读过」「不在本书范围」自动关闭；仍 OPEN 的原样保留并更新状态说明。

| 条目类型 | 关闭事件 | 回写依据 |
|---|---|---|
| 补测任务单、未触项 | 承接它的 AC 在新轮已有当前判定并完成回写四件套：✅/❌ 关闭；⛔ 不关闭，保留并更新归因 | 当前判定表 + 重签头 |
| 待裁定 | 裁定落定并回写台账（转已定性 DEF 或「非缺陷」） | 裁定留痕字段（裁定人/日期/依据/去向） |
| 治理事件（⚠️/❓/🚫） | 新任务书签发时已解决（附条款或修订证据），或维护人确认修复 | 任务书头部承接摘要 |
| 未签风险接受 | 接受或拒绝签署、操作者撤销；期限到期不是关闭事件 | 台账条目状态/接受人/签署日期 |
| 残留数据 | 清场完成并回读验证（CLEARED），或残留被风险接受签署 | cleanup-list 验证证据 |
| 下轮建议递单 | 被承接为 AC，或接收方（生成侧/playbook/fixtures/工程）登记接收 | 承接映射表或接收记录 |

- 下轮生成必须逐条承接，承接方式只有四种：**新 AC**、**⛔ 挂链**、**显式 N/A+理由**、**范围外·保持 OPEN**。N/A 理由只接受三类：需求已撤销或变更（附 PRD/设计条款）、已被本书其他验收点覆盖（附 AC-ID）、裁定人书面关闭（附裁定人与日期）；「不在本书范围」不是 N/A 理由，必须走「范围外·保持 OPEN」且条目不关闭。全域轮没有「范围外」出口。只写在本轮报告里的待办视为未交付。

**清场规则**：清场属 L1（本轮对象），签发前执行并以权威源回读验证；无法清场的逐项记 RESIDUAL（原因/风险/归属/建议处置），同时进报告 §5.3-9 与跨轮待办（条目类型=残留）；不得清他人数据。

**风险接受规则**：清单每项带状态（未签/接受/拒绝）、接受人与签署日期，写入台账条目；期限到期不是终态——到期未签按「未接受」显著展示、条目保留在跨轮待办，唯一出口是签署或操作者撤销（留痕）。不阻塞本轮 CLOSED。

**保底报告规则**：报告根不可写时直接回复最小报告（三态恒为 INTERIM、结论可用性 RETEST_REQUIRED）并注明落盘失败；执行仍 CLOSED，但报告只是**临时结论**，补落盘前不得作为复测回写或下轮承接的依据。补落盘必须有持久载体，按顺序取第一个可行项：

1. 任一已获准位置可写（跨轮台账、缺陷队列、启动指令授权的目录）→ 先在该位置落一行 `backfill-pending` 指针（报告根、轮次、聊天回复时间、未关闭项摘要），并在跨轮待办登记「补落盘」条目。
2. 全部不可写 → 回复中声明「本轮以临时结论收口，待办未交付」，由操作者在下轮启动指令携带；下轮开局对账卡必填「上轮聊天保底报告=无/有（来源=指针位置或启动指令）」，为「有」时先补落盘该报告与对应 execution-log 再执行任何 AC，补落盘时间记入报告头，随后关闭对应待办条目。

两者都没有时，该轮结论视为丢失，下轮不得引用。

## 6 自主长任务内核与并行扩展契约

### 6.0 模式边界与共享状态机

- SINGLE_WRITER（默认）：单写者短任务与长任务同权，execution-log 始终含逻辑 READY/WAITING/BLOCKED/DONE、当前步骤、下一动作、解除条件、resumeAfter、一次性收判、超时、预算、副作用和证据；PREFLIGHT 必含开局授权对账卡（无卡不进 RUNNING，见 authorization-and-autonomy.md §5）；不创建 obs/contract，不携带租约/CAS/fencingToken。长窗在同任务/授权内原地续跑，不另出书、不重复请示。最小停止链=当前动作完成或最小作用域 BLOCKED→继续下一独立项→全部计划产品 AC 为 DONE/BLOCKED 且无待续/可执行独立项→REPORTING→CLOSED。
- PARALLEL_UNATTENDED：仅实际并行写者或外部接管时启用租约、CAS、fencingToken、分片归并与触发器迁移；长窗本身不是启用理由。任务书只冻结实际所选模式。

```text
PREFLIGHT → RUNNING ⇄ WAITING
PREFLIGHT/RUNNING/WAITING → GLOBAL_NO_GO → REPORTING → CLOSED
RUNNING/WAITING → BUDGET_EXHAUSTED → REPORTING → CLOSED
RUNNING/WAITING ──收判完成且 READY=0、WAITING=0──→ REPORTING → CLOSED
REPORTING ──报告落盘失败──→ CLOSED（聊天版 INTERIM，临时结论；补落盘载体见 §5.4 保底报告规则）
```

WAITING 解除未判→READY，收判完成→DONE，失败/超时→BLOCKED；携带 WAITING 不得 CLOSED。WAITING 只用于系统事件；不得为等待操作者答复登记 WAITING——授权、确认、裁定一律异步请求并按默认替代继续（见 authorization-and-autonomy.md §1）。活动 WAITING 必须有一次性收判、可验证解除事件与超时处置；收判安排只有本轮无 WAITING/长窗项才可为 N/A。无法安排收判时立即转有归因 BLOCKED，继续其他 READY 或出 INTERIM，不得保持无出口 WAITING。进入全局支路先把剩余 READY/WAITING 逐项转有归因 BLOCKED。DONE 仅含 ✅/❌/PARTIAL/⏭️/⏸️，已判数=DONE+BLOCKED。

当前动作受阻后：保全证据→判定最小作用域→登记原因/依赖→写断点→移动队列→选择下一个 READY。READY 内先关键业务目标与高风险，再按任务书旅程次序；不得沿原路径空转。READY/WAITING 均空才进入 REPORTING。

### 6.1 契约字段

`obs/contract.md` 仅在 PARALLEL_UNATTENDED（实际并行写者/外部接管）时创建，至少包含：

1. **登记写者与租约**：writerId、leaseEpoch、fencingToken=leaseEpoch、acquiredAt、leaseExpiresAt、heartbeatAt；过户使用原子锁/等效 CAS，所有主状态写入必须校验当前 fencingToken。
2. **状态唯一事实源**：本报告树状态表路径；并行执行者可写分片日志，只有当前合法写者归并主状态。
3. **运行状态与进度**：PREFLIGHT/RUNNING/WAITING/REPORTING/GLOBAL_NO_GO/BUDGET_EXHAUSTED/CLOSED、各队列数量、已判/总数；进入 REPORTING/CLOSED 前 READY=0 且 WAITING=0。
4. **未登记判定清单**：初始空，判定当回合登记并划除。
5. **四队列明细**：READY/WAITING/BLOCKED/DONE；每项见 §6.2。
6. **任务与下一拍**：目的、验收信号、下一动作、风险优先级。
7. **闸门与红线**：三层授权快照引用、撞车红线、允许写入位置。
8. **预算**：全局/场景/AC/路径上限、已消耗、墙钟截止、报告预留。
9. **用例间基线**：仅校验会影响下一场景证据或状态的在途、pending ask、队列和数据基线；无关偏离登记后不得阻塞。
10. **最后新鲜观察与恢复点**：权威源、时间戳、证据路径、最近完整日志序号。
11. **收判安排**：一次性 triggerId、resumeAfter、解除条件、超时处置；仅无 WAITING/长窗项时可 N/A。
12. **报告状态与外部待办指针**：报告路径/签发时刻；风险接受、经验回灌单独标记，不参与执行 CLOSED 判定；外部待办只写指向跨轮待办的路径指针，不在本契约内另列条目（防双源）。

### 6.2 每个未完成 AC 的断点字段

| 分组 | 必填字段 |
|---|---|
| 标识与状态 | AC-ID、queue、scope、currentStep、intent、acceptanceSignal |
| 依赖与解除 | dependencies、blockCause、releaseCondition、resumeAfter |
| 重试与观察 | attemptCount、retryLevel、lastObservation、budgetUsed |
| 副作用与对账 | sideEffectIds、idempotencyKeys、dataBaseline、reconciliationSource |
| 后续与登记 | nextAction、evidenceRefs、unregisteredJudgements |

恢复顺序：读租约和最近完整记录→以 CAS 获取写者权和新 fencingToken→枚举全部 pending triggerId 并迁移/重建一次性收判→向权威源核对 `sideEffectIds` 与数据基线→再决定续作/跳过/重放→更新四队列。无法证明副作用是否发生时，禁止盲目重放不可逆动作；无法迁移触发器时不得假称接管成功，受影响 WAITING 转 BLOCKED，恢复完整性缺口按 INTERIM 处理。

### 6.3 写者失效接管

- 写者必须续租；租约过期且心跳/进程权威观察证明失效后，其他载体可按原子锁取得新 `leaseEpoch=fencingToken`。
- 接管必须枚举所有 pending triggerId，验证目标、契约路径和 epoch，迁移或重建一次性收判后再更新契约；旧收判包先读当前契约并安全重登记，不得因旧 epoch 直接丢弃唯一唤醒，也不得重复执行已核副作用。
- 旧写者恢复后携带旧 fencingToken 的写入必须拒绝，先读新契约再作为分片写者加入。
- 无原子锁能力时不得多写者并写主状态；采用单写者加只追加分片日志，并在保底报告中声明接管能力缺口。
- 无法安全接管或迁移触发器→受影响 WAITING 转有归因 BLOCKED，出 INTERIM 保底报告；任何接管都不得成为无限等待理由。

### 6.4 四件套与收判包

- **回合收尾四件套固定定义**：①进度对账 ②判定登记清零 ③断点与四队列更新 ④一次性收判触发器或 N/A。回合收尾语境下所有文档只使用这一口径；§4.7 的「复测回写四件套」是另一组，全文须带「复测回写」限定词，不得省称为「四件套」。
- 收判包字段：triggerId、探针标识、期望判定要素、台账写入模板+路径、契约路径、leaseEpoch/fencingToken、resumeAfter、前置状态快照（可选）。旧包到期先读当前契约并请求安全重登记，不得静默丢弃或重复执行。
- 收判回合零上下文也必须能完成权威复核、判定、登记和四件套；无长窗项时不得为凑件创建常驻巡逻。

## 7 常见错误

| 错误 | 正确做法 |
|---|---|
| 因命名、断链或缺文件而不出报告 | 记录合规性偏差并出 INTERIM 保底报告 |
| 把 OMITTED-PENDING 清完才允许 INTERIM | PENDING 只阻止 FINAL 系；INTERIM 带任务单即可 CLOSED |
| 把 CLOSED 当产品通过或风险已接受 | 分开记录执行、报告、接受、回灌四层状态 |
| 并行会话无接管地等待唯一写者 | 使用租约、fencing token 与分片日志 |
| 恢复时直接重复未完成的有副作用动作 | 先查副作用 ID 与权威状态 |
| 无原子锁仍多写者并写主状态 | 单写者+分片日志，或出 INTERIM |
| 事后补截图当判定证据 | 标事后补证，不升级原判定 |
| 跨树裸文件名引用 | 使用可达相对路径并标树外 |
| 为凑四件套创建常驻巡逻 | 无长窗时第四件写 N/A |
| 回测只追加 Run、不更新当前判定 | 新基线写 supersedes_run_id，旧基线标 SUPERSEDED；报告只读 CURRENT |
| 复制上一轮报告结论拼成本轮结论 | 报告由当前判定生成；历史 report 只作审计 |
| 报告状态列保留 ○ | 未执行必须转 ⛔/⏭️/移出范围 |
| 把需求四桶的 ⏸️ 桶位或矩阵 ✅/❌/🚫 记号当状态图标统计 | 只统计状态列与登记表 |
| 复测结果只在聊天里报告，台账与报告未更新 | 同回合完成回写四件套，报告头部加重签头 |
| 复测后报告逐 AC 状态与当前判定表或台账不一致 | 过一致性闸；不一致=报告失效，结论可用性 RETEST_REQUIRED |
| 为等操作者答复登记 WAITING、空等或轮询 | 异步请求 + 默认替代路径继续；WAITING 只给系统事件 |
| 缺陷只有一句「复现步骤」，复测时另写脚本 | 判定同时刻写结构化复现记录，复测按同一记录逐步执行 |
| 补测任务单、未触项、下轮建议只写在本轮报告里 | 收口前写入跨轮待办（台账节或固定路径 backlog.md），每条带 ID 与关闭事件，下轮逐条承接 |
| 待办条目因「新轮结束」「已读过」或「不在本书范围」被关闭 | 只由对应关闭事件触发关闭；范围外条目走「范围外·保持 OPEN」 |
| backlog.md 随轮分文件、多份并存 | 固定路径、全项目唯一、只追加；多份时合并对账并在原处留指针 |
| 造了数却没有 cleanup-list，或清场项无终态 | 项项 CLEARED（带验证）或 RESIDUAL（带原因与处置且已登记待办） |
| coverage-audit 的未核项没有去向 | 每个未核项进跨轮待办或显式 N/A+理由 |
| 风险接受清单只列不闭，或把期限到期当关闭 | 状态（未签/接受/拒绝）、接受人、签署日期写入台账；到期未签保留在跨轮待办，出口只有签署或撤销 |
| 报告根不可写时只在聊天回了最小报告，事后不补落盘 | 先落 backfill-pending 指针与待办；全部不可写时由操作者在下轮启动指令携带，下轮先补落盘并在头部记时间 |
| 新增产物但不补闭环矩阵 | 产物进 §1 树必须同时补 §5.4 行，五维缺一或闸不能解析即未闭环 |
