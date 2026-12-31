# 01 · Ten builds

## Question

Given the same brief, which model and effort level builds best, and is the difference worth its price?

## Method

- **Tasks:** 10 pieces of work from 4 of my projects, each really delegated to a coding agent before.
- **Runs:** 210. Opus, Astra and Sol built each task twice at each effort level, Neon once.
- **Score, 100 points** ([score.py](../judging/score.py)): hidden tests 40, bugs left 25, understanding the intent 15, handling what the brief didn't specify 10, code quality 10. A build with a High bug can't score above 50; "Cap" is what that rule took away.
- **Judging:** hidden tests ran after the build, and the builder never saw them. Opus judged first ([instructions](../judging/build-first-judge.md)); Astra and Neon gave their own marks for intent, unspecified and quality ([instructions](../judging/build-other-judges.md)). Each judge rated how severe every bug is ([rule](../judging/severity-rule.md)). Every High or Medium bug was then looked for in every build of its task.
- **Time** is the whole session, tool calls and test runs included.

## Results

![Builds: all results](results.png)

| Model | Effort | Score | Opus judges | Astra judges | Neon judges | List price | On a plan | Minutes |
|---|---|---|---|---|---|---|---|---|
| Claude Opus 5.6 | xhigh | **81.0** | 84.2 | 77.3 | 81.5 | $8.66 | 18.7¢ | 25 |
| Claude Opus 5.6 | high | **80.6** | 84.0 | 77.0 | 80.7 | $6.16 | 13.3¢ | 19 |
| GPT-6.3 Astra | high | **80.2** | 80.6 | 80.9 | 79.2 | $6.38 | 13.1¢ | 13 |
| GPT-6.2 Sol | xhigh | **78.6** | 78.0 | 80.5 | 77.4 | $1.63 | 7.8¢ | 15 |
| GPT-6.3 Astra | xhigh | **78.6** | 79.4 | 78.9 | 77.6 | $9.11 | 18.6¢ | 19 |
| GPT-6.3 Astra | medium | **77.7** | 77.9 | 79.2 | 75.8 | $3.76 | 7.7¢ | 9 |
| GPT-6.2 Sol | medium | **76.0** | 75.3 | 77.4 | 75.3 | $1.40 | 6.6¢ | 12 |
| Claude Opus 5.6 | medium | **75.9** | 80.0 | 71.8 | 76.0 | $4.85 | 10.4¢ | 17 |
| GPT-6.2 Sol | high | **75.1** | 75.4 | 75.6 | 74.1 | $1.61 | 7.7¢ | 15 |
| Gemini 4 Neon | xhigh | **74.8** | 77.4 | 72.2 | 74.8 | $7.65 | 30.7¢ | 25 |
| Gemini 4 Neon | high | **68.6** | 70.2 | 67.3 | 68.3 | $4.40 | 17.7¢ | 30 |
| Gemini 4 Neon | medium | **65.3** | 67.4 | 64.1 | 64.3 | $2.69 | 10.8¢ | 26 |

Where the points come from (average of the three judges):

| Model | Effort | Hidden tests, 40 | Bugs left, 25 | Intent, 15 | Unspecified, 10 | Quality, 10 | Cap |
|---|---|---|---|---|---|---|---|
| Claude Opus 5.6 | xhigh | 40.0 | 13.3 | 13.6 | 8.7 | 8.2 | -2.8 |
| Claude Opus 5.6 | high | 39.8 | 13.5 | 13.3 | 8.5 | 8.0 | -2.6 |
| GPT-6.3 Astra | high | 39.6 | 13.6 | 13.1 | 7.7 | 8.1 | -1.9 |
| GPT-6.2 Sol | xhigh | 39.6 | 12.6 | 12.9 | 7.4 | 7.6 | -1.4 |
| GPT-6.3 Astra | xhigh | 38.9 | 13.9 | 12.4 | 7.3 | 8.1 | -2.0 |
| GPT-6.3 Astra | medium | 39.2 | 13.2 | 12.4 | 7.3 | 7.2 | -1.6 |
| GPT-6.2 Sol | medium | 39.2 | 11.7 | 12.2 | 7.2 | 7.6 | -1.9 |
| Claude Opus 5.6 | medium | 37.7 | 13.6 | 12.2 | 8.2 | 7.9 | -3.6 |
| GPT-6.2 Sol | high | 36.5 | 14.1 | 11.8 | 6.9 | 7.3 | -1.6 |
| Gemini 4 Neon | xhigh | 39.0 | 13.1 | 11.5 | 6.8 | 5.9 | -1.5 |
| Gemini 4 Neon | high | 37.7 | 10.7 | 11.0 | 6.2 | 5.7 | -2.7 |
| Gemini 4 Neon | medium | 36.7 | 9.5 | 10.3 | 5.6 | 5.4 | -2.3 |

Bugs left per build, by Opus's severities:

| Model | Effort | High | Medium | Low |
|---|---|---|---|---|
| Claude Opus 5.6 | xhigh | 0.25 | 1.20 | 4.35 |
| Claude Opus 5.6 | high | 0.15 | 1.20 | 4.20 |
| GPT-6.3 Astra | high | 0.05 | 2.05 | 4.34 |
| GPT-6.2 Sol | xhigh | 0.05 | 2.50 | 5.25 |
| GPT-6.3 Astra | xhigh | 0.00 | 2.40 | 4.33 |
| GPT-6.3 Astra | medium | 0.10 | 2.15 | 5.50 |
| GPT-6.2 Sol | medium | 0.10 | 2.75 | 5.70 |
| Claude Opus 5.6 | medium | 0.25 | 1.40 | 4.05 |
| GPT-6.2 Sol | high | 0.20 | 1.90 | 5.80 |
| Gemini 4 Neon | xhigh | 0.20 | 2.50 | 5.50 |
| Gemini 4 Neon | high | 0.30 | 3.00 | 6.10 |
| Gemini 4 Neon | medium | 0.30 | 3.40 | 5.00 |

Every run: [runs.csv](runs.csv). Every run's points from each judge: [scores.csv](scores.csv).

## How the judges differ

Opus put Opus xhigh first (84.2) and Astra put Astra high first (80.9). Neon put Opus xhigh first (81.5), not its own model. No judge was told which model made what. The scores above are the average of the three.

![Builds: each judge's scores](judges.png)

| Opus judges | Astra judges | Neon judges |
|---|---|---|
| ![Builds, Opus as judge](judge-opus.png) | ![Builds, Astra as judge](judge-astra.png) | ![Builds, Neon as judge](judge-neon.png) |

## More charts

| Subscription cost | List price | Time |
|---|---|---|
| ![Builds: score vs. subscription cost](score-vs-subscription-cost.png) | ![Builds: score vs. list price](score-vs-list-price.png) | ![Builds: score vs. time](score-vs-time.png) |

![Builds: where the points come from](points.png)

## Findings

1. **The top is too close to call.** Four settings from three models lie within 2.4 points.
2. **xhigh gave no clear gain over high for Opus and Astra.** Opus scored 0.4 more, Astra 1.6 less, and both cost about 40% more. Sol (+3.6) and Neon (+6.2) scored higher at xhigh.
3. **Sol is the cheap one.** Sol xhigh costs about a quarter of Astra high at list prices. On a plan the gap is smaller, about 8¢ against 13¢.
4. **Opus left the fewest serious bugs,** counted by its own severities.

## Caveats

- Ten tasks, one or two builds each. The same setting can move by 10 points or more on one task from one build to the next. Neon built each task once, so its scores are the least certain.
- Opus's second builds ran on December 30, after the first results were known. They moved Opus high from 83.5 to 80.6 and Opus xhigh from 79.9 to 81.0.
- Neon at medium and at high each had one build that hung and was stopped after 150 minutes. Its time counts; its price is empty in `runs.csv`.
- A judge could set a hidden test aside as unfair. In a build where all were set aside, the other parts carry the score.
- The judges disagree on the winner: Opus and Neon put Opus xhigh first, Astra puts Astra high first and Opus xhigh sixth.
