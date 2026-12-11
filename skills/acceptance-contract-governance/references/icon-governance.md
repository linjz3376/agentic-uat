# 验收图标与当前判定治理规范

> 规范版本 1.0。本文是任务书、执行记录与验收报告的图标/状态单源：ACG `references/icon-governance.md` 为主本，SUA `references/icon-governance.md` 为逐字镜像，同步时校验字节一致。图标只是展示，机器判据永远是 `status_code`。

## 1. 目的与适用范围

本规范统一任务书、执行记录、验收报告中的图标语义，确保：

- 图标含义唯一、可机读、可审计；
- 任务书与报告使用不同但兼容的状态层；
- 读者只看文档头部就能判断三件事：任务书能否直接执行、结论是否清晰可用、是否需要复测；
- 干预义务显式化，避免把「需要澄清/修订/授权/裁定」误当成普通执行状态；
- 复测实时更新当前判定，历史 Run 退出当前判定但保留审计；
- 不新增报告状态，报告仍只有 `FINAL / FINAL-WITH-GAPS / INTERIM`。

适用于：验收任务书、执行日志、Run-Case 明细、缺陷台账、验收报告、覆盖审计报告。

## 2. 核心原则

1. **`status_code` 是判据，图标只是展示**
   机器对账、报告判定、覆盖统计必须以 `status_code` 为准；图标不得单独作为判据。

2. **一个图标只表达一个含义**
   禁止同一图标在任务书和报告中表达互相冲突的生命周期含义。

3. **任务书与报告分层**
   - 任务书：只表达执行前状态与治理标记。
   - 报告：表达执行后结果、受阻、挂起和治理事件。

4. **`⏸️` 不属于任务书状态列**
   `⏸️` 表示已执行或有观察但标准冲突待裁定，只能出现在执行记录或报告的 AC/Case 状态中。

5. **`○` 不属于报告**
   报告中的未执行项必须转为 `⛔ BLOCKED`、`⏭️` 或移出范围，不得保留 `○ PLANNED`。

6. **治理标记不是生命周期结果**
   `❓/⚠️/📝/🔧` 表达澄清、修订、备注、技术观察，不得直接当作 PASS/FAIL。

7. **以下三类记号不是状态图标**
   - 需求归宿四桶（覆盖/⏭️/⏸️/纯未覆盖）中的 `⏸️` 是需求级处置桶位，表示该需求的承接 AC 已进冲突登记表；这些 AC 在任务书状态列仍是 `○`，实测后才落 `⏸️`。
   - 深度维度 D3 权限矩阵等业务矩阵格内的 `✅/❌/🚫` 是产品预期记号（允许/拒绝/禁止），不进状态列、登记表与图标计数。
   - 执行层 Run/Case 的 `BLOCKED=<归因>` 写法与状态码 `GATE_BLOCKED` 是同一状态；三态规则中的「六类 BLOCKED」即此码。

8. **只有一套执行就绪词汇**
   任务书头部只使用 §7.3 的六值 `执行就绪`，不得另造短格式或第二套执行就绪枚举。

## 3. 图标总字典

| 图标 | status_code | 层级 | 含义 | 干预义务 | 任务书 | 报告 |
|---|---|---|---|---|---|---|
| ○ | `PLANNED` | 任务书 | 已计划，待执行 | 无 | 允许 | 禁止 |
| ✅ | `PASS` | 报告 | 预期满足，有入口主证 | 无 | 禁止 | 允许 |
| ❌ | `FAIL` | 报告 | 预期不满足，有用户缺陷 | 缺陷分诊 | 禁止 | 允许 |
| ◐ | `PARTIAL` | 报告 | 已执行但证据不全 | 补证/补跑 | 禁止 | 允许 |
| ⏭️ | `SKIP_EVIDENCED` | 两者 | 有证据未实现/不适用 | 无执行；核证据 | 允许 | 允许 |
| ⏸️ | `HOLD_DECISION` | 报告 | 已执行有观察，标准冲突待裁定 | 裁定 | 禁止 | 允许 |
| ⛔ | `GATE_BLOCKED` | 两者 | 任务书：闸门未释放；报告：未执行/未完成，带六类归因 | 解锁/归因 | 允许 | 允许 |
| 🚫 | `PROHIBITED` | 两者 | 任务书：禁止执行；报告：发现禁止动作/越权 | 移除/改走替身/记治理事件 | 允许 | 允许 |
| 👀 | `WAITING` | 报告 | 长窗（等待系统事件返回的等待期）等待/一次性收判（预先登记的取回安排）中 | 等收判 | 禁止 | 仅 INTERIM |
| ❓ | `NEEDS_CLARIFICATION` | 两者 | 判据、来源、入口或授权不清 | 澄清 | 允许 | 允许 |
| ⚠️ | `REVISION_REQUIRED` | 两者 | 任务书冲突、过期或不可执行 | 修订 | 允许 | 允许 |
| 📝 | `NOTE` | 两者 | 备注、决策记录、证据说明 | 无 | 允许 | 允许 |
| 🔧 | `TECH_OBS` | 两者 | 技术观察、环境动作、内部信号 | 技术跟进 | 允许 | 允许 |

合计：

- 任务书可用图标：8 个
  `○ ⏭️ ⛔ 🚫 ❓ ⚠️ 📝 🔧`
- 报告可用图标：12 个
  `✅ ❌ ◐ ⏭️ ⏸️ ⛔ 👀 ❓ ⚠️ 🚫 📝 🔧`

## 4. 任务书状态规则

### 4.1 允许状态

| 图标 | 使用条件 | 必须携带 |
|---|---|---|
| ○ | 可执行项 | 入口、步骤、预期、主证要求 |
| ⏭️ | 未实现/不适用 | 存在性证据或通道结论 |
| ⛔ | 依赖未释放 | 归因、解除条件、责任人 |
| 🚫 | 禁止执行 | 禁止依据、范围、替代处理；恒定禁止项（L3）不得以授权解除 |
| ❓ | 需澄清 | 待澄清问题、责任人、期限 |
| ⚠️ | 需修订 | 冲突点、修订责任人、期限 |
| 📝 | 备注 | 不改变状态的说明 |
| 🔧 | 技术前置/观察 | 前置条件或观察口径 |

### 4.2 禁止出现

任务书签发时，AC/Case 状态列与「状态与图标登记表」禁止出现：

```text
✅ ❌ ◐ ⏸️ 👀
```

出现即视为任务书缺陷，必须改写。需求归宿四桶表头与冲突登记节里的 `⏸️` 桶位、业务矩阵格内的 `✅/❌/🚫` 预期记号不在本禁令范围（见 §2 第 7 条）。

### 4.3 先行处理规则

以下状态未处理前，受影响范围不得开始测试：

1. `⚠️ REVISION_REQUIRED`：先修订任务书。
2. `❓ NEEDS_CLARIFICATION`：先澄清口径。
3. `🚫 PROHIBITED`：先移除、改范围或改走替身/沙箱等效样例；恒定禁止项（L3）不得以授权解除。
4. `⛔ GATE_BLOCKED`：先解除闸门；独立项可继续。
5. `🔧 TECH_OBS`：仅当其是执行前置时，先完成前置。

推荐处理顺序：

```text
⚠️ → ❓ → 🚫 → ⛔ → 🔧 → 执行 ○
```

## 5. 报告状态规则

### 5.1 条目结果规则

| 图标 | 报告要求 |
|---|---|
| ✅ | 必须有该入口主证 |
| ❌ | 必须有用户语言缺陷摘要；经反证、规范、归因三关；判定同时刻的结构化复现记录（RR）须含反证段与五维核对；无法写出 RR 的降 ◐ 并登记「RR 待补」异常候选 |
| ◐ | 必须说明缺口和下一步；有至少一次补证尝试记录，或前置状态不可重建、替身结果、观测通道不可用的 N/A 理由（判定时没有留证不属于 N/A 理由；能补而未补即执行偏离）；归因带证据；报告状态为 INTERIM |
| ⏭️ | 必须有未实现/不适用证据；不计产品验证 |
| ⏸️ | 必须有执行观察、冲突双方、裁定责任人；规范关已登记冲突并把待定性缺陷入库；要件齐可 FINAL-WITH-GAPS |
| ⛔ | 必须带六类归因之一与证据；非豁免类归因须过三关（排除执行侧自身失误并确认外部阻塞真实成立；授权类候选的反证形态为尝试默认替代路径）并答全四问（入口参数状态、换层、授权、观测通道；不适用项 N/A 加理由）；探索型 ⛔ 另有探索计划卡三条路径；⛔ 豁免类归因（DEFERRED、OMITTED、BUDGET_EXHAUSTED、明示禁止、通道三选一、任务书期与挂链 ⛔、缺 RR 或复测不成立的 ⛔；通道三选一指入口不存在、入口不可用并附原因、入口未授权）按各自证明，不适用三关与四问 |
| 👀 | 只允许出现在 INTERIM；FINAL 不得有活动等待 |

`⛔` 六类归因：

```text
UNREACHABLE
UNAUTHORIZED
OBSERVABILITY_BLOCKED
DEFERRED
BUDGET_EXHAUSTED
OMITTED
```

### 5.2 报告级状态映射

| 报告状态 | 允许条目 | 禁止条目 |
|---|---|---|
| `FINAL` | ✅ ❌ ⏭️；📝/🔧 仅附录 | ◐ ⏸️ ⛔ 👀 ❓ ⚠️ 🚫 |
| `FINAL-WITH-GAPS` | ✅ ❌ ⏭️ ⏸️ ⛔（合法外部/已接受）；📝/🔧 | ◐ 👀 ❓ ⚠️ 🚫 |
| `INTERIM` | 任意，但必须列缺口、责任人、下一步 | 不得冒充 FINAL 与 FINAL-WITH-GAPS |

`❌` 不阻止 `FINAL`；产品失败不等于执行未完成。未关闭的 `❓/⚠️/🚫` 是治理事件，存在即不得进入 FINAL 系，按既有 INTERIM 口径处理（可 CLOSED，治理事件进补测任务单）。

## 6. 干预义务矩阵

| 干预级别 | 图标 | 动作 |
|---|---|---|
| 无干预 | ✅ ⏭️ 📝 | 无需处理 |
| 继续执行 | ○ ◐ | 按任务书或补证继续 |
| 需要澄清 | ❓ | 生成侧澄清 |
| 需要修订 | ⚠️ | 回生成侧修订 |
| 禁止执行 | 🚫 | 先移除、改范围或改走替身/沙箱等效样例；恒定禁止项不得以授权解除（需确认的是 ⛔ 的专项项，进开局授权对账卡请求一次） |
| 需要解锁 | ⛔ | 解除依赖/审批/环境 |
| 需要裁定 | ⏸️ | 裁定标准冲突 |
| 需要收判 | 👀 | 一次性收判，禁止常驻轮询 |
| 技术跟进 | 🔧 | 仅关联入口失败时形成 UAT 缺陷 |

## 7. 文档可执行性闸

### 7.1 可以直接开测

必须同时满足：

- 所有可执行 AC/Case 都是 `○ PLANNED`；
- 没有 `❓ NEEDS_CLARIFICATION`；
- 没有 `⚠️ REVISION_REQUIRED`；
- 没有 `🚫 PROHIBITED`；
- 没有 `⛔ GATE_BLOCKED`（局部 ⛔ 只能到 `PARTIAL_READY`）；
- `⏭️ SKIP_EVIDENCED` 已有存在性证据；
- 至少一条真实 persona 产品旅程；
- 授权、环境、证据、预算、执行模式已明确，执行前置 `🔧` 已完成。

### 7.2 不能直接开测

| 图标 | 处理 |
|---|---|
| `❓` | 先澄清判据、来源、入口或授权 |
| `⚠️` | 先修订任务书 |
| `🚫` | 先移除、改范围或改走替身/沙箱等效样例；恒定禁止项不得以授权解除 |
| `⛔` | 先解除闸门；独立项可继续 |
| `🔧` | 若是执行前置，先完成环境/驱动/账号/密钥/替身 |

### 7.3 执行就绪口径

任务书头部必须写 `执行就绪` 字段，取六值之一，按顺序取首个命中：

```text
执行就绪=<READY_TO_EXECUTE|PARTIAL_READY|NEEDS_CLARIFICATION|REVISION_REQUIRED|PROHIBITED|GATE_BLOCKED>
```

| 顺序 | 条件 | 执行就绪 | 含义 |
|---:|---|---|---|
| 1 | 任一 `⚠️` 未关闭 | `REVISION_REQUIRED` | 受影响范围不得执行 |
| 2 | 任一 `❓` 未关闭 | `NEEDS_CLARIFICATION` | 受影响范围不得执行 |
| 3 | 任一 `🚫` 未关闭 | `PROHIBITED` | 先移除、改范围或改走替身/沙箱等效样例；恒定禁止项不得以授权解除 |
| 4 | 任一 `⛔` 缺归因或解除条件，或全部剩余可执行项均受阻 | `GATE_BLOCKED` | 没有可执行的独立项 |
| 5 | `⛔` 均有归因和解除条件、仅阻塞自身作用域，且至少一项 ○（PLANNED）可执行 | `PARTIAL_READY` | 独立项可执行 |
| 6 | 其余：无未关闭的 `❓`/`⚠️`/`🚫`、无 `⛔`；全部可执行项为 ○（PLANNED），至少一条真实 persona 产品旅程为 PLANNED，`⏭️` 均有存在性证据 | `READY_TO_EXECUTE` | 可直接开测 |

头部同时附图标计数：`○/⏭️/⛔/🚫/❓/⚠️/📝/🔧`；分隔符 `=`、`:`、`：` 皆可。执行前置 `🔧` 未完成时按 `⛔` 计入上表判定：缺解除条件为 `GATE_BLOCKED`，有解除条件且仅阻塞自身作用域为 `PARTIAL_READY`。治理标记的 `closure` 非 N/A 即视为已关闭，不参与判定。存在非 ○ 项时，任务书必须有状态与图标登记表，至少含 `status_code/display_icon/intervention/owner/due_or_trigger/evidence_ref/attribution/closure`。

本表是六值 `执行就绪` 的唯一定义处：任务书模板 §3.C 内联的条件文字与本表逐字相同，交付前核对清单（self-check-gates §26）与本文 §12 只写摘要并指向本表。

## 8. 结论可用性闸

### 8.1 结论清晰可用

| 图标 | 条件 |
|---|---|
| `✅ PASS` | 有当前有效 Run 和该入口主证 |
| `❌ FAIL` | 有当前有效 Run、用户语言缺陷、实际/预期可见结果、经三关且判定同时刻的 RR 含反证段与五维核对（无 RR 或缺反证段降 ◐） |
| `⏭️ SKIP_EVIDENCED` | 有未实现/不适用证据；明确「不计产品验证」 |
| `FINAL` | 无 `◐/⏸️/⛔/👀/❓/⚠️/🚫`，证据完整 |
| `FINAL-WITH-GAPS` | 只有合法外部受阻、已接受风险或要件齐的 `⏸️` |

### 8.2 结论不清晰、不可直接使用

| 图标 | 含义 | 下一步 |
|---|---|---|
| `◐ PARTIAL` | 已执行但证据不全 | 补证或补跑 |
| `⏸️ HOLD_DECISION` | 已执行但标准冲突待裁定 | 先裁定，不默认复测 |
| `⛔ GATE_BLOCKED` | 未执行/未完成，带六类归因与证据；非豁免类另有四问答案或 N/A 理由与三关证据 | 解除闸门后复测 |
| `👀 WAITING` | 长窗等待/收判中 | 等一次性收判 |
| `❓` | 仍有未澄清问题 | 澄清 |
| `⚠️` | 任务书需修订 | 修订 |
| `🚫` | 禁止动作/越权 | 治理事件处理，不是正常结论 |
| `INTERIM` | 报告未闭合 | 按缺口继续补全 |

`📝` 和 `🔧` 只是备注/技术观察，不构成测试结论。

`PAUSED_AT_TURN` 是运行状态检查点（仅在宿主强制中断，或当前回合无法继续推进且无可用 driver 时写入；单回合仍可 `self_loop` 时不得借口无外部触发器写入），不是图标、不是终态；出现时三态只能 INTERIM、轮次闭合状态 UNCLOSED，**活动状态不得 CLOSED**，对外写「已暂停·未闭合」。见 SUA artifact-conventions §6.5。

### 8.3 结论可用性口径

报告头部必须写 `结论可用性` 字段，取两值之一，按顺序取首个命中（口径与 SUA artifact-conventions §4.6 规则 5 一致）：

```text
结论可用性=<CONCLUSION_USABLE|RETEST_REQUIRED>
```

| 顺序 | 条件 | 结论可用性 |
|---:|---|---|
| 1 | 任一 `◐`、活动 `👀`、`PAUSED_AT_TURN` 待续、未关闭 `❓/⚠️/🚫`、孤儿证据被用作主证、计划 Case 映射/证据要件缺失、`⛔` 归因为 OMITTED/BUDGET_EXHAUSTED、`❌` 缺三关或反证段、复测后未重签或报告与当前判定表/台账不一致，或报告状态为 INTERIM（含仅因轮次交付门禁未过） | `RETEST_REQUIRED`，报告状态为 INTERIM |
| 2 | 任一 `⏸️` 缺待定性/默认建议，或 `⛔` 缺六类归因、（非豁免类）缺四问答案或 N/A 理由，或 `◐` 缺补证尝试或 N/A 理由 | `RETEST_REQUIRED` |
| 3 | 无上述缺口，且报告状态为 FINAL 或 FINAL-WITH-GAPS | `CONCLUSION_USABLE` |

`❌` 有完整证据时仍是可用结论，不因产品失败要求复测。`RETEST_REQUIRED` 泛指需要补证、裁定或复测之一，不等于必须重跑。头部同时附 12 图标计数：`✅/❌/◐/⏭️/⏸️/⛔/👀/❓/⚠️/🚫/📝/🔧`。

### 8.4 轮次闭合状态口径

报告头部必须写 `轮次闭合状态` 字段，取三值之一，由报告状态与结论可用性派生，不得手工改写：

```text
轮次闭合状态=<UNCLOSED|GAPPED|COMPLETE>
```

| 报告状态 | 结论可用性 | 轮次闭合状态 | 含义 |
|---|---|---|---|
| INTERIM | RETEST_REQUIRED | `UNCLOSED` | 未闭合：运行状态可为 CLOSED，但不得标记完成、已验收或已交付完成 |
| FINAL-WITH-GAPS | CONCLUSION_USABLE | `GAPPED` | 带缺口闭合：可独立验收，验收须同时对缺口清单作出接受或退回 |
| FINAL | CONCLUSION_USABLE | `COMPLETE` | 已闭合：可独立验收 |
| 未签发报告，或仅有聊天版保底（恒 INTERIM） | — | `UNCLOSED` | 无落盘报告即未闭合；聊天版只作临时结论 |
| 其他组合（FINAL 系 + RETEST_REQUIRED、INTERIM + CONCLUSION_USABLE 等） | — | `UNCLOSED` | 按 §8.3 不得出现的非法组合；出现即报告失效并降 INTERIM |

运行状态 `CLOSED` 是执行生命周期标记，不是闭合状态；`CLOSED` 与 `UNCLOSED` 可以并存，但处于活动状态的 `PAUSED_AT_TURN` 不得 CLOSED。`UNCLOSED` 的对外表述统一为「已收口·未闭合」并列未闭合项与关闭事件，处于活动状态的 `PAUSED_AT_TURN` 例外，只写「已暂停·未闭合」；未闭合项只含阻止结论可用的项（PARTIAL、OMITTED/BUDGET_EXHAUSTED、证据缺口、门禁未过项），缺口清单与跨轮待办中的外部关闭类条目另列、不计入；`GAPPED` 附缺口清单，`COMPLETE` 写「无未闭合项」。头部同时写 `轮次门禁=通过 N/未过 M（未过项 ID）`（门禁十项见 SUA artifact-conventions §5.6），门禁、报告状态与闭合状态三者不一致=报告失效。本字段不新增报告状态，也不是图标；重签后必须重算。

## 9. 复测决策与当前判定

### 9.1 是否需要复测

| 当前状态 | 是否复测 | 说明 |
|---|---|---|
| `✅ PASS` | 默认不复测 | 除非代码变更、环境变更或回归风险 |
| `❌ FAIL` | 缺陷修复后必须复测 | 用 `REVERIFY` 新建 Run，验证修复 |
| `◐ PARTIAL` | 必须补证/补跑 | 直到证据完整 |
| `⏸️ HOLD_DECISION` | 不默认复测 | 先裁定标准；裁定要求新证据时才复测 |
| `⛔ GATE_BLOCKED` | 解除后复测 | 先解除依赖/授权/环境 |
| `👀 WAITING` | 等收判，不复测 | 收判后按结果处理 |
| `⏭️ SKIP_EVIDENCED` | 不复测 | 只核证据 |
| `❓/⚠️` | 先澄清/修订 | 未处理前不复测 |
| `🚫 PROHIBITED` | 不复测 | 先处理禁止动作/越权 |

### 9.2 当前判定实时落地

每次有效 Run 完成后，必须立即更新当前判定。FULL Run 指断言全部执行的 Run；较晚 PARTIAL Run 指晚于当前基线的 PARTIAL Run：

```yaml
current_judgment:
  ac_id: <AC-ID>
  case_id: <Case-ID>
  current_run_id: <最新 FULL 有效基线 Run-ID；无完整基线时为最新 PARTIAL Run-ID>
  current_verdict: PASS | FAIL | PARTIAL | HOLD_DECISION | GATE_BLOCKED | SKIP_EVIDENCED | WAITING
  observed_at: <ISO-8601>
  evidence_ref: <Evidence-ID>
  attribution: <GATE_BLOCKED 时六类归因之一，否则 null>
  retest_reason: FIX_VERIFICATION | EVIDENCE_COMPLETION | REGRESSION | DECISION_REQUIRED | OTHER
  retest_outcome: PASS | STILL_FAIL | PARTIAL | NO_REPRO | INVALID | null（非复测 Run 为 null）
  supersedes_run_id: <被替代的上一基线 Run-ID | null>
  entry_form: GUI | TUI | CLI | HUMAN_API | MACHINE_API
  evidence_kind: PAGE | TERMINAL | CALLER | CONTRACT | ATTRIBUTION | EXISTENCE | null
  input_fidelity: REAL_INPUT | PUBLIC_UI_DRIVER | SYNTHETIC_DOM | API_CALL | null
  action_origin: REAL_ENTRY_ACTION | DATA_SEEDING | AUXILIARY | null
  equivalence_ref: <GUI 公开 UI 驱动语义等价登记：同一渲染控件锚点+五项等效证明；其他形态或不等价为 null>
  failure_attribution: DATA | STATE | ENTRY | PARAM | CRITERIA | DEPTH | ENV | AUTH | PRODUCT | null（非失败候选为 null；与 BLOCKED 六类归因 attribution 不同义）
  supplemental_run_ids: [<较晚 PARTIAL Run-ID，只补充或降级当前判定>]
  history_status: CURRENT
```

规则：

- `current_run_id` 必须是最新 FULL 有效基线 Run（`retest_outcome` 为 `NO_REPRO`/`INVALID` 的复测 Run 不参与基线选择）；无完整基线时才是最新 PARTIAL Run；
- `current_verdict` 必须来自该 Run 的实际判定，并会被较晚 PARTIAL Run 补充或降级（部分 ✅ 不整体改判为通过，部分 ❌ 必须覆盖旧 ✅）；
- 只有新的 FULL Run 取代旧基线时才写 `supersedes_run_id`；较晚 PARTIAL 只进 `supplemental_run_ids`，不建立替代关系；
- 被 `supersedes_run_id` 指向的旧基线 Run 标 `history_status: SUPERSEDED` 并写 `superseded_by_run_id`，不得删除、覆盖或改写其 Run、证据与判定；
- 每个 AC/Case 同时只能有一条 `history_status: CURRENT` 记录；
- 复测 Run 必须登记 `retest_outcome`；
  - `NO_REPRO`（同构建且无变更依据而结果为预期）与 `INVALID`（复测有效性前置不成立：原记录不可得、前置不可重建或复测构建未记录）的 Run 不参与基线选择、不写 `current_run_id`、不建立替代链、不落 `supplemental_run_ids`，当前判定保持原基线；
  - 只有复测有效性成立且 `retest_outcome` 不属于上述两值的 FULL Run（下称有效 Run）才成为新基线。
  - 未登记 `retest_outcome` 的复测 Run 不得作为基线。
  - `retest_outcome` 的 PARTIAL 指结论「部分通过」，与 Run 的 assertionCoverage=PARTIAL（断言覆盖不全）是两个轴；
  - 非修复验证的复测（补证、回归、解除后复验）同样按观察结果登记 PASS/STILL_FAIL/INVALID。
  - 跨轮未复现时（跨轮未复现的复验例外），新轮当前判定记 ❌，并将 `current_run_id` 写为旧轮基线 `<轮次 ID>:<Run-ID>`（仅作身份索引），本轮 `retest_outcome=NO_REPRO` 的复测 Run 作为本轮实测依据（不写入 `current_run_id`），旧轮证据只经台账 RR（复现记录）条目引用归格、不计本轮执行覆盖分子；直接引用旧轮 ✅/❌ 结论而不在本轮执行才是跨轮拼接；
- 「唯一 CURRENT」与「报告只读取 `history_status: CURRENT` 的记录」两条规则在本轮报告根内成立：跨轮复验在新轮建立自己的当前判定，旧轮记录保留为身份索引、不回改；
- 报告只读取 `history_status: CURRENT` 的记录；历史 report 只作审计/索引，不参与当前覆盖率、当前结论或三态判定；
- 复测 Run 未写 `supersedes_run_id`，或当前判定缺 `current_run_id`/证据，视为复测闭环未完成，按映射/证据要件缺失进入 INTERIM（`retest_outcome` 为 `NO_REPRO` 或 `INVALID` 的 Run 不成为基线，不适用本条）。
- 复测回写四件套必须同回合完成：当前判定、复现记录复测段、台账状态、报告重签头（`重签=时间｜覆盖 Run｜变化`）；报告逐 AC 状态 == 当前判定表 == 台账状态。复测后未重签或任一不一致=报告失效，结论可用性为 RETEST_REQUIRED。
- ❌ 的修复验证复测成立须过有效性前置（原复现记录可得且前置可重建、复测构建已记录、变更依据可得；⛔ 解除后复验与 ◐ 补证不适用本前置）；「未复现」与前置不可重建不建立替代链、不改判为通过。重签重算头部（报告状态、结论可用性、图标计数、轮次门禁、轮次闭合状态）；一致性闸（报告逐 AC 状态 == 当前判定表 == 台账状态）在本轮报告根内，以本轮签发时刻的台账状态核对。重签只在同一状态族内原地更新；跨状态族按重新签发处理（新状态族文件名，旧版本移入 appendix 并留指针）；重签只发生在本轮收口前，已收口轮次的报告根冻结。头部与条目状态不一致=报告失效。

### 9.3 历史 Run 表

```yaml
history_run:
  run_id: <Run-ID>
  case_id: <Case-ID>
  verdict: <verdict>
  observed_at: <ISO-8601>
  evidence_ref: <Evidence-ID>
  history_status: CURRENT | SUPERSEDED
  superseded_by_run_id: <新基线 Run-ID | null>
```

无复测的简单任务，历史 Run 表写 N/A 或空表加一句说明；当前判定表不可省。

### 9.4 复测无效的根因

多次回归仍无法准确更新报告，通常不是历史太多，而是：

1. 没有 `current_run_id` / `current_verdict`；
2. 报告仍然读取旧 report，而不是当前 Run；
3. 旧基线 Run 没有标记 `SUPERSEDED`；
4. 复测 Run 没有和原 Case 建立 `supersedes` 关系；
5. 报告是手写/复制旧结论，而不是从当前判定生成。

正确做法：

> **当前判定覆盖旧判定，历史记录追加保留并标记已替代；报告由当前判定生成，不由历史报告拼接。**

不建议物理删除历史证据。若合规要求删除，按保留策略执行，并确保当前判定已有完整证据链。

## 10. 机器可读字段

每个 AC/Case/Run 的状态记录必须包含以下适用字段；`report_header` 为报告级字段，不进 AC/Case 状态列：

```yaml
status_code: PLANNED | PASS | FAIL | PARTIAL | SKIP_EVIDENCED | HOLD_DECISION | GATE_BLOCKED | PROHIBITED | WAITING | NEEDS_CLARIFICATION | REVISION_REQUIRED | NOTE | TECH_OBS
display_icon: "○|✅|❌|◐|⏭️|⏸️|⛔|🚫|👀|❓|⚠️|📝|🔧"
intervention: none | continue | clarify | revise | authorize | unblock | tech-followup | decide | watch
owner: string | null
due_or_trigger: string | null
evidence_ref: string | null
attribution: UNREACHABLE | UNAUTHORIZED | OBSERVABILITY_BLOCKED | DEFERRED | BUDGET_EXHAUSTED | OMITTED | null
retest_outcome: PASS | STILL_FAIL | PARTIAL | NO_REPRO | INVALID | null（复测 Run 必填，其余为 null）
closure: N/A | <已澄清/已修订/已移出范围 + 日期>
governance_flags:
  - NEEDS_CLARIFICATION
  - REVISION_REQUIRED
  - PROHIBITED
  - NOTE
  - TECH_OBS
report_header: 报告状态 | 结论可用性 | 轮次闭合状态 | 轮次门禁（报告级字段，不进 AC/Case 状态列）
```

规则：

- `status_code` 取 13 个值，分两族：生命周期 8 值（`PLANNED`、`PASS`、`FAIL`、`PARTIAL`、`SKIP_EVIDENCED`、`HOLD_DECISION`、`GATE_BLOCKED`、`WAITING`）进状态列与 `current_verdict`；治理标记 5 值（`NEEDS_CLARIFICATION`/`REVISION_REQUIRED`/`PROHIBITED`/`NOTE`/`TECH_OBS`）只进登记表与 `governance_flags`，同一 AC 可同时有生命周期状态与治理标记。
- `display_icon` 必须由 `status_code` 派生，不得手写冲突值。
- `closure` 为 N/A 即未关闭；未关闭的 `❓/⚠️/🚫` 阻止受影响范围执行，并使报告不得进入 FINAL 系。
- 治理标记不落 `current_verdict`：受其影响的 AC 按 `HOLD_DECISION`（已实测、标准冲突或不清）或 `GATE_BLOCKED`（未能执行；`🚫` 对应归因 UNAUTHORIZED）落当前判定，标记本身进 `governance_flags` 与 12 图标计数。
- `intervention` 在任务书登记表只用 none/continue/clarify/revise/authorize/unblock/tech-followup；decide/watch 仅报告层。
- `GATE_BLOCKED` 必须有 `attribution`；执行层 Run/Case verdict 允许写作 `BLOCKED=<归因>`，两者同码。
- 复测 Run 必须有 `retest_outcome`；`NO_REPRO` 与 `INVALID` 不得成为基线。
- `SKIP_EVIDENCED` 必须有 `evidence_ref`。
- `HOLD_DECISION` 必须有 `owner` 和 `due_or_trigger`。
- `NEEDS_CLARIFICATION` / `REVISION_REQUIRED` / `PROHIBITED` 未关闭时，报告不得为 FINAL 系。

## 11. 校验规则

### 11.1 任务书校验

- AC/Case 状态列与登记表不得包含 `✅ ❌ ◐ ⏸️ 👀`，三处同扫：AC 表状态列、状态与图标登记表的 `display_icon`、AC 行首前缀；需求归宿四桶表头与冲突登记节的 `⏸️` 桶位豁免。
- `⏭️` 必须有存在性证据。
- `⛔` 必须有归因和解除条件。
- `🚫` 必须有禁止依据。
- `❓/⚠️` 必须有责任人和期限。
- 存在未关闭 `❓/⚠️/🚫` 时，受影响范围不得执行。
- 头部必须有六值 `执行就绪`，且与登记表逐项一致；取值按 §7.3 判定（READY 系指 READY_TO_EXECUTE 与 PARTIAL_READY）。
- 存在非 ○ 状态时，必须有状态与图标登记表。

### 11.2 报告校验

- 状态列不得包含 `○`。
- `◐` 必须导致 INTERIM。
- `👀` 只允许出现在 INTERIM。
- `⏸️` 必须区分「要件齐」与「缺要件」。
- `⛔` 必须带六类归因。
- `❓/⚠️/🚫` 未关闭时，报告不得为 FINAL 系。
- 启动指令或红线明示禁止的 L2 动作记 `⛔` 并附原文（可 FINAL-WITH-GAPS）；`🚫` 只用于任务书含恒定禁止项或执行中发现越权，二者不混用。
- 当前判定必须有 `current_run_id` 和证据。
- 旧基线 Run 必须标记 `SUPERSEDED`，不得被当前报告读取；每个 AC/Case 只有一条 `CURRENT`。
- **复测 Run 必须写 `supersedes_run_id`**（有效复测 Run：`retest_outcome` 不属于 `NO_REPRO`/`INVALID`；较晚 PARTIAL 复测 Run 与未复现复测不适用）。
- 报告必须由当前判定生成，不得手工拼接历史结论。
- 有复测时头部必须有重签头；逐 AC 状态 == 当前判定表 == 台账状态。
- `NO_REPRO` 或 `INVALID` 的复测 Run 被用作 `current_run_id`、建立替代链或落 `supplemental_run_ids`=报告失效。
- 一致性闸与唯一 CURRENT 按本轮报告根内核对，不得拿旧轮冻结报告与新轮台账相比；旧轮记录只作身份索引。
- 重签未重算头部、跨状态族重签仍沿用旧文件名、或对已收口轮次重签=报告失效。
- 头部必须有 `结论可用性`，且与条目状态一致（INTERIM 不得标 CONCLUSION_USABLE）。
- 头部必须有 `轮次闭合状态` 与 `轮次门禁`，闭合状态与报告状态、结论可用性按 §8.4 一致；`UNCLOSED` 不得在任何对外表述中标记为完成。

## 12. 示例

### 12.1 任务书片段

```text
执行就绪: PARTIAL_READY

<AC-ID> ○ 正常提交后列表回显与输入一致
<AC-ID> ⏭️ 旧版页面已下线，证据=路由 404
<AC-ID> ⛔ 外部审批未确认，归因=UNAUTHORIZED，解除=获得审批窗口，证据=待开局对账卡请求
<AC-ID> 🚫 禁止在生产执行真实扣款，替代=沙箱等效样例
<AC-ID> ❓ 边界档口径待产品裁定，owner=产品，due=<日期>
<AC-ID> ⚠️ PRD 与设计冲突，需修订，owner=测试架构
```

### 12.2 报告片段

```text
结论可用性: CONCLUSION_USABLE

<AC-ID> ✅ PASS，current_run=<Run-ID>，主证=<Evidence-ID>
<AC-ID> ⏭️ SKIP_EVIDENCED，不计产品验证
<AC-ID> ⛔ GATE_BLOCKED，归因=UNAUTHORIZED（已异步请求未答复），可 WITH-GAPS
<AC-ID> 🚫 PROHIBITED，治理事件，已移出执行范围
<AC-ID> ⏸️ HOLD_DECISION，已实测，待产品裁定
```

### 12.3 当前判定与历史替代

```yaml
current_judgment:
  ac_id: <AC-ID>
  case_id: <Case-ID>
  current_run_id: RUN-009
  current_verdict: PASS
  observed_at: <ISO-8601>
  evidence_ref: E-009
  attribution: null
  retest_reason: FIX_VERIFICATION
  retest_outcome: PASS
  supersedes_run_id: RUN-008
  entry_form: GUI
  evidence_kind: PAGE
  input_fidelity: REAL_INPUT
  action_origin: REAL_ENTRY_ACTION
  equivalence_ref: null
  supplemental_run_ids: []
  history_status: CURRENT

history_run:
  run_id: RUN-008
  case_id: <Case-ID>
  verdict: FAIL
  observed_at: <ISO-8601>
  evidence_ref: E-008
  history_status: SUPERSEDED
  superseded_by_run_id: RUN-009
```

## 13. 反模式

| 反模式 | 正确做法 |
|---|---|
| 任务书状态列写 `⏸️` | 改为 `○ + 冲突登记`，执行后再落 `⏸️` |
| 把需求归宿四桶的 `⏸️` 桶位或 D3 矩阵的 `🚫` 格误报为违规 | 桶位与矩阵记号不是状态图标；只拦状态列与登记表 |
| 报告保留 `○` | 转为 `⛔`、`⏭️` 或移出范围 |
| 用 `❓` 表示未测 | 任务书未测用 `○`，报告未测转 `⛔`/`⏭️`/移出范围；`❓` 只表示需澄清 |
| 用 `⚠️` 表示一般风险 | 任务书冲突才用 `⚠️`；执行受阻用 `⛔` |
| 用 `⏭️` 表示未测 | `⏭️` 必须有未实现/不适用证据 |
| 用 `👀` 表示普通待办 | 任务书普通待办用 `○`，报告中不得出现 `○`；`👀` 只用于收判等待 |
| 用 `🔧` 直接判 UAT 缺陷 | 先记 TECH-OBS，关联入口失败才判 ❌ |
| 另造执行就绪短格式或第二套枚举 | 头部只用六值 `执行就绪` |
| 复测后只追加历史、不更新当前判定 | 写 `current_run_id` 和 `supersedes_run_id`，旧基线标 `SUPERSEDED` |
| 把较晚 PARTIAL Run 当成新基线并建立替代链 | PARTIAL 只进 `supplemental_run_ids` |
| 用历史 report 拼接当前报告 | 报告只读 `history_status: CURRENT` |
| 删除旧 Run 或旧证据来「刷新」报告 | 标 `SUPERSEDED` 保留审计，不物理删除 |

## 14. 变更控制

- 新增或废弃图标必须升级本规范版本。
- 不得重新定义、不得直接删除既有图标；只能新增或废弃。
- 废弃图标必须保留至少一个版本的迁移说明。
- 图标变更必须同步更新：任务书模板、报告模板、校验器、示例和机器字段字典。
- ACG 主本与 SUA 镜像必须字节一致；任何一侧单独修订视为同步未完成。

## 15. 速查口径

```text
任务书：○ ⏭️ ⛔ 🚫 ❓ ⚠️ 📝 🔧
报告：✅ ❌ ◐ ⏭️ ⏸️ ⛔ 👀 ❓ ⚠️ 🚫 📝 🔧

执行就绪六值：READY_TO_EXECUTE / PARTIAL_READY / NEEDS_CLARIFICATION / REVISION_REQUIRED / PROHIBITED / GATE_BLOCKED
结论可用性两值：CONCLUSION_USABLE / RETEST_REQUIRED
轮次闭合状态三值：UNCLOSED / GAPPED / COMPLETE（未闭合不得标记完成）

❓ 要澄清，⚠️ 要修订，🚫 不得做，⛔ 要解锁，
⏸️ 要裁定，👀 要收判，◐ 要补证，⏭️ 只核证据。
复测：当前判定实时覆盖，旧基线标 SUPERSEDED，不删除、不参与当前判定；NO_REPRO/INVALID 的复测 Run 不成基线。
```
