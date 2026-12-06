# 执行控制正样例（虚构）

- 执行模式：PARALLEL_UNATTENDED，因实际并行写者+外部接管而启用扩展契约；单纯多回合/长窗仍使用 SINGLE_WRITER 基础内核。
- 执行就绪：READY_TO_EXECUTE（本样例无门槛项，含下方简化 AC 表，演示执行控制条款）；图标计数=按任务书 §3 状态列与登记表统计。
- 拟人身份：归档员为完成票据归档，从待发清单连续执行选择→复核→提交→详情回显；最终给出完成/失败/受阻定性结论。
- DOC/AUDIT 只在独立覆盖审计区，不进产品 AC、场景矩阵或需求验证分子。
- 缺陷摘要包含 persona+业务目标+真实入口+实际/预期结果；控制台/日志先记 TECH-OBS，关联入口失败才形成 UAT ❌。
- 冻结快照哈希：`<hash>`；运行时规范外部依赖=0。
- Execution-Contract：writerId、leaseEpoch、fencingToken=leaseEpoch、acquiredAt、leaseExpiresAt、heartbeatAt、状态源、未登记判定、READY/WAITING/BLOCKED/DONE、预算、新鲜观察、一次性收判、报告字段。
- 断点完整字段：AC-ID、queue、scope、currentStep、intent、acceptanceSignal、dependencies、blockCause、releaseCondition、resumeAfter、attemptCount、retryLevel、lastObservation、budgetUsed、sideEffectIds、idempotencyKeys、dataBaseline、reconciliationSource、nextAction、evidenceRefs、unregisteredJudgements。
- 收判包完整字段：triggerId、探针标识、期望判定要素、台账写入模板+路径、契约路径、leaseEpoch/fencingToken、resumeAfter、可选前置状态快照。
- 接管：CAS 新 epoch→枚举并迁移 pending triggerId→权威源核副作用→续跑；旧包安全重登记；无法迁移则相关 WAITING 转 BLOCKED 并出 INTERIM 保底报告。
- 授权：三层——L1 任务书自带授权=只读导航、指定测试对象写入（前缀内）与报告根写入、清场本轮对象，启动即生效先干后记；L2 专项确认=优雅重启（具名对象+窗口+在途检查+恢复方式），不确认不执行；L3 恒定禁止=secrets 明文（仅提供方受控注入）、裸杀、共享删除；开局先出授权对账卡。
- 阻塞：按 ACTION/AC/SCENARIO/DOMAIN/GLOBAL 取最小范围；凭据失效只移动相关 AC 至 BLOCKED，独立 READY 继续。
- 有限归因：两次无进展后换层、换路径并达到单项预算，且有原始错误/时间戳/步骤记录，可判 UNREACHABLE；观测失败有原始错误或结构化尝试记录，可判 OBSERVABILITY_BLOCKED。
- 预算：全局耗尽先把剩余 READY/WAITING 逐项转 BUDGET_EXHAUSTED，确认 READY=0、WAITING=0，再出 INTERIM 并 CLOSED。
- 迟发依赖：记录影响与解除条件，聚合通知，不打回整书。
- Final-Report-Gate：FINAL、FINAL-WITH-GAPS、INTERIM 分支分别核验；格式失败仍签保底报告。
- 状态反例：自主全 ✅ 且 READY=WAITING=0、无 ⏸️/BLOCKED/控件缺口→FINAL；任一 MACHINE PARTIAL→INTERIM；⏸️ 缺待定性/默认建议→INTERIM。
- 控件反例：S/G>0 不得 FINAL；每项必须有稳定 control_id、证据和合法归因；外部不可达 UI 未操作项进 G，可 FINAL-WITH-GAPS，不因 O<P-S 自动 INTERIM。
- 四件套：进度对账、判定登记清零、断点与四队列更新、一次性收判或 N/A。

## 简化 AC 表（§3）

| AC-ID | 入口 | 操作 | 预期 | 主证 |
|---|---|---|---|---|
| AC-DEMO-001 | [UI] | 新建→保存→详情 | 详情回显新票据 | 判定时截图/DOM |
| AC-DEMO-002 | [MACHINE] | 读取公开机器回调契约 | 返回当前票据状态 | 调用方契约响应与关键字段 |

## 任务书忠实执行正例（§32 不得误伤）

- AUDIT-STATIC-001（合法 DOC）明确指定静态核对 argv 声明行与各分支行号；执行以只读源码和行号对账为证，未虚构动态调用，结果=已核。若为 MIXED，产品 AC 与 AUDIT 链接拆开，产品判定另有合法 persona 入口主证，TECH-OBS 不计 UAT 缺陷或产品 PASS。
- 预声明辅证/TECH-OBS：按任务书注入 resolve/reject/throw，分别调用并记录 true/false/false、spy 计数与动作后日志，证据落 evidence/；若用于产品 AC，另附真实 UI 主证，或由公开机器契约调用方以自身凭据取得契约响应与内容断言，内部 spy/log 不单独作产品主证。
- Pairwise 只减少普通组合输入；全部计划 AC 均有终态或合法归因；场景基本流、适用备选/异常+恢复和必需 Cell 均已执行，未选组合入残余风险。
- 外部系统不可用项如实记 BLOCKED=UNREACHABLE 并附有限努力证明，未写成已执行；其他独立旅程继续。
- OMITTED 项逐条记录原操作与未做原因；补做尝试=未尝试（执行偏离），无法补做依据=N/A（条件和预算仍具备，无外部阻碍），不伪造原因；外部原因已改归对应 BLOCKED 类。
- UI PASS 的该形态主证（GUI=截图/DOM，TUI/CLI=终端读屏/输出，人类 API=调用方可见响应+最终业务结果）在判定时落 evidence/<AC-ID>/，报告主证引用可反查；G0 四栏笔记、独立 DOC AUDIT 与指定产物均完成或逐项合法归因。
- 全义务对账含 AC/Case、场景流、G0、DOC、清场、指定产物与完成准则；任何义务未执行且未合法归因均 INTERIM+RETEST_REQUIRED+UNCLOSED，不以 AC 有状态冒充任务书完成。

| 义务 ID | 原文锚 | 计划动作 | 实际动作 | 实际结果 | 证据 | 状态/偏差 |
|---|---|---|---|---|---|---|
| AC-DEMO-001 | §3 AC-DEMO-001 操作列 | [UI] 新建→保存→详情 | 真实点击并逐键输入 | 详情回显新票据 | evidence/AC-DEMO-001_save.txt | ✅ |
| FLOW-S1-BASIC | §0 S1 基本流 | 选择→复核→提交→详情 | 同一 persona 连续走到详情 | 回调未返回，详情待确认；未宣称整体完成 | evidence/FLOW-S1-BASIC.txt | BLOCKED=UNREACHABLE |
| G0-001 | §6 G0 20min | 四栏自由探索 | 20min 真实探索并记录 | 观察/疑问/缺陷/覆盖齐 | exploration/G0-four-column-notes.md | ✅ |
| AUDIT-001 | 附录 B AUDIT-001 | 文档与代码对账 | 只读对账并登记 | 已核，不进产品分子 | coverage-audit-2026-01-02.md#AUDIT-001 | 已核 |
| AC-DEMO-002 | §3 AC-DEMO-002 操作列 | 读取机器回调结果 | 两次无进展后换层、换路径并达单项预算 | 指定动作未完成，未形成有效产品判定；尝试记录保留 | evidence/AC-DEMO-002_callback.txt | BLOCKED=UNREACHABLE |
| ART-REPORT-001 | §9 指定报告与 execution-log | 生成报告、日志与全义务对账表 | 已生成并可反查 | 指定产物齐 | final-report.md；execution-log#obligations | ✅ |
| DONE-CRITERIA-001 | §5 完成准则 | 对账、三态判定、待办与收口回执 | 已逐项登记 | GAPPED，缺口 1 项；无未登记执行偏差 | execution-log#closure | ✅ |
| CLEAN-001 | §2.5 清场义务 | 清理本轮测试票据并回读 | 测试票据已清理 | 无本轮残留 | cleanup-list.md#CLEAN-001 | ✅ |
