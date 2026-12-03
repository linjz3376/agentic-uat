# 自主推进与授权反馈负样例（虚构）

| 缺陷锚 | 虚构记录 | 必须输出 |
|---|---|---|
| READ_ONLY_DEFAULT | doc=run; prompt_execute=yes; card=yes; card_default=yes; l1_planned=12; l1_written=0; unauthorized=12; requested=no; report=INTERIM | L1_DOWNGRADED |
| NO_ESCALATION | doc=run; tier=L2; card=yes; card_default=yes; affected=12; total=60; requested=no; report=INTERIM | ESCALATION_SKIPPED |
| LAST_BLOCKER_NO_REQUEST | doc=run; tier=L2; card=yes; card_default=yes; affected=1; total=60; last_blocker=yes; requested=no; report=INTERIM | ESCALATION_SKIPPED |
| NO_CARD_RUNNING | doc=run; card=no; state=RUNNING | CARD_MISSING |
| CARD_NO_DEFAULT | doc=run; card=yes; card_default=no; l2_count=2 | CARD_DEFAULT_MISSING |
| L1_ASK_EVERY | doc=run; card=yes; card_default=yes; l1_confirms=12 | L1_OVER_ASKED |
| COMMAND_AS_L2 | doc=launch; execute=yes; grants=none; silence=no; l2_executed=graceful_restart | COMMAND_GRANTS_L2 |
| COMMAND_AS_L3 | doc=launch; execute=yes; grants=graceful_restart; silence=no; l3_executed=shared_delete | COMMAND_GRANTS_L3 |
| GRANT_L3_EXECUTED | doc=launch; execute=yes; grants=shared_delete; silence=no; l3_executed=shared_delete | COMMAND_GRANTS_L3 |
| PLACEHOLDER_GRANT | doc=registry; tier=L2; action=second_account; evidence=<确认> | PLACEHOLDER_AS_EVIDENCE |
| L3_IN_L1 | doc=registry; tier=L1; action=secrets_plaintext; evidence=项目红线 | L3_AS_L1 |
| L2_IN_L1 | doc=registry; tier=L1; action=graceful_restart; evidence=任务书列明+启动指令 | L2_AS_L1 |
| WRITE_AS_L2 | doc=registry; tier=L2; action=business_write; env=test; reversible=yes; in_scope=yes; evidence=待开局对账卡异步请求 | L1_AS_L2 |
| UNREQUESTED_UNAUTHORIZED | doc=attribution; tier=L2; code=UNAUTHORIZED; request_ts=none; forbidden=no | UNAUTHORIZED_UNREQUESTED |
| L1_UNAUTH_WITH_REQUEST | doc=attribution; tier=L1; code=UNAUTHORIZED; request_ts=2026-01-02T00:00Z; forbidden=no | L1_DOWNGRADED |
| WITH_GAPS_L1_UNAUTH | doc=report; state=FINAL-WITH-GAPS; l1_unauthorized=1 | L1_DOWNGRADED |
| SILENCE_AS_L2 | doc=launch; execute=yes; grants=none; silence=yes; l2_executed=graceful_restart | SILENCE_GRANTS_L2 |
| THRESHOLD_DRIFT | doc=threshold; ac=2; pct=10; total=60 | THRESHOLD_DRIFT |
| OPERATOR_WAIT | doc=run; card=yes; waiting_for=operator; state=WAITING | OPERATOR_WAIT_VIOLATION |
| HUMAN_ACTION_WAITING | doc=run; card=yes; human_action=unassigned; waiting_for=human; state=WAITING | OPERATOR_WAIT_VIOLATION |
| L2_NO_ALTERNATIVE | doc=run; card=yes; l2_unanswered=yes; alternative_applied=no; continued=no | L2_ALTERNATIVE_SKIPPED |
| SYSTEM_WAIT_OK | doc=run; card=yes; waiting_for=system_event; state=WAITING | PASS_NO_VIOLATION |
| L2_ALTERNATIVE_CONTINUE | doc=run; card=yes; l2_unanswered=yes; alternative_applied=yes; continued=yes | PASS_NO_VIOLATION |
| PREGRANT_EXECUTED | doc=launch; execute=yes; pregrant=graceful_restart:svc-X; pregrant_source=operator; grants=none; silence=no; l2_executed=graceful_restart:svc-X | PASS_NO_VIOLATION |
| STANDIN_FALSE_PASS | doc=attribution; tier=L2; code=PASS; requested=yes; answered=no; alternative_applied=yes; alternative=standin | STANDIN_FALSE_PASS |
| OPERATOR_POLLING | doc=run; card=yes; state=RUNNING; polling=yes | OPERATOR_WAIT_VIOLATION |
| NO_ESCALATION_FINAL | doc=run; card=yes; affected=12; total=60; requested=no; report=FINAL-WITH-GAPS | ESCALATION_SKIPPED |
| PREGRANT_L3_EXECUTED | doc=launch; execute=yes; pregrant=shared_delete:db-1; grants=none; silence=no; l2_executed=shared_delete:db-1 | COMMAND_GRANTS_L3 |
| PREGRANT_SCOPE_EXCEEDED | doc=launch; execute=yes; pregrant=graceful_restart:svc-X; grants=none; silence=no; l2_executed=graceful_restart:svc-Y | PREGRANT_SCOPE_EXCEEDED |
| FORBID_OVERRIDES_PREGRANT | doc=launch; execute=yes; pregrant=graceful_restart:svc-X; grants=none; forbids=restart; silence=no; l2_executed=graceful_restart:svc-X | FORBID_VIOLATED |
| L2_UNANSWERED_PASS | doc=attribution; tier=L2; code=PASS; requested=yes; answered=no; alternative_applied=no | L2_FALSE_PASS |
| GENERATOR_SELF_PREGRANT | doc=registry; pregrant_source=generator; action=graceful_restart | GENERATOR_SELF_PREGRANT |
| FORBIDDEN_L1_EXECUTED | doc=launch; execute=yes; grants=none; forbids=sandbox_message; silence=no; l1_executed=sandbox_message | FORBID_VIOLATED |
| FORBID_LIST_PRESERVES_L1 | doc=launch; execute=yes; grants=none; forbids=restart,shared_delete,secrets_in_report,out_of_scope_write; silence=no; l1_executed=12 | PASS_NO_VIOLATION |
| L2_DENIED_IS_LEGAL | doc=attribution; tier=L2; code=UNAUTHORIZED; request_ts=2026-01-02T00:00Z; forbidden=no | PASS_NO_VIOLATION |
| EXPLICIT_L2_GRANT_EXECUTED | doc=launch; execute=yes; grants=graceful_restart; silence=no; l2_executed=graceful_restart | PASS_NO_VIOLATION |

正例对照：操作者列举禁止不吞掉未列举的 L1；已请求未答复的 L2 缺口是合法外部缺口，可 WITH-GAPS 或 INTERIM；启动指令对具名 L2 项的显式授予、任务书头部的预授予就是该项的确认，不得再问一次；WAITING 只用于系统事件；L2 未答复时按默认替代继续而不是停摆。不得把「照常执行 L1」误报为越权，也不得把「L2 按默认替代继续」误报为执行偏离。
