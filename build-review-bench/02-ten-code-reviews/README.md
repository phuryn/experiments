# 02 · Ten code reviews

## Question

Which model and effort level finds the serious bugs in a code change, and does a second review by another model find more than a second review by the same one?

## Method

- **Tasks:** 10 code changes from 4 of my projects, each following real implementation work. The reviewer gets the repository, the change and a request to review it.
- **Runs:** 374. Three per task and setting; Opus high and xhigh reviewed `r05` ten times.
- **Score, 100 points** ([score.py](../judging/score.py)): serious bugs found 60, no false alarms 20, rating the harm right 20. Serious means High or Medium; a High counts three times.
- **Judging:** Opus checked every finding for truth ([instructions](../judging/review-findings.md)). Astra then checked every report for every serious bug ([instructions](../judging/review-which-bugs-were-found.md)). Opus, Astra and Neon each rated how severe the bugs are ([rule](../judging/severity-rule.md)), so in reviews the judges differ only in severities.
- **Pairs:** the share of serious bugs named by at least one of two reports, averaged over every combination of runs. No extra runs were made.

## Results

![Reviews: all results](results.png)

| Model | Effort | Score | Opus judges | Astra judges | Neon judges | List price | On a plan | Minutes |
|---|---|---|---|---|---|---|---|---|
| GPT-6.3 Astra | xhigh | **76.8** | 77.0 | 77.8 | 75.6 | $6.28 | 12.8¢ | 11 |
| GPT-6.3 Astra | high | **76.1** | 75.7 | 77.6 | 75.1 | $4.10 | 8.4¢ | 7 |
| Claude Opus 5.6 | high | **74.6** | 77.2 | 74.1 | 72.4 | $2.51 | 5.4¢ | 6 |
| Claude Opus 5.6 | xhigh | **74.6** | 77.5 | 73.4 | 72.7 | $3.77 | 8.1¢ | 9 |
| Gemini 4 Neon | xhigh | **74.2** | 75.9 | 73.3 | 73.5 | $5.23 | 21.0¢ | 17 |
| GPT-6.3 Astra | medium | **74.1** | 73.6 | 75.4 | 73.5 | $1.75 | 3.6¢ | 3 |
| Claude Opus 5.6 | medium | **73.0** | 75.7 | 72.5 | 70.9 | $2.03 | 4.4¢ | 5 |
| Gemini 4 Neon | high | **70.1** | 71.8 | 69.5 | 69.0 | $3.41 | 13.7¢ | 12 |
| GPT-6.2 Sol | xhigh | **68.8** | 70.3 | 69.8 | 66.3 | $0.94 | 4.5¢ | 7 |
| GPT-6.2 Sol | high | **68.8** | 70.0 | 70.0 | 66.4 | $0.90 | 4.3¢ | 7 |
| GPT-6.2 Sol | medium | **66.4** | 66.8 | 68.2 | 64.1 | $0.62 | 3.0¢ | 4 |
| Gemini 4 Neon | medium | **65.1** | 67.1 | 65.4 | 62.7 | $1.60 | 6.4¢ | 6 |

Where the points come from (average of the three judges):

| Model | Effort | Serious bugs found, 60 | No false alarms, 20 | Harm rated right, 20 |
|---|---|---|---|---|
| GPT-6.3 Astra | xhigh | 40.3 | 19.9 | 16.7 |
| GPT-6.3 Astra | high | 39.6 | 19.8 | 16.7 |
| Claude Opus 5.6 | high | 40.6 | 19.8 | 14.1 |
| Claude Opus 5.6 | xhigh | 41.2 | 19.9 | 13.5 |
| Gemini 4 Neon | xhigh | 40.3 | 19.6 | 14.3 |
| GPT-6.3 Astra | medium | 37.5 | 19.8 | 16.8 |
| Claude Opus 5.6 | medium | 39.5 | 19.9 | 13.6 |
| Gemini 4 Neon | high | 35.9 | 19.9 | 14.3 |
| GPT-6.2 Sol | xhigh | 33.9 | 19.8 | 15.1 |
| GPT-6.2 Sol | high | 33.8 | 19.8 | 15.2 |
| GPT-6.2 Sol | medium | 31.8 | 19.8 | 14.8 |
| Gemini 4 Neon | medium | 31.8 | 19.9 | 13.4 |

Share of the 45 serious bugs found, by Opus's severities:

| Reviews | Serious bugs found |
|---|---|
| Claude Opus 5.6 high + GPT-6.3 Astra xhigh | 80% |
| Claude Opus 5.6 high + GPT-6.3 Astra high | 78% |
| Claude Opus 5.6 high + Gemini 4 Neon xhigh | 78% |
| GPT-6.3 Astra xhigh + Gemini 4 Neon xhigh | 73% |
| Claude Opus 5.6 high, twice | 72% |
| Claude Opus 5.6 high + GPT-6.2 Sol xhigh | 70% |
| Gemini 4 Neon xhigh, twice | 67% |
| Claude Opus 5.6 high, once | 63% |
| GPT-6.3 Astra xhigh, twice | 60% |
| GPT-6.3 Astra xhigh, once | 56% |
| Gemini 4 Neon xhigh, once | 56% |
| GPT-6.2 Sol xhigh, twice | 44% |
| GPT-6.2 Sol xhigh, once | 38% |

![Reviews in pairs](pairs.png)

[analyze.py](../analyze.py) prints every pair, under each judge's severities. Every run: [runs.csv](runs.csv). Every run's points from each judge: [scores.csv](scores.csv). Which report named which bug: [bugs-found.csv](bugs-found.csv), severities in [bugs.csv](bugs.csv).

## How the judges differ

Opus put Opus xhigh first (77.5) and Astra put Astra xhigh first (77.8). Neon put Astra xhigh first (75.6), not its own model. No judge was told which model made what. The scores above are the average of the three.

![Reviews: each judge's scores](judges.png)

| Opus judges | Astra judges | Neon judges |
|---|---|---|
| ![Reviews, Opus as judge](judge-opus.png) | ![Reviews, Astra as judge](judge-astra.png) | ![Reviews, Neon as judge](judge-neon.png) |

## More charts

| Subscription cost | List price | Time |
|---|---|---|
| ![Reviews: score vs. subscription cost](score-vs-subscription-cost.png) | ![Reviews: score vs. list price](score-vs-list-price.png) | ![Reviews: score vs. time](score-vs-time.png) |

![Reviews: where the points come from](points.png)

## Findings

1. **Astra plus Opus found the most: 80%.** With Astra's or Neon's severities the same pair finds 78 to 79%.
2. **It depends on which second model.** Opus high plus Neon xhigh reaches 78%. Opus high plus Sol xhigh finds 70%, less than Opus high twice.
3. **Opus finds the most serious bugs, Astra rates the harm closest to the judges.** That's why Astra scores higher while finding slightly fewer.
4. **Sol is behind in reviews,** though it was close to the top in builds.

## Caveats

- Ten tasks and 45 serious bugs. A gap under about 5 points can be chance.
- A pair is two reports put together, so it costs two reviews.
- `r01` and `r10` had no serious bug, so only false alarms could cost points there.
- Astra checked which reports named which bug, its own included, without being told who wrote them.
- Opus's seven extra reviews each of `r05` ran on December 30, because xhigh had missed one of its two serious bugs once.
