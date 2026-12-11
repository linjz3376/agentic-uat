# 图标与当前判定负样例（虚构）

| 缺陷锚 | 虚构记录 | 必须输出 |
|---|---|---|
| TASK_BOOK_PAUSE | doc=task_book; table=ac_status; cell=⏸️ 已执行待裁定 | TASK_BOOK_ILLEGAL_ICON |
| TASK_BOOK_REGISTRY_PAUSE | doc=task_book; table=registry_display; cell=⏸️ | TASK_BOOK_ILLEGAL_ICON |
| TASK_BOOK_PREFIX_PAUSE | doc=task_book; table=ac_prefix; cell=⏸️ AC-01-001 挂起待裁定 | TASK_BOOK_ILLEGAL_ICON |
| READY_HEADER_MISSING | doc=task_book; header=; registry=○ planned,⛔ open | READY_HEADER_MISSING |
| READY_SHORT_FORMAT | doc=task_book; header=READY; registry=○ planned | READY_SHORT_FORMAT |
| REPORT_PLANNED | doc=report; table=ac_status; cell=○ 待执行 | REPORT_ILLEGAL_ICON |
| MISSING_CURRENT | doc=report; table=ac_status; cell=✅ PASS; current_run_id=; evidence_ref= | CURRENT_JUDGEMENT_MISSING |
| RETEST_NO_SUPERSEDES | doc=current; run_kind=REVERIFY; coverage=FULL; retest_outcome=PASS; supersedes_run_id=; previous=RUN-008 | RETEST_CHAIN_MISSING |
| RETEST_NO_REPRO_NO_SUPERSEDES | doc=current; run_kind=REVERIFY; coverage=FULL; retest_outcome=NO_REPRO; supersedes_run_id=; previous=RUN-008 | PASS_NO_VIOLATION |
| HISTORY_NOT_SUPERSEDED | doc=history; case=CASE-X; runs=RUN-008:CURRENT,RUN-009:CURRENT | HISTORY_NOT_SUPERSEDED |
| PARTIAL_AS_BASELINE | doc=current; run_kind=REVERIFY; coverage=PARTIAL; supersedes_run_id=RUN-009; previous=RUN-008 | PARTIAL_AS_BASELINE |
| HISTORY_REPORT_SPLICE | doc=report; table=ac_status; cell=✅ PASS; current_verdict=FAIL | HISTORY_REPORT_SPLICE |
| UNRESOLVED_FINAL | doc=report; flags=❓,⚠️; report_state=FINAL; usability=CONCLUSION_USABLE | UNRESOLVED_FINAL |
| GATE_BLOCKED_NO_ATTRIBUTION | doc=registry; status_code=GATE_BLOCKED; display_icon=⛔; attribution= | GATE_BLOCKED_NO_ATTRIBUTION |
| USABILITY_MISMATCH | doc=report; flags=; report_state=INTERIM; usability=CONCLUSION_USABLE | USABILITY_MISMATCH |
| READINESS_MISMATCH | doc=task_book; header=READY_TO_EXECUTE; registry=❓ open,○ planned | READINESS_MISMATCH |
| TECH_PREREQ_IGNORED | doc=task_book; header=READY_TO_EXECUTE; registry=○ planned,🔧 open | READINESS_MISMATCH |
| BUCKET_NOT_VIOLATION | doc=task_book; table=bucket_header; cell=覆盖 K/⏭️ P/⏸️ Q/纯未覆盖 0 | PASS_NO_VIOLATION |
| ICON_CODE_MISMATCH | doc=registry; status_code=PASS; display_icon=❌; attribution= | ICON_CODE_MISMATCH |

正例对照：历史 Run 标 `SUPERSEDED` 并保留审计是合法的；需求归宿四桶表头与 D3 权限矩阵格内的 `⏸️`/`✅/❌/🚫` 不是状态图标；不得把「保留历史」误报为「历史未替代」，也不得把桶位误报为任务书违规。当前报告只读 `CURRENT` 判定。
