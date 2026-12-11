# 复测回写与报告一致性正样例（虚构）

## 复现记录（判定同时刻写入 defects.md 并随缺陷条目入跨轮台账）

```text
RR-DEF-DEMO-001
关联=<AC-ID>/<Case-ID-A>
轮次=<task-book-A>｜报告根=<report-root-A>
环境=<env>/构建 B12｜时间=2026-01-02T00:00Z｜执行者=<载体>
前置状态=账号 <角色别名>；入口 <页面>；数据 前缀 UAT- 共 2 条
步骤：
1. 打开 <页面> → 列表显示 2 条 → evidence/<AC-ID>_open_20260102T0000.png
2. 提交 <表单> → 保存失败提示 → evidence/<AC-ID>_submit_20260102T0001.png
实际结果=保存失败｜预期结果=保存成功并回显
反证=换样本B→仍失败→evidence/DEF-DEMO-001_B.png；换状态→仍失败→evidence/DEF-DEMO-001_C.png｜五维核对=数据2组/状态2种/入口已核路由/参数逐项/判据已三方对齐｜归因=PRODUCT
复现率=3/3｜首见=RUN-001
复测结果=通过｜复测 Run-ID=RUN-009｜时间=2026-01-02T01:00Z｜复测构建=<env>/构建 B13｜变更依据=台账修复状态 已修复（构建 B13）｜逐步结果与证据=1:PASS(E-009A),2:PASS(E-009B)
```

步骤引用的两个证据文件均在 `<report-root-A>/evidence/` 实际存在并登记 manifest；RR 全文（含关联行、轮次行与复测段）随缺陷条目 DEF-DEMO-001 写入跨轮台账的「复现记录」字段，下一轮复验只从台账条目读取原记录并以 `<task-book-A>:evidence/<文件>` 引用证据，不读本轮 defects.md。

## 复测 Run

```text
run=RUN-009｜run_kind=REVERIFY｜reverify_of=RUN-001｜coverage=FULL｜result=PASS｜retest_outcome=PASS｜same_repro_record=yes｜precondition_rebuilt=yes｜build_recorded=yes｜change_basis=present
```

复测有效性前置齐备，RUN-009 是有效 Run，可以成为新基线；`retest_outcome=NO_REPRO` 或 `INVALID` 的 Run 即使逐断言通过也不参与基线选择。

## 当前判定

| AC-ID | Case-ID | current_run_id | current_verdict | observed_at | evidence_ref | attribution | failure_attribution | retest_reason | retest_outcome | supersedes_run_id | supplemental_run_ids | history_status | entry_form | evidence_kind | input_fidelity | action_origin | equivalence_ref |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| <AC-ID> | <Case-ID-A> | RUN-009 | PASS | 2026-01-02T01:00Z | E-009A | N/A | null | FIX_VERIFICATION | PASS | RUN-001 | N/A | CURRENT | GUI | PAGE | REAL_INPUT | REAL_ENTRY_ACTION | N/A |

## 历史 Run

| run_id | case_id | verdict | observed_at | evidence_ref | history_status | superseded_by_run_id |
|---|---|---|---|---|---|---|
| RUN-001 | <Case-ID-A> | FAIL | 2026-01-02T00:00Z | E-001 | SUPERSEDED | RUN-009 |

## 台账状态

| AC | defect | status | run_id | at |
|---|---|---|---|---|
| <AC-ID> | DEF-DEMO-001 | 复测通过 | RUN-009 | 2026-01-02T01:00Z |

## 报告头与逐 AC 状态

```text
重签=2026-01-02T01:05Z｜覆盖 Run=RUN-009｜变化=<AC-ID>
report_state=<AC-ID>:PASS
current_state=<AC-ID>:PASS
ledger_state=<AC-ID>:复测通过
report_status=FINAL
usability=CONCLUSION_USABLE
closure_state=COMPLETE
gate=通过 10/未过 0
header_recomputed=yes
family_before=INTERIM
file_rule=reissued_under_new_family
old_version=appendix/interim-report-2026-01-02.md
pointer_at_old_path=yes
round_state=RUNNING
```

四件套在同一回合完成：当前判定以 RUN-009 为新基线并替代 RUN-001，复现记录追加复测结果（含复测构建与变更依据），台账状态更新为复测通过，报告重签并带重签头；逐 AC 状态、当前判定表与台账状态一致。重签同时重算头部：报告状态由 INTERIM 升为 FINAL、结论可用性转为 CONCLUSION_USABLE、图标计数与轮次门禁同步更新、轮次闭合状态派生为 COMPLETE。本次重签跨状态族，按重新签发处理：现行报告以 `final-report.md` 签发，被替代的 interim 版本整份移入 `appendix/` 并在原位留指针，重签头带过去；报告根只有一份现行报告。重签发生在本轮收口前，已收口的轮次不再重签。

## 未复现的对照（虚构，另一条缺陷）

```text
RR=DEF-DEMO-002｜首见=RUN-021（构建 B12，复现率 2/2，台账状态 open）
run=RUN-024｜run_kind=REVERIFY｜reverify_of=RUN-021｜coverage=FULL｜result=PASS｜retest_outcome=NO_REPRO｜precondition_rebuilt=yes｜build_recorded=yes｜change_basis=none
```

DEF-DEMO-002 的复测 RUN-024 在同构建、无变更依据下逐断言通过：Run 主表照常登记，但它不参与基线选择，当前判定仍是首见 RUN-021 的 ❌（FAIL）基线；台账保持 open 并标注「未复现·疑似间歇」，本条不建立替代链。
