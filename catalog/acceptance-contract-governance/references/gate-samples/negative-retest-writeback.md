# 复测回写与报告一致性负样例（虚构）

| 缺陷锚 | 虚构记录 | 必须输出 |
|---|---|---|
| CHAT_ONLY_RETEST | doc=writeback; retest=RUN-009; judgment=yes; repro_segment=no; ledger=no; resign=no | WRITEBACK_MISSING |
| RESIGN_ONLY | doc=writeback; retest=RUN-009; judgment=no; repro_segment=no; ledger=no; resign=yes | WRITEBACK_MISSING |
| DEFECT_RETEST_NA | doc=writeback; retest=RUN-009; kind=fix_verification; judgment=yes; repro_segment=N/A; ledger=yes; resign=yes | WRITEBACK_MISSING |
| NO_RESIGN | doc=writeback; retest=RUN-009; judgment=yes; repro_segment=yes; ledger=yes; resign=no | WRITEBACK_MISSING |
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

正例对照：无复测时不要求重签头；四件套齐且报告、当前判定、台账一致是合法闭环；非 ❌ 的复测（补证、解除后复验）第 2/3 件记 N/A 合法。不得把「台账记为仍失败且报告仍为 ❌」误报为不一致，也不得把「无复测」误报为缺重签。
