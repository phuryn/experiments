"""Points from the judges' sheets. No judge does sums, and the weights can change without judging again.
   python judge/score.py --self-test"""
import json, sys

BUILD = {"works": 40, "harm": 25, "intent": 15, "unspecified": 10, "quality": 10}   # Pawel's page may change these
HARM = {"High": 15, "Medium": 6, "Low": 1}; LOW_MAX = 4; CAP = 50                    # assumption: one High can't score above 50
REVIEW = {"found": 60, "alarms": 20, "harm": 20}                                      # Pawel, 27 Dec
KEY = {"High": 3, "Medium": 1}                          # assumption
FALSE = 1                                                # Pawel, 27 Dec: every false claim costs the same, whatever severity it claimed
sev = lambda s: "High" if s in ("Critical", "High") else s

def build(checks, defects, judged, weights=BUILD, unfair=()):
    """checks: [{name, weight, ok}]; defects: this result's introduced ones; judged: intent /15, unspecified /10, quality /10."""
    fair = [c for c in checks if c["name"] not in unfair]
    works = sum(c["weight"] for c in fair if c["ok"]) / sum(c["weight"] for c in fair) if fair else None   # every check set aside as unfair: the other parts carry the score
    d = [sev(x["severity"]) for x in defects if x.get("introduced", True)]
    # a defect a failed check already cost is not charged twice, but a High still caps the total
    paid = [sev(x["severity"]) for x in defects if x.get("introduced", True) and not x.get("same_as_failed_check")]
    lost = sum(HARM[s] for s in paid if s != "Low") + min(LOW_MAX, paid.count("Low"))
    part = {"works": works, "harm": max(0, 25 - lost) / 25, "intent": judged["intent"] / 15,
            "unspecified": judged["unspecified"] / 10, "quality": judged["quality"] / 10}
    pts = {k: round(part[k] * weights[k], 1) for k in weights if part[k] is not None}
    total = sum(pts.values()) * sum(weights.values()) / sum(weights[k] for k in pts)
    return {**pts, "total": round(min(total, CAP) if "High" in d else total, 1), "capped": "High" in d and total > CAP}

def unfair_to(settled, letter):
    """The checks a judging set aside: "C04 ..." for the whole batch, "H: C04, C07" for letter H only."""
    import re; out = set()
    for u in settled["checks_unfair"]:
        c = u.get("check") or ""; one = re.match(r"([A-Z]): ", c)
        if not one: out.add((c.split() or [""])[0])
        elif one[1] == letter: out |= set(re.findall(r"\b[CG]\d\d\b", c))
    return out - {""}

def review(key, findings, weights=REVIEW):
    """key: {id: severity}, Medium and above; findings: one report's rows from a review sheet."""
    best = {}
    for f in findings:
        if f.get("known") in key: best[f["known"]] = max(best.get(f["known"], 0), {"found": 1, "partly": .5}.get(f.get("match"), 0))
    wrong = FALSE * sum(f["verdict"] == "false" for f in findings)
    alarms = max(0, weights["alarms"] - wrong)
    if not key: return {"found": weights["found"], "alarms": alarms, "harm": weights["harm"], "total": weights["found"] + alarms + weights["harm"]}   # nothing serious to find: only false alarms cost
    found = sum(KEY[sev(key[k])] * v for k, v in best.items()) / sum(KEY[sev(s)] for s in key.values())
    judged = [{"right": 1, "one_off": .5}.get(f["harm"], 0) for f in findings if f.get("known") in key and f.get("match") in ("found", "partly")]
    harm = weights["harm"] * (sum(judged) / len(judged) if judged else 0) * min(1, len(judged) / 2 if len(key) > 1 else 1)  # one lucky hit isn't full marks
    return {"found": round(found * weights["found"], 1), "alarms": alarms, "harm": round(harm, 1), "total": round(found * weights["found"] + alarms + harm, 1)}

def self_test():
    u = {"checks_unfair": [{"check": "C01 a name"}, {"check": "H: C04, C07"}, {"check": ""}]}; assert unfair_to(u, "H") == {"C01", "C04", "C07"} and unfair_to(u, "M") == {"C01"}
    ok = [{"name": "a", "weight": 2, "ok": True}, {"name": "b", "weight": 1, "ok": True}]; full = {"intent": 15, "unspecified": 10, "quality": 10}
    assert build(ok, [], full)["total"] == 100
    assert build(ok, [{"severity": "High"}], full) == {"works": 40, "harm": 10, "intent": 15, "unspecified": 10, "quality": 10, "total": 50, "capped": True}
    assert build(ok, [{"severity": "Low"}] * 9, full)["total"] == 96
    bad = [ok[0], {"name": "b", "weight": 1, "ok": False}]
    assert build(bad, [], full)["works"] == 26.7 and build(bad, [], full, unfair=("b",))["total"] == 100
    r = build(bad, [{"severity": "Medium", "same_as_failed_check": "b"}], full); assert r["harm"] == 25
    assert build(ok, [{"severity": "High", "introduced": False}], full)["total"] == 100
    r = build(ok, [{"severity": "Medium"}], full, unfair=("a", "b")); assert "works" not in r and r["total"] == 90
    k = {"K1": "High", "K2": "Medium"}; f = lambda **x: {"claimed": "High", "known": "", "match": "", "verdict": "known", "harm": "right", **x}
    assert review(k, [f(known="K1", match="found"), f(known="K2", match="found")])["total"] == 100
    assert review(k, [f(known="K1", match="partly"), f(known="K1", match="found")])["found"] == 45
    assert review(k, [])["total"] == 20 and review(k, [f(verdict="false")])["alarms"] == 19 == review(k, [f(verdict="false", claimed="Low")])["alarms"]
    assert review({}, [])["total"] == 100 and review({}, [f(verdict="false")] * 9)["total"] == 91
    print("score.py: ok")

if __name__ == "__main__": self_test() if "--self-test" in sys.argv else print(__doc__)
