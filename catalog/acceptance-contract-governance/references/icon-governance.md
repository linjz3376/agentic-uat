# 验收图标与当前判定治理规范

> 本文是任务书、执行记录与验收报告的图标/状态单源：ACG `references/icon-governance.md` 为主本，SUA `references/icon-governance.md` 为逐字镜像。**`status_code` 是机器判据，图标只是展示**；不新增第四种报告状态（报告仍只有 `FINAL / FINAL-WITH-GAPS / INTERIM`）。

## 1. 分层原则与例外

- **任务书层（8 图标）**：只表达执行前状态与治理标记：`○ ⏭️ ⛔ 🚫 ❓ ⚠️ 📝 🔧`。AC 状态列与登记表禁止出现 `✅ ❌ ◐ ⏸️ 👀`。源冲突在任务书期写 `○` 并登记冲突，实测后才落 `⏸️`。
- **报告层（12 图标）**：表达执行后结果与治理事件：`✅ ❌ ◐ ⏭️ ⏸️ ⛔ 👀 ❓ ⚠️ 🚫 📝 🔧`。禁止保留 `○`（未执行必须转为 `⛔`、`⏭️` 或移出范围）。
- **三类非状态图标（不计入状态图标校验与计数）**：①需求归宿四桶（覆盖/⏭️/⏸️/纯未覆盖）的 `⏸️` 桶位；②D3 权限矩阵等业务矩阵格内的 `✅/❌/🚫` 预期记号；③执行层 `BLOCKED=<归因>` 与状态码 `GATE_BLOCKED` 同码。
- **治理标记不冒充结论**：`❓/⚠️/🚫` 未关闭前，受影响范围不得执行，报告不得进入 FINAL 系（`closure` 非 N/A 即视为已关闭）；`📝/🔧` 不构成测试结论（`🔧` 作为执行前置未完成时按 `⛔` 计入就绪判定）。

## 2. 图标总字典

| 图标 | status_code | 含义与必备要件 | 任务书 | 报告 |
|---|---|---|---|---|
| ○ | `PLANNED` | 已计划待执行；具入口、步骤、预期、主证要求 | 允许 | 禁止 |
| ✅ | `PASS` | 预期满足且有该形态判定时刻主证 | 禁止 | 允许 |
| ❌ | `FAIL` | 预期不满足；须用户语言缺陷摘要、过三关与五维探测矩阵、判定同时刻有效 RR（缺 RR 或反证段降 ◐） | 禁止 | 允许 |
| ◐ | `PARTIAL` | 已执行但证据不全；须补证尝试或三类合法 N/A 理由（前置不可重建/替身结果/观测通道不可用）；必导致 INTERIM | 禁止 | 允许 |
| ⏭️ | `SKIP_EVIDENCED` | 有存在性/通道证据证明未实现或不适用；不计产品验证 | 允许 | 允许 |
| ⏸️ | `HOLD_DECISION` | 已实测有观察，标准冲突待裁定；过规范关，附冲突双源、待定性缺陷、裁定人与默认建议；要件齐可 FINAL-WITH-GAPS | 禁止 | 允许 |
| ⛔ | `GATE_BLOCKED` | 任务书：依赖未释放（附归因/解除条件/责任人）；报告：未执行/未完成，带六类归因（UNREACHABLE/UNAUTHORIZED/OBSERVABILITY_BLOCKED/DEFERRED/BUDGET_EXHAUSTED/OMITTED）；非豁免类过三关排除执行侧失误并答全四问，探索型另需三路径记录 | 允许 | 允许 |
| 🚫 | `PROHIBITED` | 任务书：混入禁止项；报告：发现越权（治理事件）；须移除/改走替身，**L3 恒定禁止项不得以授权解除**（启动指令/红线明示禁止的 L2 动作记 `⛔` 附原文，不与 `🚫` 混用） | 允许 | 允许 |
| 👀 | `WAITING` | 系统事件长窗等待/一次性收判中；**仅允许 INTERIM**，不得用于等待操作者 | 禁止 | 仅 INTERIM |
| ❓ | `NEEDS_CLARIFICATION` | 判据、来源、入口或授权不清；须责任人与期限，先澄清 | 允许 | 允许 |
| ⚠️ | `REVISION_REQUIRED` | 任务书冲突、过期或不可执行；须责任人与期限，先修订 | 允许 | 允许 |
| 📝 | `NOTE` | 备注、决策记录、证据说明；不改变状态 | 允许 | 允许 |
| 🔧 | `TECH_OBS` | 技术前置或技术观察；仅关联 persona 入口承诺失败时另立 UAT ❌ | 允许 | 允许 |

任务书存在非 `○` 项时，附紧凑登记表（含 `ac_id | status_code | owner | due_or_trigger | evidence_ref | attribution | closure`）。推荐先行处理顺序：`⚠️ → ❓ → 🚫 → ⛔ → 🔧 → 执行 ○`。

## 3. 文档头部三组派生真值表

### 3.1 任务书：六值 `执行就绪`（按顺序取首个命中；不另造短枚举）

| 顺序 | 条件 | `执行就绪` |
|---:|---|---|
| 1 | 任一未关闭 `⚠️` | `REVISION_REQUIRED`（受影响范围禁测） |
| 2 | 任一未关闭 `❓` | `NEEDS_CLARIFICATION`（受影响范围禁测） |
| 3 | 任一未关闭 `🚫` | `PROHIBITED`（移除/改替身；L3 不可授权解除） |
| 4 | 任一 `⛔`（或未完成执行前置 `🔧`）缺归因/解除条件，或全部可执行项受阻 | `GATE_BLOCKED`（无独立可执行项） |
| 5 | `⛔` 均有归因和解除条件、仅阻塞自身作用域，且至少一项 `○` 可执行 | `PARTIAL_READY`（独立项可先开测） |
| 6 | 无未关闭治理标记、无 `⛔`，至少一条真实 persona 旅程为 `○`，`⏭️` 有存在性证据 | `READY_TO_EXECUTE`（可直接开测） |

### 3.2 报告：`结论可用性` 与派生的 `轮次闭合状态`

`结论可用性` 按顺序取首个命中（`❌` 有完整证据时仍为可用结论；`RETEST_REQUIRED` 泛指需补证、裁定或复测之一）：

| 顺序 | 条件 | `结论可用性` |
|---:|---|---|
| 1 | 任一 `◐`、活动 `👀`、`PAUSED_AT_TURN` 待续、未关闭 `❓/⚠️/🚫`、孤儿主证、映射/证据要件缺失、`⛔`（OMITTED/BUDGET_EXHAUSTED）、`❌` 缺三关或反证段、复测后未重签或报告与当前判定表/台账不一致，或报告状态为 INTERIM（含门禁未过） | `RETEST_REQUIRED`（报告必 INTERIM） |
| 2 | 任一 `⏸️` 缺待定性/默认建议，`⛔` 缺六类归因或（非豁免类）缺四问答案/N/A 理由，`◐` 缺补证尝试/N/A 理由 | `RETEST_REQUIRED` |
| 3 | 无上述缺口，且报告状态为 FINAL 或 FINAL-WITH-GAPS | `CONCLUSION_USABLE` |

`轮次闭合状态` 由报告状态与结论可用性派生，不得手改：

| 报告状态 | 结论可用性 | `轮次闭合状态` | 对外表述纪律 |
|---|---|---|---|
| INTERIM | RETEST_REQUIRED | `UNCLOSED` | 运行态可 CLOSED，但严禁标「完成/已验收」，统一写「已收口·未闭合」并列未闭合项 |
| FINAL-WITH-GAPS | CONCLUSION_USABLE | `GAPPED` | 可独立验收，须同时对缺口清单作出接受或退回 |
| FINAL | CONCLUSION_USABLE | `COMPLETE` | 可独立验收，写「无未闭合项」 |
| 未签发报告 / 仅聊天版 / 其他非法组合 | — | `UNCLOSED` | 非法组合即报告失效并降 INTERIM |

`PAUSED_AT_TURN` 是检查点（仅在宿主强制中断，或当前回合无法继续且无可用 driver 时写入；单回合仍可推进时禁借口无外部触发器写入），不是图标、不是终态：**活动状态不得 CLOSED**，三态只能 INTERIM，对外只写「已暂停·未闭合」。

## 4. 精简 9 列当前判定表与复测替代链

**核心原则**：当前判定覆盖旧判定，历史 Run 追加保留并标 `SUPERSEDED`；报告只读 `CURRENT`，严禁用历史报告拼接结论。

| 字段（9 核心列） | 必填与口径 |
|---|---|
| `ac_id` | 验收点 ID |
| `case_id` | 启用 coverage profile 填 Case-ID，否则 N/A |
| `current_run_id` | 最新 FULL 有效基线 Run-ID；无完整基线时为最新 PARTIAL Run-ID（`NO_REPRO`/`INVALID` 不参与基线选择） |
| `current_verdict` | PASS / FAIL / PARTIAL / HOLD_DECISION / GATE_BLOCKED / SKIP_EVIDENCED / WAITING |
| `observed_at` | 判定时刻（ISO-8601） |
| `evidence_ref` | 判定同时刻主证路径或 Evidence-ID（SKIP_EVIDENCED 用存在性证据，GATE_BLOCKED 用归因证明） |
| `attribution_or_cause` | GATE_BLOCKED 填六类阻塞归因；FAIL/异常候选填九值失败归因（DATA/STATE/ENTRY/PARAM/CRITERIA/DEPTH/ENV/AUTH/PRODUCT）；其余 N/A |
| `supersedes_run_id` | 有效新 FULL 基线取代旧基线时填旧 Run-ID（较晚 PARTIAL 记 `supplemental:<Run-ID>` 不建替代链）；首测填 N/A |
| `entry_and_fidelity` | 紧凑格式 `<entry_form>/<evidence_kind>/<input_fidelity>/<action_origin>`（如 `GUI/PAGE/REAL_INPUT/REAL_ENTRY_ACTION`；公开 UI 驱动等价另附 `eq:<锚>`；无执行 Run 填 N/A） |

历史 Run 简表（无复测时写 N/A）：`run_id | case_id | verdict | retest_reason/outcome | observed_at | evidence_ref | history_status(CURRENT/SUPERSEDED) | superseded_by_run_id`。

**复测与替代硬规则**：
- 每个 AC/Case 在本轮报告根内同时只有一条 `CURRENT`；新 FULL 有效基线写入 `supersedes_run_id` 后，旧基线在历史 Run 表标 `SUPERSEDED`（不删除、不改写、不参与当前覆盖率与三态）。
- 较晚 PARTIAL Run 只补充或降级（部分 PASS 不整体改判通过，部分 FAIL 必须覆盖旧 PASS），不建立替代链。
- FAIL 修复复测须满足三项有效性前置（原 RR 可得且前置可重建、复测构建已记、变更依据可得）：不满足标 `INVALID`；同构建无变更依据而结果为预期标 `NO_REPRO`——两者均不参与基线选择、不改判通过；跨轮未复现时新轮 `current_verdict=FAIL`，`current_run_id` 写旧轮基线 `<轮次 ID>:<Run-ID>` 作身份索引，本轮 `NO_REPRO` Run 作本轮实测依据。
- 复测完成须同回合原子完成**复测回写四件套**：①当前判定 ②RR 复测段 ③台账状态迁移 ④报告重签（同状态族原地更新、跨状态族换文件名重新签发并将旧版移入 `appendix/`，仅限收口前；逐 AC 状态 == 当前判定表 == 台账状态，不一致=报告失效）。
- 复测决策：FAIL 修后必复测；PARTIAL 必补证/补跑；HOLD_DECISION 先裁定；GATE_BLOCKED 解除后复测；WAITING 等收判；PASS/SKIP_EVIDENCED 默认不复测；`❓/⚠️/🚫` 先处理治理事件。

## 5. 反模式速查

| 反模式 | 正确做法 |
|---|---|
| 任务书状态列写 `⏸️`，或报告保留 `○` | 任务书用 `○ + 冲突登记`；报告转 `⛔`/`⏭️`/移出范围 |
| 误拦需求四桶 `⏸️` 桶位或 D3 矩阵 `✅/❌/🚫` 记号 | 两者非状态图标，只拦状态列与登记表 |
| 用 `❓/⏭️/👀` 表示未测或普通待办 | 任务书未测用 `○`；`⏭️` 须有存在性证据；`👀` 仅给系统事件长窗 |
| 复测只追加历史不更新当前判定，或把 PARTIAL/`NO_REPRO` 当新基线 | 新 FULL 基线写 `supersedes_run_id`，旧基线标 `SUPERSEDED`；PARTIAL 只补充降级，`NO_REPRO`/`INVALID` 不成基线 |
| 复制旧报告拼接结论，或删除旧 Run 刷新报告 | 报告只读 `CURRENT`，历史 Run 标 `SUPERSEDED` 留审计 |
| 把明示禁止的 L2 动作记成 `🚫`，或把 L3 项写「取得授权可解」 | 明示禁止的 L2 记 `⛔` 附原文；`🚫` 仅限违规混入 L3 或越权，L3 永不可授权解除 |
