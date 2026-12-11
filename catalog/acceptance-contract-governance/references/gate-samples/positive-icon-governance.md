# 图标与当前判定正样例（虚构）

## 任务书头部

```text
执行就绪: PARTIAL_READY
```

- 对账摘要：需求 N 条→覆盖 K/⏭️ P/⏸️ Q/纯未覆盖 0

四桶表头的 `⏸️` 是需求处置桶位，不是 AC 状态图标；本片段合法。头部结论与下方登记一致：无未关闭 ❓（NEEDS_CLARIFICATION）/⚠️（REVISION_REQUIRED）/🚫（PROHIBITED），存在有归因的局部 ⛔（GATE_BLOCKED），且至少一项 ○（PLANNED）可执行。

## 状态与图标登记（开放项）

| AC-ID | status_code | display_icon | intervention | owner | due_or_trigger | evidence_ref | attribution | closure |
|---|---|---|---|---|---|---|---|---|
| <AC-ID> | PLANNED | ○ | continue | null | null | null | null | N/A |
| <AC-ID> | SKIP_EVIDENCED | ⏭️ | none | null | null | <存在性证据> | null | N/A |
| <AC-ID> | GATE_BLOCKED | ⛔ | unblock | <owner> | <解除条件> | <对账卡异步请求 #n 时间戳或明示禁止原文> | UNAUTHORIZED | N/A |

任务书 AC 状态列不含 `✅/❌/◐/⏸️/👀`。

## 已关闭治理标记（字段齐备示例，不参与执行就绪判定）

| AC-ID | status_code | display_icon | intervention | owner | due_or_trigger | evidence_ref | attribution | closure |
|---|---|---|---|---|---|---|---|---|
| <AC-ID> | NEEDS_CLARIFICATION | ❓ | clarify | <owner> | <期限> | <澄清记录> | null | 已澄清，AC 回到 ○ |
| <AC-ID> | REVISION_REQUIRED | ⚠️ | revise | <owner> | <期限> | <修订记录> | null | 已修订 |
| <AC-ID> | PROHIBITED | 🚫 | authorize | <owner> | <期限> | <禁止依据> | null | 已移出范围 |

## 报告头部

```text
报告状态: FINAL-WITH-GAPS
结论可用性: CONCLUSION_USABLE
轮次门禁: 通过 10/未过 0
轮次闭合状态: GAPPED
输入: <task-book-ID>@<criteria-hash>
```

## 当前判定

| AC-ID | Case-ID | current_run_id | current_verdict | observed_at | evidence_ref | attribution | failure_attribution | retest_reason | retest_outcome | supersedes_run_id | supplemental_run_ids | history_status | entry_form | evidence_kind | input_fidelity | action_origin | equivalence_ref |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| <AC-ID> | <Case-ID-A> | RUN-009 | PASS | 2026-01-02T00:00Z | E-009 | N/A | null | FIX_VERIFICATION | PASS | RUN-008 | N/A | CURRENT | GUI | PAGE | REAL_INPUT | REAL_ENTRY_ACTION | N/A |
| <AC-ID> | <Case-ID-B> | RUN-004 | GATE_BLOCKED | 2026-01-01T00:00Z | E-004 | UNAUTHORIZED | null | N/A | N/A | N/A | N/A | CURRENT | GUI | ATTRIBUTION | N/A | N/A | N/A |
| <AC-ID> | <Case-ID-C> | RUN-006 | HOLD_DECISION | 2026-01-01T00:00Z | E-006 | N/A | null | DECISION_REQUIRED | STILL_FAIL | N/A | N/A | CURRENT | GUI | PAGE | REAL_INPUT | REAL_ENTRY_ACTION | N/A |

## 历史 Run

| run_id | case_id | verdict | observed_at | evidence_ref | history_status | superseded_by_run_id |
|---|---|---|---|---|---|---|
| RUN-008 | <Case-ID-A> | FAIL | 2026-01-01T00:00Z | E-008 | SUPERSEDED | RUN-009 |

报告只读取 `history_status: CURRENT` 的记录；RUN-008 保留审计但不参与当前结论。HOLD_DECISION 要件齐（裁定责任人与默认建议见待定性缺陷），合法外部 GATE_BLOCKED，归因 UNAUTHORIZED（E-004 为开局对账卡异步请求的时间戳记录，未答复）使报告为 FINAL-WITH-GAPS；无 ◐（PARTIAL）、活动 👀（WAITING）或未关闭治理事件，结论可用性为 CONCLUSION_USABLE。
