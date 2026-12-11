# 交付物闭环负样例（虚构）

| 缺陷锚 | 虚构记录 | 必须输出 |
|---|---|---|
| BACKLOG_IN_REPORT_ONLY | doc=backlog; open_items=3; persisted=report_only; file=present | BACKLOG_NOT_PERSISTED |
| BACKLOG_MISSING_WHEN_OPEN | doc=backlog; open_items=2; persisted=living_doc; file=absent | BACKLOG_MISSING |
| BACKLOG_NO_ID | doc=backlog_entry; type=补测; id=none; owner=<role>; due=<date>; close_event=ac_verdict_registered | BACKLOG_FIELD_MISSING |
| BACKLOG_NO_OWNER | doc=backlog_entry; type=递单; id=BL-001; owner=none; due=2026-12-10; close_event=received | BACKLOG_FIELD_MISSING |
| BACKLOG_NO_DUE | doc=backlog_entry; type=未触; id=BL-002; owner=<role>; due=none; close_event=ac_verdict_registered | BACKLOG_FIELD_MISSING |
| BACKLOG_NO_CLOSE_EVENT | doc=backlog_entry; type=补测; id=BL-005; owner=<role>; due=<date>; close_event=none | BACKLOG_FIELD_MISSING |
| BACKLOG_AUTO_CLOSED | doc=backlog_entry; type=递单; id=BL-003; owner=<role>; due=<date>; close_event=round_end | BACKLOG_AUTO_CLOSED |
| CLOSE_EVENT_UNKNOWN | doc=backlog_entry; type=补测; id=BL-004; owner=<role>; due=<date>; close_event=operator_signed | CLOSE_EVENT_UNKNOWN |
| CLEANUP_MISSING | doc=cleanup; seeded=yes; list=absent | CLEANUP_MISSING |
| CLEANUP_OPEN_ITEM | doc=cleanup; seeded=yes; list=present; items=3; cleared=2; residual=0; open=1; residual_disposition=none; in_backlog=no | CLEANUP_NOT_CLOSED |
| RESIDUAL_NO_DISPOSITION | doc=cleanup; seeded=yes; list=present; items=2; cleared=1; residual=1; open=0; residual_disposition=none; in_backlog=no | RESIDUAL_NO_DISPOSITION |
| RESIDUAL_NOT_IN_BACKLOG | doc=cleanup; seeded=yes; list=present; items=2; cleared=1; residual=1; open=0; residual_disposition=present; in_backlog=no | RESIDUAL_NOT_IN_BACKLOG |
| AUDIT_UNCHECKED_NO_EXIT | doc=audit; unchecked=2; unchecked_exit=none | AUDIT_EXIT_MISSING |
| RISK_ACCEPT_EXPIRED | doc=risk; expired=1; in_backlog=no | RISK_EXPIRED_UNHANDLED |
| RISK_EXPIRED_CLOSED | doc=risk; expired=1; in_backlog=yes; closed_by=expiry | RISK_EXPIRED_CLOSED |
| FALLBACK_NOT_BACKFILLED | doc=fallback; chat_only=yes; writable_location=no; package=none; handover_declared=yes; write_granted_later=yes; backfilled=no | FALLBACK_NOT_BACKFILLED |
| BACKFILL_PACKAGE_MISSING | doc=fallback; chat_only=yes; writable_location=yes; package=none; handover_declared=yes | BACKFILL_PACKAGE_MISSING |
| FALLBACK_PACKAGE_SUMMARY_ONLY | doc=fallback; chat_only=yes; writable_location=yes; package=summary_only; open_items=3; handover_declared=yes | BACKFILL_ITEMS_NOT_CARRIED |
| FALLBACK_TIME_MISSING | doc=fallback; chat_only=yes; writable_location=yes; package=full; handover_declared=yes; write_granted_later=yes; backfilled=yes; backfill_time_in_header=no | BACKFILL_TIME_MISSING |
| BACKFILL_NO_HANDOVER_DECL | doc=fallback; chat_only=yes; writable_location=no; package=none; handover_declared=no | BACKFILL_HANDOVER_MISSING |
| BACKFILL_ITEMS_LOST | doc=backfill; backfilled=yes; open_items_in_report=3; items_registered=0 | BACKFILL_ITEMS_LOST |
| CARD_NONE_WITH_PACKAGE | doc=opening_card; source=package; declared=none; package_found=yes | CARD_FALSE_NONE |
| LAUNCH_CARRIED_CARD_NONE | doc=opening_card; source=launch; declared=none; text_carried=yes | CARD_FALSE_NONE |
| LAUNCH_SAYS_YES_NO_TEXT | doc=opening_card; source=launch; declared=yes_incomplete; text_carried=no; async_requested=no; conclusion_used=yes | BACKFILL_INCOMPLETE_USED |
| GEN_ACCEPTED_SUMMARY | doc=generation; package=summary_only; entries_mapped=yes | GEN_SUMMARY_ACCEPTED |
| CARD_AFTER_BACKFILL | doc=opening_card; source=package; declared=yes; package_found=yes; card_emitted_first=no; backfilled=yes | CARD_ORDER_VIOLATION |
| LAUNCH_NO_TEXT_CARD_FULL | doc=opening_card; source=launch; declared=yes; card_emitted_first=yes; text_carried=no; package=none; backfilled=yes | BACKFILL_WITHOUT_SOURCE |
| POINTER_UNAUTHORIZED_WRITE | doc=backfill; package_location_authorized=no; pointer_written=yes | POINTER_UNAUTHORIZED |
| MATRIX_ROW_MISSING | doc=matrix; tree=18; rows=14; unmapped_tree_entries=1; empty_dims=0 | MATRIX_INCOMPLETE |
| MATRIX_DIM_EMPTY | doc=matrix; tree=18; rows=14; unmapped_tree_entries=0; empty_dims=1 | MATRIX_INCOMPLETE |
| MATRIX_GATE_UNRESOLVED | doc=matrix; tree=18; rows=14; unmapped_tree_entries=0; empty_dims=0; unresolved_gates=1 | MATRIX_GATE_UNRESOLVED |
| OUT_OF_SCOPE_AS_NA | doc=handoff; scope=block; backlog=3; mapped=2; na=1; na_reason=out_of_scope | OUT_OF_SCOPE_AS_NA |
| NA_WITHOUT_REASON | doc=handoff; scope=block; backlog=3; mapped=3; na=1; na_reason=none | NA_REASON_MISSING |
| FULL_ROUND_OUT_OF_SCOPE | doc=handoff; scope=full; backlog=4; mapped=3; na=0; out_of_scope_open=1; carried_open=0 | FULL_ROUND_OUT_OF_SCOPE |
| EXTERNAL_AS_NA | doc=handoff; scope=block; backlog=3; mapped=3; na=1; na_reason=covered; na_external=1 | EXTERNAL_TYPE_AS_NA |
| EXTERNAL_AS_OUT_OF_SCOPE | doc=handoff; scope=block; backlog=3; mapped=2; out_of_scope_open=1; oos_external=1; carried_open=0 | EXTERNAL_TYPE_OUT_OF_SCOPE |
| BACKLOG_ITEM_AC_NOT_FOUND | doc=handoff; scope=block; backlog=3; mapped=3; ac_not_found=1 | AC_ID_NOT_FOUND |
| BACKLOG_UNASSIGNED | doc=handoff; scope=block; backlog=3; mapped=2 | BACKLOG_ITEM_UNASSIGNED |
| NO_BACKLOG_DECLARED | doc=handoff; scope=block; backlog=0; mapped=0 | PASS_NO_VIOLATION |
| BACKLOG_FULLY_MAPPED | doc=handoff; scope=full; backlog=3; mapped=3; na=0; ac_not_found=0 | PASS_NO_VIOLATION |
| OUT_OF_SCOPE_KEPT_OPEN | doc=handoff; scope=block; backlog=3; mapped=2; out_of_scope_open=1; ac_not_found=0 | PASS_NO_VIOLATION |
| CARRIED_OPEN_OK | doc=handoff; scope=full; backlog=3; mapped=2; na=0; out_of_scope_open=0; carried_open=1; ac_not_found=0 | PASS_NO_VIOLATION |
| CLOSURE_COMPLETE | doc=cleanup; seeded=yes; list=present; items=3; cleared=2; residual=1; open=0; residual_disposition=present; in_backlog=yes | PASS_NO_VIOLATION |
| DEFER_OK | doc=opening_card; source=launch; declared=yes; deferred=yes; text_carried=yes; items_registered=3; entry_closed=no | PASS_NO_VIOLATION |
| BACKFILL_CHAIN_OK | doc=opening_card; source=package; declared=yes; package_found=yes; card_emitted_first=yes; backfilled=yes; items_registered=3; defects_registered=1; entry_closed=yes; n_appended=3; time_in_header=yes | PASS_NO_VIOLATION |

字段口径：`scope`=block（块级书）或 full（全域任务书）；`mapped`=落到新 AC/⛔ 挂链/显式 N/A 的条目数；`na`/`na_external`=记 N/A 的条目数/其中属外部关闭类的数量；`out_of_scope_open`/`oos_external`=记「范围外·保持 OPEN」的条目数/其中属外部关闭类的数量；`carried_open`=记「携带·保持 OPEN」的条目数；`tree`=§1 树条目数（18），`rows`=矩阵行数（合并行后 14），缺行用 `unmapped_tree_entries` 表达，不用 rows 与 tree 相等判断；`close_event` 取值须在关闭事件表内（ac_verdict_registered / ruling_recorded / resolved_with_anchor / signed_or_revoked / cleanup_verified / received / backfilled），`round_end`/`read`/`out_of_scope`/`expiry` 属自动关闭、优先判为违规；`package`=none（无包）/ summary_only（只有摘要）/ full（含报告正文、execution-log 快照、未关闭项条目与缺陷条目）；`card_emitted_first`/`n_appended`/`time_in_header`=开局补落盘链路的出卡顺序、卡上新增条目数与报告头时间；`deferred`=已记「顺延」（只顺延报告落盘，条目仍登记，补落盘条目保持 OPEN）；`package_location_authorized`/`pointer_written`=原包位置是否在本轮获准写入范围、是否写了已迁入指针。

正例对照：无待办、全承接、范围外保持 OPEN（块级书的测试缺口类）、携带保持 OPEN（任何轮的外部关闭类）、清场闭环（含带处置且已登记待办的残留）、开局补落盘链路完整（卡记有→补落盘→登记条目与缺陷→关闭补落盘条目）、顺延合法（只顺延报告落盘、条目仍登记、补落盘条目保持 OPEN）都是合法终态。不得把「范围外保持 OPEN」或「携带保持 OPEN」误报为漏承接，也不得把「无待办」误报为缺文件。
