# 两技能分工界面

> ACG（生成/治理侧）与 SUA（执行侧）工作范畴单源。

## 1 本质分工与口径所有权

| 维度 | 归属 | 协作口径 |
|---|---|---|
| 使命与交付 | ACG 生成 / SUA 执行 | ACG 把意图变成 80% 聚焦业务主菜的自包含任务书（交付即完成）；SUA 从 PREFLIGHT 到 CLOSED 真实执行产出判定、证据、缺陷与报告 |
| 活源深读、条款底稿与覆盖公式 | ACG（`source-reconciliation.md`、`coverage-metrics.md`） | 先在 `.tmp/` 建独立 `REQ-ID` 六类规格底稿再派生 AC（不塞进正文挤篇幅）；反自证分母+颗粒度四维透明报数+双向抽样；按需 Cell/Case；SUA 执行归格不另造分母 |
| 拟人旅程、可见窗口、B0 与两阶段长链 | SUA（`gui-tui-cli.md`、`runbook.md`、`artifact-conventions.md`） | ACG 内联冻结快照；人类 GUI/TUI 优先可见窗口载体；B0 全清障广域前置并必物化外部续跑守护；**两阶段硬隔离**（阶段 A `RUNNING` 纯执行取证，`STOP_GATE` 实算 `READY > 0` 且无硬停止时严禁进入 `JUDGING/REPORTING` 或写 `interim-report`/收口回执；仅 `READY == 0` 或硬停止解锁阶段 B）；3–5 条小步批次、2 步开局仪式与 `tooling/ui-quirks.md` 复用；`PARALLEL_UNATTENDED` 仅并行/接管时内联 |
| 三层授权与零中断 | SUA（`authorization-and-autonomy.md`）+ 宿主红线 | ACG 在 §2.1 内联快照；默认放权 L1 先执行后记录，L2 确认前置/默认替代/异步请求（重启恒 L2 只认执行前授权），L3 恒禁；RUNNING 禁无故请示与阻塞式提问，WAITING 只给系统事件 |
| 轻量记账、论证闸与三态收官 | SUA（`execution-ledgers.md`、`defect-classification.md`、`artifact-conventions.md`） | 执行中轻量追加判定行，收口汇总报告；三本账逐对象闭合；非 PASS 三关四问；`INTERIM→FINAL-WITH-GAPS→FINAL`、RG1–RG10、派生闭合状态、跨轮待办 `backlog.md` 与轮次索引 `rounds.md`、报告「结论仅在已测范围内成立」声明 |
| 图标与 9 列当前判定 | ACG 主本 / SUA 逐字镜像（`icon-governance.md`） | 任务书 8 图标六值就绪；报告 12 图标结论可用性与闭合状态；9 列当前判定表与 `SUPERSEDED` 替代链，报告只读 `CURRENT` |

## 2 静态快照与一轮接力

- **静态快照协议**：生成时内联 SUA 当前规范（仅限所选模式）并附出处与哈希；运行时只读任务书，禁「以当前版本为准」；宿主更严安全红线优先；产物优先级=SUA 核心约束 > 任务书合法 profile > 默认布局。
- **合法人在回路决策点（仅四类，均为异步不中断）**：L2 专项确认（含整档）、判据冲突裁定、风险接受、下轮意图；报告签发与本轮 CLOSED 不以裁定或签署为前置。
- **一轮接力**：操作者意图 → ACG（`.tmp/` 深读底稿→场景与 AC→双向抽样→冻结任务书，签发即轮次开始登记 `rounds.md`）→ SUA（B0 广域前置硬关门+对账卡→可见窗口按批直推、批间禁总结→轻账落证→三态门禁签发报告与收口回执→未闭项入 `backlog.md`、更新 `rounds.md`）→ 独立后续修复/风险接受/下轮 ACG 逐条承接。
