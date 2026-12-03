# 交付物闭环负样例（虚构）

| 缺陷锚 | 虚构记录 | 必须输出 |
|---|---|---|
| BACKLOG_IN_REPORT_ONLY | doc=backlog; open_items=3; persisted=report_only; file=present | BACKLOG_NOT_PERSISTED |
| BACKLOG_MISSING_WHEN_OPEN | doc=backlog; open_items=2; persisted=living_doc; file=absent | BACKLOG_MISSING |
| BACKLOG_NO_ID | doc=backlog_entry; type=补测; id=none; owner=<role>; due=<date> | BACKLOG_FIELD_MISSING |
| BACKLOG_NO_OWNER | doc=backlog_entry; type=递单; id=BL-001; owner=none; due=2026-12-10 | BACKLOG_FIELD_MISSING |
| BACKLOG_NO_DUE | doc=backlog_entry; type=未触; id=BL-002; owner=<role>; due=none | BACKLOG_FIELD_MISSING |
| BACKLOG_AUTO_CLOSED | doc=backlog_entry; type=递单; id=BL-003; owner=<role>; due=<date>; close_event=round_end | BACKLOG_AUTO_CLOSED |
| CLEANUP_MISSING | doc=cleanup; seeded=yes; list=absent | CLEANUP_MISSING |
| CLEANUP_OPEN_ITEM | doc=cleanup; seeded=yes; list=present; items=3; cleared=2; residual=0; open=1; residual_disposition=none; in_backlog=no | CLEANUP_NOT_CLOSED |
| RESIDUAL_NO_DISPOSITION | doc=cleanup; seeded=yes; list=present; items=2; cleared=1; residual=1; open=0; residual_disposition=none; in_backlog=no | RESIDUAL_NO_DISPOSITION |
| RESIDUAL_NOT_IN_BACKLOG | doc=cleanup; seeded=yes; list=present; items=2; cleared=1; residual=1; open=0; residual_disposition=present; in_backlog=no | RESIDUAL_NOT_IN_BACKLOG |
| AUDIT_UNCHECKED_NO_EXIT | doc=audit; unchecked=2; unchecked_exit=none | AUDIT_EXIT_MISSING |
| RISK_ACCEPT_EXPIRED | doc=risk; expired=1; in_backlog=no | RISK_EXPIRED_UNHANDLED |
| RISK_EXPIRED_CLOSED | doc=risk; expired=1; in_backlog=yes; closed_by=expiry | RISK_EXPIRED_CLOSED |
| FALLBACK_NOT_BACKFILLED | doc=fallback; chat_only=yes; writable_location=no; pointer=none; write_granted_later=yes; backfilled=no | FALLBACK_NOT_BACKFILLED |
| FALLBACK_NO_POINTER | doc=fallback; chat_only=yes; writable_location=yes; pointer=none | BACKFILL_POINTER_MISSING |
| FALLBACK_TIME_MISSING | doc=fallback; chat_only=yes; writable_location=yes; pointer=present; write_granted_later=yes; backfilled=yes; backfill_time_in_header=no | BACKFILL_TIME_MISSING |
| MATRIX_ROW_MISSING | doc=matrix; tree=18; rows=14; unmapped_tree_entries=1; empty_dims=0 | MATRIX_INCOMPLETE |
| MATRIX_DIM_EMPTY | doc=matrix; tree=18; rows=14; unmapped_tree_entries=0; empty_dims=1 | MATRIX_INCOMPLETE |
| MATRIX_GATE_UNRESOLVED | doc=matrix; tree=18; rows=14; unmapped_tree_entries=0; empty_dims=0; unresolved_gates=1 | MATRIX_GATE_UNRESOLVED |
| OUT_OF_SCOPE_AS_NA | doc=handoff; backlog=3; mapped=2; na=1; na_reason=out_of_scope | OUT_OF_SCOPE_AS_NA |
| NA_WITHOUT_REASON | doc=handoff; backlog=3; mapped=3; na=1; na_reason=none | NA_REASON_MISSING |
| BACKLOG_ITEM_AC_NOT_FOUND | doc=handoff; backlog=3; mapped=3; ac_not_found=1 | AC_ID_NOT_FOUND |
| BACKLOG_UNASSIGNED | doc=handoff; backlog=3; mapped=2 | BACKLOG_ITEM_UNASSIGNED |
| NO_BACKLOG_DECLARED | doc=handoff; backlog=0; mapped=0 | PASS_NO_VIOLATION |
| BACKLOG_FULLY_MAPPED | doc=handoff; backlog=3; mapped=3; na=0; ac_not_found=0 | PASS_NO_VIOLATION |
| OUT_OF_SCOPE_KEPT_OPEN | doc=handoff; backlog=3; mapped=2; out_of_scope_open=1; ac_not_found=0 | PASS_NO_VIOLATION |
| CLOSURE_COMPLETE | doc=cleanup; seeded=yes; list=present; items=3; cleared=2; residual=1; open=0; residual_disposition=present; in_backlog=yes | PASS_NO_VIOLATION |

字段口径：`mapped`=落到新 AC/⛔ 挂链/显式 N/A 的条目数；`out_of_scope_open`=记「范围外·保持 OPEN」的条目数；`tree`=§1 树条目数（18），`rows`=矩阵行数（合并行后 14），缺行用 `unmapped_tree_entries` 表达，不用 rows 与 tree 相等判断。

正例对照：无待办、全承接、范围外保持 OPEN、清场闭环（含带处置且已登记待办的残留）都是合法终态。不得把「范围外保持 OPEN」误报为漏承接，也不得把「无待办」误报为缺文件。
