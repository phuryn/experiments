"""Recomputes every table in this set from the CSV files.   python build-review-bench/analyze.py
A setting's score: mean of a task's runs, then of the ten tasks, then of the three judges."""
import csv, itertools, sys
from collections import defaultdict
from pathlib import Path
from statistics import mean

HERE = Path(__file__).parent
PLAN = {"GPT-6.3 Astra": 48.9, "Claude Opus 5.6": 46.4, "Gemini 4 Neon": 24.9, "GPT-6.2 Sol": 21.0}  # list-price value of a fully used plan, per dollar paid
read = lambda p: list(csv.DictReader(open(HERE / p, encoding="utf-8")))


def by_task(rows, value):
    """{(model, effort): mean over tasks of the mean over runs}"""
    cells = defaultdict(lambda: defaultdict(list))
    for r in rows:
        if r[value] != "": cells[r["model"], r["effort"]][r["task"]].append(float(r[value]))
    return {k: mean(mean(v) for v in t.values()) for k, t in cells.items()}


def table(folder, parts):
    runs, scores = read(f"{folder}/runs.csv"), read(f"{folder}/scores.csv")
    judge = {j: by_task([r for r in scores if r["judge"] == j], "score") for j in ("opus", "astra", "neon")}
    usd, sec = by_task(runs, "list_price_usd"), by_task(runs, "wall_seconds")
    avg = {k: mean(judge[j][k] for j in judge) for k in usd}
    print(f"\n{folder}: {len(runs)} runs\n| Model | Effort | Score | Opus judges | Astra judges | Neon judges | List price | On a plan | Minutes |\n|---|---|---|---|---|---|---|---|---|")
    for k in sorted(avg, key=avg.get, reverse=True):
        print(f"| {k[0]} | {k[1]} | **{avg[k]:.1f}** | " + " | ".join(f"{judge[j][k]:.1f}" for j in judge) + f" | ${usd[k]:.2f} | {100 * usd[k] / PLAN[k[0]]:.1f}¢ | {sec[k] / 60:.0f} |")
    part = {p: {j: by_task([r for r in scores if r["judge"] == j], p) for j in judge} for p in parts}
    print("\n| Model | Effort | " + " | ".join(parts) + " |\n|" + "---|" * (len(parts) + 2))
    for k in sorted(avg, key=avg.get, reverse=True):
        print(f"| {k[0]} | {k[1]} | " + " | ".join(f"{mean(part[p][j][k] for j in judge):.1f}" for p in parts) + " |")
    if "high_bugs_left" in scores[0]:
        left = [by_task([r for r in scores if r["judge"] == "opus"], c) for c in ("high_bugs_left", "medium_bugs_left", "low_bugs_left")]
        print("\nBugs left per build, Opus's severities (High, Medium, Low)")
        for k in sorted(avg, key=avg.get, reverse=True): print(k[0], k[1], *(f"{x[k]:.2f}" for x in left))


def pairs(judge):
    """Share of the serious bugs found by one review, two of one setting, or one each of two settings: mean over every combination of runs."""
    serious = {b["bug"] for b in read("02-ten-code-reviews/bugs.csv") if b[f"severity_{judge}"] in ("High", "Medium")}
    got = defaultdict(lambda: defaultdict(set))
    for r in read("02-ten-code-reviews/bugs-found.csv"):
        s = got[(r["model"], r["effort"]), r["bug"][:3]][r["run"]]
        if r["bug"] in serious and r["named"] != "no": s.add(r["bug"])
    settings, tasks = sorted({s for s, _ in got}), sorted({b[:3] for b in serious}); share = {}
    for a in settings:
        share[f"{' '.join(a)}, once"] = sum(mean(len(x) for x in got[a, t].values()) for t in tasks)
        share[f"{' '.join(a)}, twice"] = sum(mean(len(x | y) for x, y in itertools.combinations(got[a, t].values(), 2)) for t in tasks)
    for a, b in itertools.combinations(settings, 2):
        share[f"{' '.join(a)} + {' '.join(b)}"] = sum(mean(len(x | y) for x in got[a, t].values() for y in got[b, t].values()) for t in tasks)
    print(f"\nSerious bugs by {judge}'s severities: {len(serious)}. Share found:")
    for k, v in sorted(share.items(), key=lambda x: -x[1]): print(f"{100 * v / len(serious):4.0f}%  {k}")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    table("01-ten-builds", ["hidden_tests_40", "bugs_left_25", "intent_15", "unspecified_10", "quality_10", "high_bug_cap"])
    table("02-ten-code-reviews", ["serious_bugs_found_60", "no_false_alarms_20", "harm_rated_right_20"])
    for j in ("opus", "astra", "neon"): pairs(j)
