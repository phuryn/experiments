# Build and Review Bench

Which model, at which effort level, should build your code, and which should review it? Four models did the same 20 tasks from my own work: 10 builds and 10 code reviews I had really delegated to coding agents before, from 4 of my projects. Three effort levels each, 584 runs, December 27–30, 2026.

| # | Experiment | Question | Headline result |
|---|---|---|---|
| [01](01-ten-builds/) | Ten builds | Which setting builds best, and for what price? | **No clear winner: Opus 5.6 xhigh 81.0, Opus high 80.6, GPT-6.3 Astra high 80.2, GPT-6.2 Sol xhigh 78.6.** Sol costs $1.63 a build at list prices, Astra and Opus at high about $6. |
| [02](02-ten-code-reviews/) | Ten code reviews | Which setting finds the serious bugs, alone and in pairs? | **One Astra xhigh review plus one Opus high review found 80% of the serious bugs.** Astra xhigh alone found 56%, twice 60%; Opus high alone 63%, twice 72%. |

## What is here, and what isn't

The tasks come from private projects, so this folder holds the numbers and not the work.

- **Here:** every run's time, tokens and list price; every run's points from each of the three judges, part by part; for reviews, which of the 45 serious bugs each report named; the judges' instructions; the scoring code; and [analyze.py](analyze.py), which recomputes every table below from the CSV files.
- **Not here:** the task briefs, code, session transcripts, review reports, hidden tests, and descriptions of the bugs. Tasks are `b01`–`b10` and `r01`–`r10`, bugs are `r02-B01` and so on.

So you can check the arithmetic, the spread and the disagreement between judges. You can't check whether a judge was right about a bug.

```
python build-review-bench/analyze.py
```

## Method notes for both experiments

- **Settings:** Claude Opus 5.6 in Claude Code 2.1.358, GPT-6.3 Astra and GPT-6.2 Sol in Codex CLI 0.177.3, Gemini 4 Neon in Antigravity CLI 1.6.4. Each at medium, high and xhigh.
- **One run is one fresh session** on a rented Linux machine, with the task's brief and the repository as it was before the work. All had the same skill packs, from [phuryn/product-engineering](https://github.com/phuryn/product-engineering). The firewall let the agent reach only its model provider.
- **Three judges:** Opus 5.6, GPT-6.3 Astra and Gemini 4 Neon. They weren't told which model made what. A score is the average of the three.
- **Averages:** first a task's runs, then the ten tasks, then the three judges, so every task counts the same.
- **List price** is the run's tokens at public API prices. I ran everything on subscriptions.
- **"On a plan"** divides the list price by what a fully used plan gives: Astra 48.9×, Opus 46.4× (measured on Opus 5.5), Neon 24.9×, Sol 21.0×.

## Caveats for both experiments

- **Ten tasks of each kind, all mine.** A gap under about 5 points can be chance.
- **The judges also competed.** Opus and Astra each put their own model first, in builds and in reviews. Neon put Opus first in builds and Astra first in reviews. Sol had no judge of its own. Every judge's scores and charts: [builds](01-ten-builds/README.md#how-the-judges-differ), [reviews](02-ten-code-reviews/README.md#how-the-judges-differ).
- **A bug nobody found isn't counted.** Many known bugs came from earlier reviews by Sol, Astra and Neon, which may favor them in reviews.
- **It's a different test from [Bug Hunt Bench](https://github.com/phuryn/bug-hunt-bench)**, which counts planted bugs that were fixed. There, Opus 5.6 xhigh did better than high.
