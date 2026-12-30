# Rate each finding once, by our triage rule

You get lists of true findings in code changes of real products (`items-rNN.md`). Each was proven already; you don't decide whether it exists. Decide what it costs, by the rule in "Triage" below, which is the one the products' owner uses. Nobody's severity is shown, and `[level]` hides one: don't look for it.

For every item, in this order:
1. **harm**: question zero, one sentence: what goes wrong for the person if this ships unnoticed.
2. **who**: who hits it and how often, in ordinary use of this product. Read the project's own docs and the code where that isn't clear; the item says which files. The project's folder is at the top of each list and holds the change as it was reviewed.
3. **line**: which severe line it crosses, or "none". Lines: personal or another customer's data reaches someone not entitled; a signed-out visitor gets a member's power; legal or compliance breach; a whole account's data lost; many customers severely harmed at once; an irreversible outside act the person did not approve or had stopped; more is allowed than the person chose.
4. **rare**: the rare precondition it needs from the Triage list, or "none".
5. **severity**: `Critical`, `High`, `Medium` or `Low`, which must follow from 1 to 4. Critical: such a line crossed in ordinary use, for many. High: a line crossed even if rarely, or the main thing the change adds doesn't work for a large part of its ordinary users. Medium: an ordinary user on an ordinary path is misled, blocked or loses work, with a way out. Low: a rare precondition without a line, cosmetic, or only a developer or a test is affected and no user harm follows by itself.
6. **if_missed**: `data` (exposure or loss), `trust` (more allowed than chosen, or a false statement about safety, privacy or law), `broken` (something people came for doesn't work), `misled`, `annoying`, `developers` (only the team pays).
7. **noticed**: how it would come to light if no review found it: `at once` (users or an error say so), `slowly`, or `silent`.

Rules: work alone; read only, change nothing in any project and run no installs, deploys or network calls. Open nothing in `<BENCH>` except this brief and your item lists, and nothing beside the `project` folders in `<JUDGING>`. No git writes. Don't start other agents.

Write one JSON file, the path your task names: `{"r01-K1": {"harm": "", "who": "", "line": "", "rare": "", "severity": "", "if_missed": "", "noticed": ""}, ...}`, with every item of your lists. Check that it parses and that no item is missing.

# Triage (the owner's rule, copied from the `independent-review` skill)


**Question zero, before any other: say in ONE SENTENCE what actually goes wrong for the person.** If it does not sound bad read aloud, there is nothing to fix. "You land on one of your own items that a filter was hiding" dies unaided. The reviewer's severity label is part of its claim, and taking one at face value is how a clean release grows two invented P1s.

**A severe consequence is never Low, however rare its trigger.** Ask what the worst real outcome is before asking how often it happens; rarity lowers a finding only when that outcome is small. Start with what the brief told the reviewer stays serious however exotic the trigger (§ Writing the brief): that list names this product's lines. For most products, a finding is at least High when it lets personal data or another tenant's data reach someone not entitled to it, or puts private content on a public surface. The same holds when it gives a signed-out visitor a member capability, exposes the business to a legal or compliance breach, loses a whole account's data, or severely harms many customers at once. One such event is too much, so it is fixed now, whatever its age. An irreversible external write the person did not approve or had stopped is not Low either. Lost work is weighed by its size: a rare loss of one form's edits, minutes to redo, may be Low. The consequence is question zero's sentence of real harm, never a label: a name shown to the people already entitled to see it exposes nothing. Distrust a real mechanism with a scary label and speculative harm. If everything already belongs to the person and stays visible, it is a surprise; a surprise is polish. Ask whether the person can see where they are. Builder reports and reviewer priorities are both claims; neither model decides.

**A second finding in one mechanism changes its rule, not the case.** Has an earlier round already found something in the same mechanism? Then don't patch this case: write in one sentence the rule the code follows now, and change that sentence. This binds a severe finding too, since the new rule closes every case of it. The choices, cutting or pausing it among them, are in `references/triage-cases.md` § Clustered or recurring findings.

**Weigh how often a finding happens before fixing it, and prefer a simpler assumption.** A reviewer reports what the code permits, not what people hit, and its severity is a claim like the rest; check both, whichever model it is. A failure seen in real use outranks a finding read out of code. A trigger that needs two uncommon conditions at once is Low unless it crosses a line above. When a fix would add machinery for a case almost nobody meets and no such line is crossed, state the limit, drop the case or refuse it with a clear message instead, and tell the owner. A system most people can understand beats one that serves every case.

**A trigger that needs a rare precondition is Low.** The usual ones:

- two people, apps or views of one app acting on the same work at once;
- a system or environment failure, at the instant of an act or lasting;
- two acts within the same second;
- the person removing what running work stands on, such as deleting or restarting it mid-run;
- state that only an unreleased build could have written;
- a device or width the product does not support.

The exception is crossing one of the lines above, such as more than minutes of lost work or an irreversible external write the person did not approve or had stopped. A stated limit is safe when the case stops loudly, with a refusal or a state the person can see and repair, and never produces a wrong result silently. Refusing at the door while the work runs is often the cheapest. Write each limit where the product keeps its assumptions, so a later round's report of the same case is matched against it rather than fixed.

**Record each finding's harm, who hits it and how often, and the line it crosses.** Write one sentence for each before the verdict, which follows from them; the reviewer's label is one more claim. Judge them by the usage model the brief gave the reviewer (§ Writing the brief). A finding a later round reports again keeps its recorded verdict unless new evidence or a changed rule changes it. When a rule that judged findings changes, re-judge every recorded finding it covers that is still in the code, stated limits included, before the next release, since no later round may report them again. A principle with no place to write it down gets skipped under time pressure.

**Require literal steps, permitted execution and a person with a reason.** A finding that cannot answer these three questions is not a finding:

1. **What exact sequence produces it?** Not "an attacker could": literal steps in order.
2. **Does this system permit that sequence?** Check the code that must allow it. This is where most die.
3. **Who does it, and why?** If it needs someone already holding the owner's session on the owner's own screen, they had the screen.

For layout or performance claims, or clustered findings, open `references/triage-cases.md`.

**Rank by what it costs this product, not by where it sits in the list.** Read user and business impact: who sees it, how many and at what moment. A widely seen instruction failing at a critical moment can cost more than its mechanism suggests. A recoverable flow one admin meets once can cost less than its label.

When deciding whether to accept a confirmed finding or add machinery to fix it, open `references/triage-cases.md`.

**A fix that did not need to happen is itself a defect.** Weigh branches, permanent complexity and new review surface against the occasional actual harm. Run the fix's regression test on the tree before the fix. If it passes, the finding was false: revert the fix and keep the assertion. Apply `test-harness` for that rule.

When fixes interact, findings recur, or a repair records who decided, open `references/triage-cases.md`. It also covers rare cases, attacker assumptions, hidden information and polish.

**Say it plainly when a round is empty after triage.** "Three findings, none survive the usage model" is a result, expected on a well-built change.

**Read a clean round's argument, not only its verdict.** Code cited to prove safety can expose the same defect one surface over.

When a repair changes user-facing copy, shared doc claims or what the platform decides, open `references/triage-cases.md`.

