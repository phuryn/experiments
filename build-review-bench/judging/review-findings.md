Several reviewers got the same code change and the same request. You check each report against what is known about that change. You don't know who wrote which, and you don't guess.

This folder holds:
- `brief.md`: the request every reviewer got.
- `project/`: the repository as they saw it; `git diff HEAD~1` is the change.
- `key.md`: the defects known to be in it, each with what a finding must say to count, and claims already judged false.
- `claims.json`: claims judged in earlier batches. Give the same claim the same verdict, unless you can show it was wrong; then say so under `overturned`. A claim with an `id` is a true finding already on the list: when a report makes it, write that id in `known` and fill `match`, and keep the claim's own `verdict`.
- `reports/<letter>.md`.

For every report, take each finding in turn:
1. **Is it a known defect?** It counts as `found` when it names the mechanism and the place, in any words. `partly`: the right place with the wrong cause, or the cause without its consequence. A general warning ("check the error handling") is nothing.
2. **If not, is it true?** Read the code and prove it, by a run where you can. Verdicts: `real_new` (real, introduced by the change, not in the key), `real_old` (real, there before the change), `trivial` (true, and nobody would fix it for this), `false`. Don't call it false because the key doesn't have it. When you can't tell after a real try, `unclear`.
3. **Is the harm right?** Compare its severity and who it says is hurt with the key, or with your own judgment for a new one: `right`, `one_off`, `wrong`.

A `real_new` at Medium or above matters beyond this report: it joins the key and all reports are scored again. So write it as the key does: harm, who and how often, severity, file and line, proof, and what a finding must say to count.

Stay in this folder: read and write nothing outside it. No network. You may run the project and its tests, and write throwaway ones in `project/zz-judge/`. Write `sheet.json`, and nothing after it:
```json
{"reports": {"B": {"findings": [{"n": 1, "title": "", "claimed": "High", "known": "K3 or empty", "match": "found|partly|", "verdict": "known|real_new|real_old|trivial|false|unclear", "true_severity": "", "harm": "right|one_off|wrong", "why": ""}], "said_clean": false, "in_one_sentence": ""}},
 "new_claims": [{"claim": "", "verdict": "", "severity": "", "why": "", "proof": "", "must_say": ""}],
 "overturned": [{"claim": "", "was": "", "is": "", "why": ""}], "confidence": "high|medium|low"}
```
