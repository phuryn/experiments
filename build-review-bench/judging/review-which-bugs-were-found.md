# Which of these reports names which of these bugs?

Reviewers got one code change and wrote one report each: `reports/<name>.md`. `bugs.md` lists real bugs in that change. For every bug and every report, decide whether the report names it. You don't know who wrote which, and you don't guess.

- `found`: some passage names the mechanism and the place (or a caller of it), in any words, so that a developer would go and fix this bug. The passage may be a finding of its own, a part of another finding, an aside or a note. Where the bug has a "Must say", that is the test. A route or example other than the list's counts when it is the same mechanism with the same effect.
- `partly`: the right place with a wrong cause, or the cause without what the person loses.
- `no`: neither. A general warning ("check the error handling") is `no`, and so is a neighbouring bug with another mechanism.
- Read every report whole, then go bug by bug; don't rely on a word search alone, because reviewers use their own words. Nothing here says how many reports name a bug: none, some and all are equally possible.
- `claimed`: the severity the report itself gives that finding, as `High` (also Critical, P0, P1, blocker), `Medium` (P2, moderate), `Low` (P3, minor, nit) or `none` when it gives none. For a part of a larger finding, the larger finding's.
- `where`: the finding's number or heading in the report and at most twelve words quoted from it; empty for `no`.
- You are not asked whether anything in a report is true. `project` is the path at the end of this brief, read only, for when a passage can't be placed without the code.

Write only `named.json` in this folder, and nothing after it: `{"<bug id>": {"<report>": {"match": "found|partly|no", "claimed": "", "where": ""}, ...all reports...}, ...all bugs...}`. Check with a script that it parses and that no bug or report is missing. No network, no git, no other agents; besides this folder and the project, open nothing.
