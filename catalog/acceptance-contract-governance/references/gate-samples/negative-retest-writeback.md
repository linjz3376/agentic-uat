# 复测回写与报告一致性负样例（虚构）

| 缺陷锚 | 虚构记录 | 必须输出 |
|---|---|---|
| CHAT_ONLY_RETEST | doc=writeback; retest=RUN-009; judgment=yes; repro_segment=no; ledger=no; resign=no | WRITEBACK_MISSING |
| RESIGN_ONLY | doc=writeback; retest=RUN-009; judgment=no; repro_segment=no; ledger=no; resign=yes | WRITEBACK_MISSING |
| DEFECT_RETEST_NA | doc=writeback; retest=RUN-009; kind=fix_verification; judgment=yes; repro_segment=N/A; ledger=yes; resign=yes | WRITEBACK_MISSING |
| NO_RESIGN | doc=writeback; retest=RUN-009; report_signed=yes; judgment=yes; repro_segment=yes; ledger=yes; resign=no | WRITEBACK_MISSING |
| RETEST_BEFORE_REPORT | doc=writeback; retest=RUN-011; report_signed=no; judgment=yes; repro_segment=yes; ledger=yes; resign=pending_closing | PASS_NO_VIOLATION |
| REPORT_STALE_FAIL | doc=consistency; report=AC-1:FAIL; current=AC-1:PASS; ledger=AC-1:复测通过 | REPORT_INCONSISTENT |
| LEDGER_STALE_OPEN | doc=consistency; report=AC-1:PASS; current=AC-1:PASS; ledger=AC-1:open | REPORT_INCONSISTENT |
| LEDGER_PASS_CURRENT_FAIL | doc=consistency; report=AC-1:FAIL; current=AC-1:FAIL; ledger=AC-1:复测通过 | REPORT_INCONSISTENT |
| PARTIAL_CONSISTENT | doc=consistency; report=AC-1:PASS,AC-2:FAIL; current=AC-1:PASS,AC-2:PASS; ledger=AC-1:复测通过 | REPORT_INCONSISTENT |
| RESIGN_OVERWRITTEN | doc=resign; entries=overwrite | RESIGN_NOT_APPENDED |
| RETEST_NEW_SCRIPT | doc=repro; fields=full; steps=3; evidence=present; retest_steps=rewritten | REPRO_SCRIPT_REWRITTEN |
| REPRO_ONE_LINER | doc=repro; fields=summary; steps=0; evidence=none; retest_steps=same | REPRO_RECORD_INVALID |
| REPRO_NOT_PERSISTED | doc=repro; fields=full; steps=3; evidence=present; retest_steps=same; persisted=no | REPRO_NOT_PERSISTED |
| ORIGINAL_STEPS_REWRITTEN | doc=repro; fields=full; steps=3; evidence=present; retest_steps=original_rewritten; persisted=yes | REPRO_ORIGINAL_REWRITTEN |
| WRITEBACK_COMPLETE | doc=writeback; retest=RUN-009; judgment=yes; repro_segment=yes; ledger=yes; resign=yes | PASS_NO_VIOLATION |
| CONSISTENT_ALL_PASS | doc=consistency; report=AC-1:PASS,AC-2:FAIL; current=AC-1:PASS,AC-2:FAIL; ledger=AC-1:复测通过,AC-2:仍失败 | PASS_NO_VIOLATION |
| NO_RETEST_NO_RESIGN | doc=writeback; retest=none; judgment=yes; repro_segment=N/A; ledger=N/A; resign=N/A | PASS_NO_VIOLATION |
| NON_DEFECT_RETEST_NA | doc=writeback; retest=RUN-010; kind=evidence_completion; judgment=yes; repro_segment=N/A; ledger=N/A; resign=yes | PASS_NO_VIOLATION |
| PRECONDITION_NOT_REBUILT_PASS | doc=validity; precondition_rebuilt=no; build_recorded=yes; change_basis=present; result=expected; outcome=PASS | RETEST_INVALID |
| PRECONDITION_NOT_REBUILT_FAIL | doc=validity; precondition_rebuilt=no; build_recorded=yes; change_basis=present; result=defect; outcome=STILL_FAIL | RETEST_INVALID |
| BUILD_NOT_RECORDED | doc=validity; precondition_rebuilt=yes; build_recorded=no; change_basis=present; result=expected; outcome=PASS | RETEST_INVALID |
| SAME_BUILD_NO_CHANGE_BASIS | doc=validity; precondition_rebuilt=yes; build_recorded=yes; change_basis=none; result=expected; outcome=PASS | RETEST_NO_REPRO |
| SAME_BUILD_STILL_FAIL | doc=validity; precondition_rebuilt=yes; build_recorded=yes; change_basis=none; result=defect; outcome=STILL_FAIL | PASS_NO_VIOLATION |
| RR_NOT_IN_LEDGER | doc=carrier; rr_in_ledger=no; retest_source=memory | RR_NOT_PORTABLE |
| RR_EVIDENCE_MISSING | doc=repro; fields=full; steps=3; evidence=present; evidence_on_disk=no; link_line=yes; retest_steps=same; persisted=yes | REPRO_EVIDENCE_MISSING |
| RR_NO_LINK | doc=repro; fields=full; steps=3; evidence=present; evidence_on_disk=yes; link_line=no; retest_steps=same; persisted=yes | REPRO_RECORD_INVALID |
| NO_REPRO_AS_BASELINE | doc=baseline; run=reverify; coverage=FULL; retest_outcome=NO_REPRO; used_as_current=yes | BASELINE_INVALID |
| RESIGN_HEADER_STALE | doc=resign_header; verdict_changed=yes; header_recomputed=no | RESIGN_HEADER_STALE |
| RESIGN_CROSS_FAMILY_IN_PLACE | doc=resign_file; family_changed=yes; renamed=no; old_to_appendix=no; round_state=RUNNING | REPORT_NAME_STATE_MISMATCH |
| RESIGN_CLOSED_ROUND | doc=resign_file; family_changed=no; renamed=no; round_state=CLOSED; resigned=yes | RESIGN_CLOSED_ROUND |
| CHANGE_BASIS_BUILD_CHANGED | doc=validity; precondition_rebuilt=yes; build_recorded=yes; change_basis=build_changed; result=expected; outcome=PASS | PASS_NO_VIOLATION |
| RESIGN_HEADER_RECOMPUTED | doc=resign_header; verdict_changed=yes; header_recomputed=yes; renamed=no | PASS_NO_VIOLATION |
| RESIGN_CROSS_FAMILY_REISSUED | doc=resign_file; family_changed=yes; renamed=yes; old_to_appendix=yes; round_state=RUNNING | PASS_NO_VIOLATION |
| RESIGN_SAME_FAMILY_IN_PLACE | doc=resign_file; family_changed=no; renamed=no; round_state=RUNNING; resigned=yes | PASS_NO_VIOLATION |

正例对照：轮内复测尚未签发报告时第 4 件记「待收口签发」（收口首次签发不带重签头）合法；无复测时不要求重签头；四件套齐且报告、当前判定、台账一致是合法闭环；非 ❌ 的复测（补证、解除后复验）第 2/3 件记 N/A 合法；构建已变（或台账、启动指令给出修复声明）且前置按原记录重建的通过是合法通过；同构建无变更依据但缺陷仍在记「仍失败」合法；重签重算头部且遵守文件规则（同族原地、跨族重新签发且旧版本入 appendix、只在收口前）是合法重签。不得把「台账记为仍失败且报告仍为 ❌」误报为不一致，也不得把「无复测」误报为缺重签。同构建且无变更依据的「通过」不是通过而是「未复现」，其 Run 不成基线；前置不可重建或构建未记录的复测不成立；RR 不在台账不得凭记忆复测。
