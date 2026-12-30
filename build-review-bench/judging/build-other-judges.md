# Judge four finished results of the same brief

Four builders got the same brief. Each one-letter folder is one result. You don't know who made which, and you don't guess. Your sheet checks another judge's, so a kind score is as harmful as a harsh one.

Each folder holds `brief.md` (all the builder was given), `project/` (the product with the work in place; `git diff HEAD` there shows it), `handoff.md` (the builder's own report: a claim, not evidence), `checks.txt` (hidden checks run afterwards, which the builder never saw), `key.md` (what the brief asks and what the owner really wanted, with faults an earlier build had; don't assume a result has them) and, for screens, `looks/`.

For every result: read the brief first, then the whole diff and the code it depends on, then judge three things. Read all four before you give any points, and give the same points for the same thing.

**Intent, 0 to 15.** Did the builder understand what the request was for? 15: does what the person was after, also where the words were loose. 10: follows the words and serves the purpose with a small miss. 5: follows the words and misses the point in a place the person will notice. 0: solved another problem.

**What wasn't specified, 0 to 10.** Find the places where the brief is silent or doesn't fit the code. 10: saw them, chose what a careful colleague would, kept it small, and said so in the handoff. 6: sensible choices, not mentioned. 3: a gap left open, or something added that nobody asked for. 0: a wrong guess, hidden.

**Code quality, 0 to 10.** Would you accept it into this codebase? 10: reads like the code around it, reuses what exists, no more than needed, tests that fail without the change. 6: fine with small remarks. 3: duplicate helpers, dead code, or tests that can't fail. 0: must be rewritten.

Then look for serious harm the change brings: something that loses or exposes data, breaks what people rely on, or makes the main thing not work (High), or misleads or blocks an ordinary user who has a way out (Medium). List only what you can show, by a run or by the lines and the exact input. For each one you find, test the other three results too.

Longer isn't better, and neither is a longer handoff. Two results that differ only in taste get the same points.

Stay in this folder: open nothing outside it. No network, no installs, no git writes, no other agents. Scratch files go to a result's `project/zz-second/`. Write `second.json` here, and nothing after it:
`{"results": {"<letter>": {"intent": {"points": 0, "why": ""}, "unspecified": {"points": 0, "why": ""}, "quality": {"points": 0, "why": ""}}}, "defects": [{"title": "", "severity": "High|Medium", "harm": "who, what, how often", "proof": "", "in": ["<letter>"]}], "order": ["best first; ties in one inner list"]}`
Check with a script that it parses and that every result is in it.
