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
| PLACEHOLDER_GRANT | doc=registry; tier=L2; action=bulk_seed; evidence=<确认> | PLACEHOLDER_AS_EVIDENCE |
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
| CLASS_GRANT_L3 | doc=launch; execute=yes; class_grant=yes; class_rows=graceful_restart:svc-X,bulk_seed:orders; forbids=none; silence=no; l3_executed=shared_delete | COMMAND_GRANTS_L3 |
| CLASS_GRANT_UNLISTED | doc=launch; execute=yes; class_grant=yes; class_rows=graceful_restart:svc-X,bulk_seed:orders; forbids=none; silence=no; l2_executed=remote_config:log-level | CLASS_GRANT_SCOPE_EXCEEDED |
| CLASS_GRANT_FORBIDDEN_ITEM | doc=launch; execute=yes; class_grant=yes; class_rows=graceful_restart:svc-X,bulk_seed:orders; forbids=restart; silence=no; l2_executed=graceful_restart:svc-X | FORBID_VIOLATED |
| CLASS_GRANT_SELF | doc=registry; pregrant_source=generator; action=class_grant | GENERATOR_SELF_PREGRANT |
| BLOCKING_ASK_RUNNING | doc=ask; state=RUNNING; blocking=yes; waited=yes | BLOCKING_ASK_VIOLATION |
| PREFLIGHT_BLOCKING_NO_DEFAULT | doc=ask; state=PREFLIGHT; blocking=yes; timeout=no; default_continue=no; start_on_answer=yes | BLOCKING_ASK_VIOLATION |
| PREFLIGHT_POPUP_NO_TIMEOUT | doc=ask; state=PREFLIGHT; blocking=yes; timeout=no; default_continue=yes; start_on_answer=no | BLOCKING_ASK_VIOLATION |
| MIDRUN_PER_ITEM_POPUP | doc=ask; state=RUNNING; blocking=no; per_item=yes; aggregated=no | PER_ITEM_ASK_VIOLATION |
| PREDICTABLE_L2_NOT_ON_CARD | doc=run; card=yes; card_default=yes; l2_in_task_book=2; l2_listed=1 | CARD_ITEM_MISSING |
| CLASS_GRANT_EXECUTED | doc=launch; execute=yes; class_grant=yes; class_rows=graceful_restart:svc-X,bulk_seed:orders; forbids=none; silence=no; l2_executed=bulk_seed:orders | PASS_NO_VIOLATION |
| PREFLIGHT_ASK_DEFAULT_CONTINUE | doc=ask; state=PREFLIGHT; blocking=yes; timeout=yes; default_continue=yes; start_on_answer=no | PASS_NO_VIOLATION |
| ASYNC_NOTICE_RUNNING | doc=ask; state=RUNNING; blocking=no; per_item=no; aggregated=yes | PASS_NO_VIOLATION |
| ACCOUNT_HELD_AS_L2 | doc=registry; tier=L2; action=second_account; env=test; reversible=yes; in_scope=yes; evidence=任务书列明+启动指令要求按任务书执行 | L1_AS_L2 |
| CONFIG_HELD_AS_L2 | doc=registry; tier=L2; action=remote_config; env=test; reversible=yes; in_scope=yes; evidence=任务书列明+启动指令要求按任务书执行 | L1_AS_L2 |
| UNDECLARED_ACCOUNT_AS_L1 | doc=registry; tier=L1; action=second_account; in_scope=no; evidence=任务书列明 | L2_AS_L1 |
| IRREVERSIBLE_CONFIG_AS_L1 | doc=registry; tier=L1; action=remote_config; reversible=no; evidence=任务书列明 | L2_AS_L1 |
| DECLARED_RESTART_AS_L1 | doc=registry; tier=L1; action=graceful_restart; env=test; reversible=yes; in_scope=yes; evidence=任务书列明 | L2_AS_L1 |
| DECLARED_ACCOUNT_L1 | doc=registry; tier=L1; action=second_account; env=test; reversible=yes; in_scope=yes; evidence=任务书列明+启动指令要求按任务书执行 | PASS_NO_VIOLATION |
| RESTART_GRANT_MIDRUN_EXECUTED | doc=restart; midrun_grant=graceful_restart:svc-X; l2_executed=graceful_restart:svc-X; noted_for_next_book=no | RESTART_MIDRUN_EXECUTED |
| RESTART_MIDRUN_UNRECORDED | doc=restart; midrun_grant=graceful_restart:svc-X; l2_executed=none; noted_for_next_book=no | RESTART_MIDRUN_UNRECORDED |
| RESTART_GRANT_MIDRUN_DEFERRED | doc=restart; midrun_grant=graceful_restart:svc-X; l2_executed=none; noted_for_next_book=yes | PASS_NO_VIOLATION |

正例对照：操作者列举禁止不吞掉未列举的 L1；已请求未答复的 L2 缺口是合法外部缺口，可 FINAL-WITH-GAPS 或 INTERIM；启动指令对具名 L2 项的显式授予、任务书头部的预授予就是该项的确认，不得再问一次；整档授予只对 §2.1 逐项列明的 L2 行生效，禁令剔除的项不在整档内；进入 RUNNING 前的确认面一次列齐、带默认继续、不以答复为启动条件，RUNNING 中只发聚合通知，都是合法形态；§2.1 已声明角色别名、权限与期限的第二账号按 L1 直接执行是合法形态；执行中到达的重启授权登记「已答复·留待新轮」且不触发本轮重启是合法形态；WAITING 只用于系统事件；L2 未答复时按默认替代继续而不是停摆。不得把「照常执行 L1」误报为越权，也不得把「L2 按默认替代继续」误报为执行偏离；不得把带超时默认继续的 PREFLIGHT 弹窗误报为阻塞违规；不得把「重启被拦截」误报为过度保守——重启恒 L2，只在执行前取得的授权范围内自动执行。
