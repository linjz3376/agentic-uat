# 复测回写与报告一致性正样例（虚构）

## 复现记录（判定同时刻写入 defects.md）

```text
RR-DEF-DEMO-001
环境=<env>/构建 B12｜时间=2026-01-02T00:00Z｜执行者=<载体>
前置状态=账号 <角色别名>；入口 <页面>；数据 前缀 UAT- 共 2 条
步骤：
1. 打开 <页面> → 列表显示 2 条 → evidence/<AC-ID>_open_20260102T0000.png
2. 提交 <表单> → 保存失败提示 → evidence/<AC-ID>_submit_20260102T0001.png
实际结果=保存失败｜预期结果=保存成功并回显
复现率=3/3｜首见=RUN-001
复测结果=通过｜复测 Run-ID=RUN-009｜时间=2026-01-02T01:00Z｜逐步结果与证据=1:PASS(E-009A),2:PASS(E-009B)
```

## 复测 Run

```text
run=RUN-009｜run_kind=REVERIFY｜reverify_of=RUN-001｜coverage=FULL｜result=PASS｜same_repro_record=yes
```

## 当前判定

| AC-ID | Case-ID | current_run_id | current_verdict | observed_at | evidence_ref | attribution | retest_reason | supersedes_run_id | supplemental_run_ids | history_status |
|---|---|---|---|---|---|---|---|---|---|---|
| <AC-ID> | <Case-ID-A> | RUN-009 | PASS | 2026-01-02T01:00Z | E-009A | N/A | FIX_VERIFICATION | RUN-001 | N/A | CURRENT |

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
```

四件套在同一回合完成：当前判定以 RUN-009 为新基线并替代 RUN-001，复现记录追加复测结果，台账状态更新为复测通过，报告原地重签并带重签头；逐 AC 状态、当前判定表与台账状态一致。
