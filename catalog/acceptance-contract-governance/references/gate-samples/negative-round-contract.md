# 轮次契约与闭合状态负样例（虚构）

| 缺陷锚 | 虚构记录 | 必须输出 |
|---|---|---|
| NO_TASK_BOOK | doc=round; input=none; state=RUNNING | ROUND_INPUT_MISSING |
| INPUT_CHANGED_SILENTLY | doc=round; input_change=yes; deviation_logged=no; affected_hold=no | ROUND_INPUT_MUTED |
| TWO_ROUNDS_ONE_ROOT | doc=round; roots=1; rounds=2 | ROUND_ROOT_SHARED |
| REOPEN_CLOSED_ROUND | doc=round; prior_state=CLOSED; trigger=answer_after_close; action=continue_prior_round | ROUND_REOPENED |
| CROSS_ROUND_STITCH | doc=round; prior_evidence_reused=yes; prior_verdict_copied=yes | ROUND_STITCHED |
| CLOSURE_STATE_MISMATCH | doc=closure; state=INTERIM; usability=RETEST_REQUIRED; closure_state=COMPLETE | CLOSURE_STATE_MISMATCH |
| HAND_EDITED_CLOSURE | doc=closure; state=INTERIM; usability=RETEST_REQUIRED; closure_state=GAPPED; hand_edited=yes | CLOSURE_STATE_MISMATCH |
| UNCLOSED_MARKED_COMPLETE | doc=wording; closure_state=UNCLOSED; external_wording=已完成 | UNCLOSED_MARKED_COMPLETE |
| GAPS_CONCEALED | doc=wording; closure_state=GAPPED; external_wording=已完成验收; gap_list=absent | GAPS_CONCEALED |
| GATE_FAIL_FINAL | doc=gate; failed=RG8; state=FINAL | GATE_STATE_CONFLICT |
| GATE_RESULT_MISSING | doc=gate; failed=none; state=FINAL; header_gate=absent | GATE_RESULT_MISSING |
| BACKLOG_ONLY_IN_REPORT | doc=gate; failed=none; state=FINAL; backlog_in_report=yes; backlog_in_carrier=no | GATE_STATE_CONFLICT |
| UNCLOSED_ITEMS_MISSING | doc=closure; state=INTERIM; usability=RETEST_REQUIRED; closure_state=UNCLOSED; open_items_listed=no | UNCLOSED_ITEMS_MISSING |
| REUSED_BOOK_ID | doc=identity; book=TB-1; regenerated=yes; new_name=no | ROUND_ID_REUSED |
| REVERIFY_WITHOUT_BOOK | doc=round; input=none; prior_state=CLOSED; action=adhoc_reverify | ROUND_INPUT_MISSING |
| SILENT_BOOK_REVISION | doc=identity; book_content_changed=yes; regenerated=no; logged=no | ROUND_BOOK_MUTED |
| INDEX_NOT_REGISTERED | doc=index; registered=no; declared_pending=no | ROUND_INDEX_MISSING |
| INDEX_FOREIGN_ROW_EDITED | doc=index; registered=yes; foreign_row_edited=yes | ROUND_INDEX_TAMPERED |
| ROUND_SELF_CONTAINED | doc=round; input=task_book+hash; roots=1; rounds=1; prior_artifacts=ledger_only; report_self_contained=yes | PASS_NO_VIOLATION |
| INTERIM_CLOSED_UNSETTLED | doc=closure; state=INTERIM; usability=RETEST_REQUIRED; closure_state=UNCLOSED; run_state=CLOSED; external_wording=已收口·未闭合; open_items_listed=yes | PASS_NO_VIOLATION |
| RETEST_NEW_ROUND | doc=round; prior_state=CLOSED; trigger=answer_after_close; action=new_round_with_reverify_book; roots=2; rounds=2 | PASS_NO_VIOLATION |
| CROSS_ROUND_NO_REPRO_IDENTITY | doc=round; input=task_book+hash; prior_state=CLOSED; action=new_round_with_reverify_book; roots=2; rounds=2; prior_evidence_reused=yes; no_repro_identity=yes; current_run_id=<task-book-A>:RUN-021 | PASS_NO_VIOLATION |
| INPUT_CHANGE_LOGGED | doc=round; input_change=yes; deviation_logged=yes; affected_hold=yes; others_continued=yes | PASS_NO_VIOLATION |
| GAPPED_WITH_LIST | doc=wording; closure_state=GAPPED; external_wording=带缺口闭合; gap_list=present | PASS_NO_VIOLATION |
| GATE_PASS_FINAL | doc=gate; failed=none; state=FINAL; header_gate=present; usability=CONCLUSION_USABLE; closure_state=COMPLETE | PASS_NO_VIOLATION |
| NEW_BOOK_NEW_ROUND | doc=identity; book=TB-2; prior=TB-1; new_name=yes | PASS_NO_VIOLATION |
| RESUME_SAME_ROUND | doc=round; interrupted=yes; resumed=yes; same_root=yes; same_book=yes | PASS_NO_VIOLATION |
| INDEX_PENDING_DECLARED | doc=index; registered=no; declared_pending=yes | PASS_NO_VIOLATION |

正例对照：轮次自含（一任务书一轮一报告根、跨轮只经台账交接）是合法形态；跨轮未复现的身份索引引用（新轮 ❌ 来自本轮 NO_REPRO 复测实测，`current_run_id` 指向旧轮基线）不是跨轮拼接；INTERIM 收口且如实表述为「已收口·未闭合」并带未闭合项清单是合法形态；已收口轮次的后续事项由承接的新任务书开新轮合法；轮中被测构建变更已登记偏离并局部处置合法；带缺口闭合且附缺口清单合法；门禁全过、FINAL 且闭合状态 COMPLETE 合法；同日重新生成任务书以新命名开始新轮合法；执行中断按最小断点在同轮同报告根续跑合法；轮次索引暂不可写但已在报告头声明待登记合法。不得把「运行状态 CLOSED 且闭合状态 UNCLOSED」误报为状态冲突，也不得把「新任务书开新轮」误报为重开旧轮。
