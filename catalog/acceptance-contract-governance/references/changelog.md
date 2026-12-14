# Changelog — acceptance-contract-governance

> 仅保留近期版本与里程碑摘要；完整沿革见 git log。

## 1.15.6 真实执行与可见窗口实证批（与 SUA 3.15.6 同步）

- **真实执行事实链与严格依书**：在主文、双模板与自检中内联「任务书步骤→persona/账户→真实入口动作→当刻观察→原始主证→判定」，生成期入口实证不抵扣当轮执行；逐步/分支/子项留证，终态不反推中间过程，跨 AC 复用对象与状态，工具切换、重登、采证和局部排障均不构成中断或请示理由。
- **可见窗口探针与主证口径收紧**：任务书要求开局、换驱动与重连实证交互会话、窗口、当前画面、最小可逆可见回显及判定截图，`headless=False` 不再算证据；覆盖公式改为有显示环境 GUI 必须留关联探针的渲染截图，DOM/NET/接口响应仅辅证。执行期发现旧判据时原 AC 落 `⏸️ HOLD`，新版检查只列补充观察，不临场改 PASS。

## 1.15.5 收口打磨批（与 SUA 3.15.5 同步）

- 同步 SUA 3.15.5 三项收口：在 `assets/task-instruction.md` §6 补「首轮初判基线快照」格式（`BASELINE <日期时间> | 状态计数 | 摘要`，只读不覆盖）；在执行手册 `⛔` 条目补「客观理由须逐字对应任务书明示不可行前提，不得以主观预判代替尝试」；正文与模板不新增章节，全部增量收敛在既有条目内，抵消 1.15.4 体量正增长。

## 1.15.4 拟人长链与推敲论证校准批（与 SUA 3.15.4 同步）

- **拟人、长链与自主决策表述校准**：同步 SUA 3.15.4，在主文、双模板与执行标准中明确「场景旅程为主线、AC 队列为覆盖索引」，以单行续接锚点支撑换载体、重登与中断恢复；拟人强调真实入口、输入语义与反馈观察，不等同机械逐键，非幂等写不得盲点重试；自主排障不得修改冻结判据、入口或范围。
- **竞争假设与状态边界闭合**：任务书内联「有效判据—前置—操作—权威观察」论证链；新版判据须同入口重验后才可改 PASS，存量仅作归因线索；FAIL、HOLD、BLOCKED、PARTIAL 分指行为不符、判据冲突、执行或观察未完成、证据或子项不全，三路径不再形式化适用于已有权威失败结果的场景。

## 1.15.3 首轮准确性与反面证明强化批（与 SUA 3.15.3 同步）

- **多版本文档防踩旧坑**：在 `SKILL.md`、`source-reconciliation.md`、`self-check-gates.md` 确立「多版本文档存在字段或规则迭代时，以最新业务版本为主判据并在冲突表注明旧文档已过时」，从源头杜绝把旧版废弃字段写进 AC 预期。
- **同步内联 SUA 3.15.3 首轮高准确度纪律**：在 `assets/task-instruction.md` §5/§6 完整内联「判 `❌ FAIL` 前强制四步反面证明（环境开关/主体污点+冷热缓存、最新版文档+源码对齐、存量数据分布、源冲突归 `⏸️ HOLD`）、前端源码辅助排障、G0 后半段 5 项高危对抗快查、失败 AC 数与去重根因缺陷数双口径四桶归类、以及 `execution-log.md` 首轮初判基线快照留痕」。

## 1.15.2 实跑深检打磨批（与 SUA 3.15.2 同步）

- **强制先读模板与污染会话隔断**：在 `SKILL.md` §1 与 `self-check-gates.md` 检 5 明确要求动手落笔前必先 `read` 本技能模板（`assets/task-instruction.md` / `project-instruction.md`）及项目 `tests/测试说明.md` / `tests/playbooks/`；若当前会话已含旧任务书/旧报告先提示切换 0 消息空白会话，严禁凭记忆仿写旧官僚骨架（三本账/RG 门禁/多批次退场/`PAUSED_AT_TURN`）。
- **测试设计与执行内联细账防漏**：明确 `[MACHINE]` 主证只认契约响应（页面截图放辅证不混写）、日期/数值区间必测倒置越界、写操作域补测双击防重/写并发；在 `assets/task-instruction.md` §5/§6 同步内联 SUA 3.15.2 全部 4 条打磨（禁收尾拼写 `{note:...}` 占位 JSON 与 `[UI]` 挂接口 JSON、存在任何 `◐ PARTIAL` 禁标 `FINAL-WITH-GAPS`、`defects.md` 逐条必备用户摘要与可复现步骤、免鉴权主体排多余 token 坑与冷热缓存对照）。

## 1.15.1 不要中断与多维思考硬核强化批（与 SUA 3.15.1 同步）

- 同步 SUA 3.15.1 从真实项目排障沉淀出的两条核心执行纪律：在 `SKILL.md`、`assets/task-instruction.md`、`self-check-gates.md`、`pitfalls.md` 与 `skill-interface.md` 内联「执行期极简队列 `.tmp/uat-queue.txt` + `execution-log.md` 单行追加、队列清零前严禁建/改任何报告文件或对平总计数、干净独立会话执行、内置浏览器瞬断立即切 Playwright 有头可见窗口」以及「多维思考五招（穿透假绿、三路径破假阻塞、横向五面发散、推敲复核再定性、单终点死磕到底）」。

## 1.15.0 回归实战内核重塑批（与 SUA 3.15.0 同步）

- **回归 `1.5.33` 精锐实战骨架（85% 业务主菜 + 零早退诱因）**：空白任务书模板 `assets/task-instruction.md` 压实至约 3,900 字纯业务+干活骨架，内联「执行到底唯一完工终点」（全部可执行项测完留证后一次性出终报），彻底移除任何诱导中途签发半成品报告、每批停顿汇报或请示是否继续的条款。
- **保留并固化 5 条真战力**：先深读正文在 `.tmp/` 建六类规格单元独立 `REQ-ID` 底稿（不塞进正文）+ 颗粒度四维独立分母 + 双向抽样反查、AC 表 1 列逐行写实入口实证（零「其余同构」）、可见窗口载体优先（有显示环境禁静默无头）、开局一次清障广域前置 + 测试环境默认放权、失败复核与「结论仅在已测范围内成立」声明。
- **彻底退役 4 份官僚规范与 25 份官僚样例**：删除 `assets/parallel-unattended-appendix.md`、`references/icon-governance.md`、`references/terminology.md`、`references/provenance-gate.md` 与 25 份行政治理样例，下线 Cell/Case/Run 归格、13 图标枚举、六值就绪、RG1–RG10、五种结束/`driver`/`STOP_GATE`、三本账与 9 列替代链；交付前自检精简为 5 项直白硬检 + 8 份精锐回归样例。

## 1.14.2 两阶段硬隔离封口批（与 SUA 3.14.2 同步）

- 同步 SUA 3.14.2 两阶段硬隔离铁律：在 `SKILL.md`、`assets/task-instruction.md`、`assets/project-instruction.md`、`self-check-gates.md` G4、`skill-interface.md`、`pitfalls.md` 与 `negative-execution-book.md` 焊死「阶段 A（`RUNNING` 纯执行取证）期间 `STOP_GATE` 实算 `READY > 0` 且无四类硬停止时，严禁进入 `JUDGING/REPORTING`、严禁创建 `interim-report` 或写收口回执（违者记 `EARLY_EXIT` 且所签报告作废）」，仅 `READY == 0` 或真实硬停止才解锁阶段 B 集中判定签发。

## 1.14.1 长链物理闸门强化批（与 SUA 3.14.1 同步）

- 同步 SUA 3.14.1 长链物理兜底机制：任务书模板（`task-instruction.md`、`project-instruction.md`）、`SKILL.md` 与 `self-check-gates.md` G4 升级为「B0 强制全清障 + 必物化每 5–10 分钟外部续跑守护（`CLOSED` 删除）+ 回复前停止闸（`STOP_GATE`，`READY > 0` 禁回复）+ 3–5 条 AC/批小步拆分与双防爆架构」。

## 1.14.0 大瘦身与机制重构批（与 SUA 3.14.0 同步）

- **体量减负 70.2%（消除规则通胀与模板复读）**：空白任务书模板 `assets/task-instruction.md` 由 4.7 万字（608 行）压回约 1.16 万字（182 行，每条执行规范全书只写一次、头部从 22 行裁至 7 组核心行）；`self-check-gates.md` 合并退役 37 道重叠细闸为 6 大硬闸（G1–G6）+ G7 偏离基准；`icon-governance.md`、当前判定表（18 列→9 核心列）、`executable-standards.md`、`coverage-metrics.md`、`pitfalls.md` 等同步去复读瘦身。
- **80% 篇幅还给业务主菜**：原子条款台账（`REQ-ID` 六类规格单元）改落 `.tmp/` 工作底稿做推导与双向抽样（不再塞进任务书正文吃掉 40% 篇幅）；取消百行独立「入口举证卡」大表，入口形态与可达实证并入 AC 主表 1 列（零「其余同构」）。
- **协同执行防中断机制**：模板内联 B0 广域前置硬关门、批间禁发阶段总结文本反收尾、长链（≥3 批）优先物化外部续跑 driver、每批开局 2 步仪式（1 秒查会话+清遮罩）与 `tooling/ui-quirks.md` 复用。

## 1.13.17 生成深度与条款台账闭合批（与 SUA 3.13.17 同步）

- 根治「模板先行、文件层浅侦察、自证分母与入口卡省略」造成的生成深度不足：工作流第 1 步前移升级为「需求深读与独立 `REQ-ID` 原子条款台账（覆盖六类规格单元）」，紧接第 2 步场景建模（替代原「先画场景/域格子再解析需求」弱顺序）；`coverage-metrics.md` 新增反自证分母闸与颗粒度四维透明报数；`test-depth-dimensions.md` 确立十一维事前加钻铁律；`self-check-gates.md` 强化 §34 入口举证卡零豁免（N 条产品 AC 必 N 行、禁「其余同构」）并新增 §37「生成深度与条款台账闭合闸」（纯增量，含双向随机抽样反查、未核实假设清单与防结构隐性继承）及配套正反样例 `positive/negative-depth-derivation.md`；模板增 §3.F 落点。

## 1.13.16 全量样例盲区清零批（与 SUA 3.13.16 同步）

- 逐行补读其余 22 份 `gate-samples/` 正反样例，实现两技能 63/63 份文件 100% 精读清零；补齐 `positive-retest-writeback.md` 当前判定表至 18 列、`positive-round-contract.md` 复验任务书批次表与 driver 字段、`positive-execution-book.md` 硬停止四类与非豁免 `⛔` 三关记录，修缮 `coverage-repayment.md`、`coverage-user-order.md`、`negative-execution-book.md` 并全库收紧 `PAUSED_AT_TURN` 触发口径。
- 强化三项执行与设计红线（同版补强）：确立「优先采用可见窗口载体执行」（`carrier_mode=VISIBLE_WINDOW|HEADLESS`，禁有显示环境静默无头，桌面端无无头降级）、禁止批脚本退出码代判与擅删步骤、封堵借口阶段汇报/发现缺陷/询问是否继续的无故中断请示。

## 1.13.15 四主线精读与下沉收口批（与 SUA 3.13.15 同步）

- 聚焦拟人操作、长链任务、自主决策、推敲论证全量精读并校准口径：修复 `coverage-metrics.md` PROHIBITED 误允许授权与结论可用性漏项、`task-instruction.md` / `project-instruction.md` §0.4 硬停止漏三类、§6 场景顺序与 `### 9.3` 错位、模板外链与 `failure_attribution` 漏列；理顺「窗口包」定义与非 PASS 三关分工；清理下沉批自引用与错节名。

## 1.13.14 行业规范对齐批（与 SUA 3.13.14 同步）

- 模板目录迁至 `assets/`；`project-instruction.md` 改为继承 `task-instruction.md` 公共骨架（减 83% 重复）；新增 `evals/` 行为与触发评测基建。

## 1.13.13 维护规程迁出批（与 SUA 3.13.13 同步）

- `maintainer-guide.md` 迁出技能分发目录至仓库 `docs/maintainer-guide.md`。

## 1.13.12 changelog 精简批（与 SUA 3.13.12 同步）

- 两份 changelog 深度精简至千字以内，完整历史留 git log。

## 1.13.11 主文本下沉批（与 SUA 3.13.11 同步）

- 主文本按 10000 tokens 目标下沉（20653→7730 tokens，199→159 行），细则逐字移入 `executable-standards.md`、`source-reconciliation.md`、`self-check-gates.md`，391 分句零丢失。

## 1.13.10 精读润色批（与 SUA 3.13.10 同步）

- 主文本、核心参考与双模板精读润色；更正全域模板交付物闭环登记表节号（9.3→11.3）。

## 1.13.9 文字表述完善批（与 SUA 3.13.9 同步）

- 全库措辞审计与修订；明确「接口契约与端点锚定」；增补术语表「规程自造词」。

## 1.13.0–1.13.8 里程碑（与 SUA 3.13.0–3.13.8 同步）

- 建立纠正回路与非 PASS 论证闸、复现跨轮同步、默认放权与三层授权、轮次契约与交付门禁（RG1 至 RG10）、交付物闭环矩阵、图标治理与当前判定替代链、组合覆盖（Cell/Case/Run）与自包含任务书骨架。

## 1.0–1.12 早期演进

- 确立四活源生成、十一维深度设计、E2E 入口二分与场景建模、29119-3 治理模式与可移植红线。
