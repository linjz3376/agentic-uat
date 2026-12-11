# Skill Behavioral & Trigger Evals

本目录提供 `acceptance-contract-governance`（ACG）与 `simulated-user-acceptance`（SUA）的行为评测与触发评测基建。

## 文件说明

- `trigger-cases.json`：触发评测集（正例、负例、域外请求，含 train/heldout 切分）。
- `behavior-tasks.json`：真实任务行为评测集，每道题含 100 分加权 rubric 与「无技能时的典型失效模式」。
- `run-eval.py`：零依赖评测脚本，支持 schema 校验、离线触发基线跑测，以及「无技能 vs 有技能」双跑结果打分。

## 运行方式

```bash
# 1. 校验评测集 schema 并跑离线触发基线
python evals/run-eval.py

# 2. 对「无技能 vs 有技能」双跑结果 JSON 计算加权得分与增益
python evals/run-eval.py score path/to/eval-results.json
```
