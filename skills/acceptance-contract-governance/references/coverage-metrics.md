# 覆盖度量口径（唯一权威）

> 本文件是覆盖公式唯一权威源；ACG 内联进任务书冻结快照，SUA 直接使用不另造口径。机算优先，无脚本手工对账留痕，**覆盖公式只统一口径，不设产品质量及格线**（UI 主证 100% 是证据完整性闸，不是产品全通过指标）。

## 1. 条目分层与设计期度量（反自证分母）

先分层：`PRODUCT`（产品行为/用户结果/真实机器契约）进四桶与三度量；`AUDIT`（纯文档/清单核对）用 `AUDIT-ID` 独立记已核/未核，**不进产品四桶、需求覆盖率、未触率或 UAT 三态**；`MIXED` 拆产品 AC 与 AUDIT 链接。

| 设计期度量 | 口径与闸 |
|---|---|
| 需求归宿四桶（仅 PRODUCT） | **覆盖**（≥1 产品 AC 承接）/ **⏭️**（未实现或不适用，带声称出处+侦察证据）/ **⏸️**（源间冲突，进冲突表，任务书 AC 保持 `○` 实测落 `⏸️`）/ **纯未覆盖**（必须=0，出现即返工） |
| 颗粒度覆盖四维（透明分母） | 同时报分子与独立分母（不适用标 N/A+理由）：①**条款覆盖**（已归宿 `REQ-ID`/底稿总数）②**字段与筛选覆盖**（有具体约束断言项/活源抽取总数）③**枚举与状态值域覆盖**（已覆盖值或分组/活源全集数）④**契约参数与响应结构覆盖**（已验证公共头、入参与响应结构项/契约定义总数） |

**反自证分母硬闸**：
- 四桶分母必须来自生成 AC 前先从活源正文抽取的 `.tmp/req-ledger-<topic>-<date>.md` 独立 `REQ-ID` 底稿（不落明文底稿不得宣称「纯未覆盖=0」；底稿留 `.tmp/` 做推导与抽查依据，不塞进任务书正文吃篇幅）。
- 严禁以 AC 1:1 改写充当需求分母（恒得纯未覆盖=0），严禁把十余个字段/筛选项/公共头/枚举打包成 1 条粗颗粒条款，严禁只报负向占比或只列端点 Mapping 掩盖参数与响应结构缺失。允许单条 AC 聚合多个紧密同表单字段断言，但每个被聚合的 `REQ-ID` 须逐条映射到具体 AC 断言，且执行期须逐子项验证留证。

## 2. 执行期基础三度量

| 度量 | 公式 | 分子/分母细则 |
|---|---|---|
| 需求覆盖率 | 本轮实际发生产品验证的 `REQ-ID` 数 / `REQ-ID` 总数 | 至少一个承接产品 AC 实际为 ✅/❌/◐/⏸️ 才计入（`⏭️` SKIP_EVIDENCED、DOC/AUDIT 与全 GATE_BLOCKED 不计分子） |
| UI 证据覆盖率 | 有判定时对应入口主证的 UI PASS 数 / UI PASS 总数 | GUI=截图或 DOM，TUI/CLI=终端读屏，HUMAN_API=调用方响应+业务结果（事后补证不计）；分母 0 标 N/A+理由，>0 且 <100% 必 INTERIM |
| 未触率 | 归因审计后仍为 GATE_BLOCKED 的唯一 AC 数 / AC 总数 | 六类归因全计；分母为 §3 主表唯一数（`scan` 口径） |

执行期对账固定六列：`需求条目 | 条款出处 | 承接 AC | 设计期桶位 | 执行期落判 | 是否计入分子`（按表头读设计期桶位列，禁按尾格猜）。§3.5 深度表并集双向闭合 §3 主表时须展开同域缩写（`~NNN` 全号段展开、`/NNN` 逐号追加）。

## 3. 按需组合覆盖 profile（Cell、Case、Run 与证据）

任一 AC 存在 ≥2 个联合判定条件、显式判定表/状态转换、高风险组合、场景重分组或复验归格即按需启用（看业务判定关系，禁拆 AC 绕过）；全任务无触发才整书 N/A 留证，混合任务中独立 AC 按隐式单格 `AC=Case` 处理。

- **设计契约**：维度表（`dimension|values|source|constraints`）、Cell 表（`Cell-ID|condition tuple|source|risk|selection|PLANNED/CANDIDATE/EXCLUDED`）、Case 表（`Case-ID|primary Cell|primary AC|secondary+断言|S-ID|数据前置|预期`）。每必需 Cell ≥1 主 Case，Case 固定 1 主 Cell+1 主 AC；关键档/高风险边界、非法转换与明确拒绝格强制执行，普通组合可用 Pairwise（标非穷尽，未选入残余风险）；Case 数由选择派生，**禁先定总数目标**；D1–D11 与业务矩阵正交，S-ID 重排不改 Cell/Case/AC。
- **执行与聚合契约**：Run 主表一行一次执行（Run-ID 唯一），Run-Case 明细一行一个 `Run×Case` 联合键唯一逐断言留证；Case 状态表记当前基线（SKIP_EVIDENCED/GATE_BLOCKED 可无产品执行 Run）。同 Case 以本轮同环境同判据最新 FULL 有效 Run-Case 为基线（`NO_REPRO`/`INVALID` 不成基线）；较晚 PARTIAL 只补充或降级（部分 PASS 不整体改判通过，部分 FAIL 覆盖旧 PASS）。AC 聚合主/次全部计划断言，展示优先级 `FAIL→PARTIAL→HOLD_DECISION→GATE_BLOCKED→SKIP_EVIDENCED→全 PASS`，MIXED 附完整 cause 集；凡被计划引用证据必归格（改标 `UNMAPPED_OBSERVATION` 不豁免；合法探索观察仅限 `EXPLORATORY` 且无任何计划引用）。
- **派生度量（不与基础三度量混用）**：必需格归格率（生成期 100%）｜计划子用例执行覆盖率（唯一计划 Case，SKIP/BLOCKED/孤儿证据不计）｜计划子用例闭合率（报告前置 100%）｜高风险未覆盖格清单｜孤儿证据数｜探索转化债务。禁跨轮拼接任何比例。

## 4. 图标与头部结论摘要

任务书头部写六值 `执行就绪`（`REVISION_REQUIRED → NEEDS_CLARIFICATION → PROHIBITED → GATE_BLOCKED → PARTIAL_READY → READY_TO_EXECUTE` 首命中；`🚫 PROHIBITED` 须移除或改替身，**L3 恒定禁止项不得以授权解除**）；报告头部写 `结论可用性`（`RETEST_REQUIRED / CONCLUSION_USABLE`）与派生 `轮次闭合状态`（`UNCLOSED / GAPPED / COMPLETE`）。真值表全文以 `references/icon-governance.md` §3 为唯一单源。
