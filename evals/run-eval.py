"""Behavior & trigger evaluation runner for agentic-uat skills.

Usage:
  python evals/run-eval.py                 # Validate schemas + run offline trigger baseline
  python evals/run-eval.py score <file>    # Score with-skill vs without-skill results JSON
"""
import json
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
REPO = Path(__file__).resolve().parent.parent
EVALS = REPO / "evals"
SKILLS = {
    "acceptance-contract-governance": REPO / "skills/acceptance-contract-governance/SKILL.md",
    "simulated-user-acceptance": REPO / "skills/simulated-user-acceptance/SKILL.md",
}


def parse_routing(skill_md: Path):
    raw = skill_md.read_text(encoding="utf-8").replace("\r\n", "\n")
    fm = raw.split("\n---\n", 1)[0]
    cues, negs = [], []
    mode = None
    for line in fm.splitlines():
        s = line.strip()
        if s.startswith("cues:"):
            mode = "cues"
        elif s.startswith("negative_examples:"):
            mode = "negs"
        elif s.startswith(("examples:", "intents:", "artifacts:", "tags:", "category:")):
            mode = None
        elif mode and s.startswith("- "):
            val = s[2:].strip().strip('"').strip("'").lower()
            if mode == "cues":
                cues.append(val)
            else:
                negs.append(val)
    return cues, negs


def route_offline(prompt: str, routing_map: dict):
    p = prompt.lower()
    scores = {}
    for skill, (cues, negs) in routing_map.items():
        if any(n in p for n in negs):
            scores[skill] = -1
            continue
        scores[skill] = sum(len(c) for c in cues if c in p)
    best_skill, best_score = max(scores.items(), key=lambda kv: kv[1])
    return best_skill if best_score > 0 else "none"


def cmd_validate():
    trig = json.loads((EVALS / "trigger-cases.json").read_text(encoding="utf-8"))
    beh = json.loads((EVALS / "behavior-tasks.json").read_text(encoding="utf-8"))

    # Schema checks
    assert trig.get("cases"), "trigger-cases.json has no cases"
    for c in trig["cases"]:
        assert all(k in c for k in ("id", "prompt", "expected", "split")), c
    assert beh.get("tasks"), "behavior-tasks.json has no tasks"
    for t in beh["tasks"]:
        assert all(k in t for k in ("id", "skill", "title", "task_prompt", "rubric")), t
        assert sum(r["weight"] for r in t["rubric"]) == 100, t["id"]

    # Offline trigger baseline
    routing_map = {k: parse_routing(p) for k, p in SKILLS.items()}
    ok = 0
    fails = []
    for c in trig["cases"]:
        pred = route_offline(c["prompt"], routing_map)
        if pred == c["expected"]:
            ok += 1
        else:
            fails.append((c["id"], c["expected"], pred, c["prompt"]))

    total = len(trig["cases"])
    print(f"SCHEMA OK | trigger_cases={total} | behavior_tasks={len(beh['tasks'])}")
    print(f"OFFLINE TRIGGER BASELINE: {ok}/{total} ({ok * 100 // total}%)")
    for fid, exp, pred, pr in fails:
        print(f"  MISS {fid}: expected={exp} got={pred} | {pr}")
    return 0 if not fails else 1


def cmd_score(result_path: Path):
    beh = json.loads((EVALS / "behavior-tasks.json").read_text(encoding="utf-8"))
    res = json.loads(result_path.read_text(encoding="utf-8"))
    tasks = {t["id"]: t for t in beh["tasks"]}
    tot_base, tot_skill, n = 0, 0, 0
    for item in res.get("results", []):
        t = tasks[item["task_id"]]
        wmap = {r["id"]: r["weight"] for r in t["rubric"]}
        b_score = sum(wmap[k] for k, v in item["without_skill"].items() if v)
        s_score = sum(wmap[k] for k, v in item["with_skill"].items() if v)
        tot_base += b_score
        tot_skill += s_score
        n += 1
        print(f"{t['id']} ({t['title']}): without_skill={b_score} | with_skill={s_score} | delta={s_score - b_score:+d}")
    if n:
        print(f"AVERAGE ({n} tasks): without_skill={tot_base/n:.1f} | with_skill={tot_skill/n:.1f} | delta={(tot_skill-tot_base)/n:+.1f}")
    return 0


if __name__ == "__main__":
    if len(sys.argv) >= 3 and sys.argv[1] == "score":
        sys.exit(cmd_score(Path(sys.argv[2])))
    sys.exit(cmd_validate())
