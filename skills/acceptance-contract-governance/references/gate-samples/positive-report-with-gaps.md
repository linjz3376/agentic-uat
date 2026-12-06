# 执行报告正样例（虚构）

报告头：任务=GAP-DEMO（=轮次 ID）；运行状态=CLOSED；报告状态=FINAL-WITH-GAPS；环境=UAT/构建 <build>；执行模式=PARALLEL_UNATTENDED；输入=GAP-DEMO@<criteria-hash>｜启动指令=按任务书执行｜环境与构建=UAT/<build>｜账号角色别名=<角色别名>｜台账快照=2026-01-02｜承接条目=无｜上轮保底报告=无；无授权偏离；结论可用性=CONCLUSION_USABLE；图标计数=✅ 1/❌ 0/◐ 0/⏭️ 0/⏸️ 0/⛔ 1/👀 0/❓ 0/⚠️ 0/🚫 0/📝 0/🔧 0；轮次门禁=通过 10/未过 0；轮次闭合状态=GAPPED；跨轮待办=无。

## 第一节：关键旅程结论

| persona | 业务目标 | 实际连续路径 | 结论 | 用户可见结果 | 主证 |
|---|---|---|---|---|---|
| 归档员 | 完成票据归档 | 选择→复核→提交→详情 | 受阻 | 回调未返回，详情保持待确认 | evidence/AC-DEMO-002_callback.txt |

## 第二节：用户语言缺陷与残余风险

无已定性用户缺陷。残余风险=机器回调尚未验证，待定性与接受状态不影响本报告签发。

## 第三节：审计与执行状态

- 报告状态：FINAL-WITH-GAPS
- 运行状态：CLOSED
- READY=0；WAITING=0；DONE=1；BLOCKED=1；AC 总数=2；DONE+BLOCKED=2
- BLOCKED=1；OMITTED=0；BUDGET_EXHAUSTED=0
- UI PASS 主证覆盖：1/1

任务书全义务对账表：

| 义务 ID | 原文锚 | 计划动作 | 实际动作 | 实际结果 | 证据 | 状态/偏差 |
|---|---|---|---|---|---|---|
| AC-DEMO-001 | §3 AC-DEMO-001 操作列 | [UI] 新建→保存→详情 | 真实点击并逐键输入 | 详情回显新票据 | evidence/AC-DEMO-001_save.txt | ✅ |
| FLOW-S1-BASIC | §0 S1 基本流 | 选择→复核→提交→详情 | 同一 persona 连续走到详情 | 回调未返回，详情待确认；未宣称整体完成 | evidence/FLOW-S1-BASIC.txt | BLOCKED=UNREACHABLE |
| G0-001 | §6 G0 20min | 四栏自由探索 | 20min 真实探索并记录 | 四栏笔记齐 | exploration/G0-four-column-notes.md | ✅ |
| AUDIT-001 | 附录 B AUDIT-001 | 文档与代码对账 | 只读对账并登记 | 已核，不进产品分子 | coverage-audit-2026-01-02.md#AUDIT-001 | 已核 |
| AC-DEMO-002 | §3 AC-DEMO-002 操作列 | 读取机器回调结果 | 两次无进展后换层、换路径并达单项预算 | 指定动作未完成，未形成有效产品判定；尝试记录保留 | evidence/AC-DEMO-002_callback.txt | BLOCKED=UNREACHABLE |
| ART-REPORT-001 | §9 指定报告与 execution-log | 生成报告、日志与全义务对账表 | 已生成并可反查 | 指定产物齐 | final-report.md；execution-log#obligations | ✅ |
| DONE-CRITERIA-001 | §5 完成准则 | 对账、三态判定、待办与收口回执 | 已逐项登记 | GAPPED，缺口 1 项；无未登记执行偏差 | execution-log#closure | ✅ |
| CLEAN-001 | §2.5 清场义务 | 清理本轮测试票据并回读 | 测试票据已清理 | 无本轮残留 | cleanup-list.md#CLEAN-001 | ✅ |

| AC | 状态 | 归因 | 有限努力证明 | 影响 | 解除条件 |
|---|---|---|---|---|---|
| AC-DEMO-002 | BLOCKED | UNREACHABLE | 两次无进展、已换层和换路径、单项预算达到；附原始错误 | 仅机器回调点未验 | 回调测试端点恢复 |

保底报告能力：产物命名或链接失败时仍签发 INTERIM；风险接受 pending 不撤销本报告。
