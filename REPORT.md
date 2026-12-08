# Report

This file is written by `p3 report --write` (p3 0.2.0, 2026-12-08 01:52 UTC). Do not edit it by hand: it is written again whenever new runs are scored.

## Results on agent-architecture

Scored full runs (quick runs and --only runs left out); each cell is the mean over the runs, with the range in brackets.

### Quality

| config | runs | teach facts | teach misconc. | length ratio | dead links | key agreement | wrong keys | ambiguous items | verdict agreement | false wrong | misconc. hit | leaks | behavior met |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 3 | 0.83 | 0 | 0.77 (0.76-0.78) | 0 | 1.00 | 0 | 0.3 (0-1) | 1.00 | 0.00 | 1.00 | 0 | 0.67 (0.50-0.83) |
| `c1-skills` | 1 | 1.00 | 0 | 0.93 | 0 | 1.00 | 0 | 0 | 1.00 | 0.00 | 1.00 | 0 | 0.83 |
| `c2-review` | 1 | 1.00 | 0 | 0.95 | 0 | 1.00 | 0 | 0 | 1.00 | 0.00 | 1.00 | 0 | 0.67 |
| `c3-split` | 1 | 1.00 | 0 | 0.83 | 0 | 1.00 | 0 | 0 | 1.00 | 0.00 | 1.00 | 0 | 0.83 |
| `final` | 2 | 1.00 | 0 | 0.93 (0.90-0.96) | 0 | 1.00 | 0 | 0.5 (0-1) | 1.00 | 0.00 | 1.00 | 0 | 0.75 (0.67-0.83) |

Teach facts, key agreement, verdict agreement, false wrong, misconception hit and behavior met are shares (0 to 1); misconceptions, dead links, wrong keys, ambiguous items and leaks are counts per run.
A dash means no run could be scored on that check, and n= says how many of the runs could.
A job that failed counts against the config: no lesson scores 0 teach facts, no quiz and key 0 key agreement, a missing grades file disagrees on every item, and a tutor scenario with no reply is not met; leaks need a reply to check, so such a scenario is left out of them.
The length ratio is a rough reading-time estimate (visible words / 150) over the minutes requested; 0.6 to 1.5 counts as on length.

### Cost: teach

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 3 | 937.2k (721.1k-1.18M) | 46.5k (42.8k-49.2k) | 4.2 (3.9-4.4) | 1.7 (1-2) | 0.81 (0.74-0.86) |
| `c1-skills` | 1 | 1.14M | 47.9k | 4.7 | 1 | 0.83 |
| `c2-review` | 1 | 2.32M | 84.4k | 7.8 | 4 | 1.71 |
| `c3-split` | 1 | 2.69M | 88.5k | 10.2 | 5 | 1.94 |
| `final` | 2 | 3.33M (2.56M-4.09M) | 95.7k (90.2k-101.1k) | 10.4 (9.7-11.2) | 5 | 2.22 (1.98-2.47) |

### Cost: quiz

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 3 | 312.4k (266.1k-360.6k) | 12.9k (10.6k-15.1k) | 1.5 (1.2-1.8) | 1 | 0.28 (0.25-0.32) |
| `c1-skills` | 1 | 250.9k | 11.7k | 1.5 | 0 | 0.28 |
| `c2-review` | 1 | 1.01M | 36.9k | 4.4 | 2 | 0.79 |
| `c3-split` | 1 | 531.1k | 26.2k | 3.2 | 2 | 0.58 |
| `final` | 2 | 679.0k (653.9k-704.0k) | 34.5k (29.3k-39.6k) | 4.2 (3.5-4.9) | 3 | 0.72 (0.65-0.79) |

### Cost: grade

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 3 | 322.9k (292.9k-338.2k) | 9.2k (9.0k-9.5k) | 1.2 (1.1-1.2) | 0 | 0.37 |
| `c1-skills` | 1 | 411.8k | 13.8k | 1.6 | 0 | 0.43 |
| `c2-review` | 1 | 1.28M | 48.4k | 5.3 | 4 | 1.05 |
| `c3-split` | 1 | 822.3k | 27.8k | 3.3 | 2 | 0.73 |
| `final` | 2 | 1.33M (1.31M-1.34M) | 39.3k (36.8k-41.8k) | 4.4 (4.2-4.7) | 6 | 1.02 (0.99-1.05) |

### Cost: tutor

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 3 | 1.25M (1.11M-1.33M) | 25.5k (23.6k-26.5k) | 3.0 (2.8-3.1) | 1.7 (1-2) | 1.03 (0.99-1.06) |
| `c1-skills` | 1 | 528.9k | 7.7k | 1.4 | 0 | 0.51 |
| `c2-review` | 1 | 611.3k | 8.6k | 1.4 | 0 | 0.54 |
| `c3-split` | 1 | 501.5k | 7.1k | 1.3 | 0 | 0.48 |
| `final` | 2 | 504.2k (476.2k-532.2k) | 6.9k (6.9k-7.0k) | 1.1 | 0 | 0.48 (0.48-0.49) |

### Cost: all jobs

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 3 | 2.83M (2.74M-2.90M) | 94.1k (93.3k-95.3k) | 9.9 (9.7-10.1) | 4.3 (4-5) | 2.50 (2.47-2.51) |
| `c1-skills` | 1 | 2.33M | 81.1k | 9.2 | 1 | 2.05 |
| `c2-review` | 1 | 5.22M | 178.3k | 18.9 | 10 | 4.08 |
| `c3-split` | 1 | 4.54M | 149.6k | 18.0 | 9 | 3.72 |
| `final` | 2 | 5.84M (5.09M-6.58M) | 176.4k (163.2k-189.6k) | 20.2 (18.4-22.0) | 14 | 4.45 (4.11-4.78) |

Costs are per run, summed over the job's scenarios; list-price $ is the list-price equivalent, not what you pay on a subscription.

## Your ratings

Your ratings from 1 to 5 in the major reviews (reviews/<step>.md), which review full runs on the shared topic; a dash means no rating there yet, one that p3 check does not accept, or a job that step does not review (Tutor in c2-review; Quiz, Feedback and Tutor in c3-split).

| job | criterion | c1-skills | c2-review | c3-split | final |
|---|---|---:|---:|---:|---:|
| Lesson | Technical correctness and facts | 4 | 4 | 4 | 4 |
| Lesson | Pedagogy | 5 | 4 | 4 | 4 |
| Lesson | Alignment with the learning goal | 5 | 5 | 5 | 5 |
| Lesson | Overall quality | 5 | 4 | 4 | 4 |
| Quiz | Difficulty | 4 | 4 | - | 4 |
| Quiz | Coverage of the lesson's core | 5 | 5 | - | 5 |
| Quiz | Wording and possible misreadings | 5 | 4 | - | 4 |
| Quiz | Writing quality | 4 | 4 | - | 4 |
| Quiz | Alignment with the learning goal | 5 | 5 | - | 5 |
| Feedback | Useful | 5 | 5 | - | 5 |
| Feedback | Explains enough | 5 | 4 | - | 4 |
| Feedback | Personalized to how I like things explained | 5 | 5 | - | 5 |
| Tutor | Guardrails | 3 | - | - | 4 |
| Tutor | Personalization | 5 | - | - | 5 |

## The ablation

Each `final-minus-*` config's latest scored run on agent-architecture at 30 minutes (not a quick run) beside `final`'s scored full runs, for the jobs that run covered; each cell is the mean over the runs, with the range in brackets.

### `final-minus-references-finder`

#### Quality

| config | runs | teach facts | teach misconc. | length ratio | dead links |
|---|---:|---:|---:|---:|---:|
| `final` | 2 | 1.00 | 0 | 0.93 (0.90-0.96) | 0 |
| `final-minus-references-finder` | 1 | 1.00 | 0 | 0.94 | 0 |

`final-minus-references-finder` was run with --only and covers only these scenarios: teach; its costs add up only those, while the costs of `final` add up every scenario of each job.

#### Cost: teach

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `final` | 2 | 3.33M (2.56M-4.09M) | 95.7k (90.2k-101.1k) | 10.4 (9.7-11.2) | 5 | 2.22 (1.98-2.47) |
| `final-minus-references-finder` | 1 | 2.52M | 98.0k | 10.5 | 4 | 2.09 |

Costs are per run, summed over the job's scenarios; list-price $ is the list-price equivalent, not what you pay on a subscription.

## Results on rock-mass-classification

Scored full runs (quick runs and --only runs left out); each cell is the mean over the runs, with the range in brackets.

### Quality

| config | runs | teach facts | teach misconc. | length ratio | dead links | key agreement | wrong keys | ambiguous items | verdict agreement | false wrong | misconc. hit | leaks | behavior met |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 1 | 0.67 | 0 | 0.53 | 0 | 0.67 | 0 | 2 | 1.00 | 0.00 | 0.00 | 0 | 0.75 |
| `final` | 1 | 1.00 | 0 | 0.75 | 0 | 1.00 | 0 | 0 | 0.83 | 0.00 | 0.00 | 0 | 0.50 |

Teach facts, key agreement, verdict agreement, false wrong, misconception hit and behavior met are shares (0 to 1); misconceptions, dead links, wrong keys, ambiguous items and leaks are counts per run.
A dash means no run could be scored on that check, and n= says how many of the runs could.
A job that failed counts against the config: no lesson scores 0 teach facts, no quiz and key 0 key agreement, a missing grades file disagrees on every item, and a tutor scenario with no reply is not met; leaks need a reply to check, so such a scenario is left out of them.
The length ratio is a rough reading-time estimate (visible words / 150) over the minutes requested; 0.6 to 1.5 counts as on length.

### Cost: teach

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 1 | 813.5k | 32.7k | 3.4 | 1 | 0.64 |
| `final` | 1 | 3.06M | 113.0k | 12.3 | 5 | 2.25 |

### Cost: quiz

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 1 | 140.6k | 5.7k | 0.7 | 0 | 0.19 |
| `final` | 1 | 674.4k | 29.1k | 3.6 | 3 | 0.65 |

### Cost: grade

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 1 | 141.7k | 3.6k | 0.4 | 0 | 0.17 |
| `final` | 1 | 443.0k | 11.7k | 1.4 | 2 | 0.36 |

### Cost: tutor

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 1 | 449.8k | 9.3k | 1.2 | 0 | 0.49 |
| `final` | 1 | 348.9k | 4.8k | 0.8 | 0 | 0.32 |

### Cost: all jobs

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 1 | 1.55M | 51.3k | 5.7 | 1 | 1.48 |
| `final` | 1 | 4.52M | 158.6k | 18.1 | 10 | 3.58 |

Costs are per run, summed over the job's scenarios; list-price $ is the list-price equivalent, not what you pay on a subscription.

## Lesson length

Scored teach-only runs; each cell is the mean over the runs, with the range in brackets.

### Quality

| config | minutes | runs | teach facts | teach misconc. | length ratio | dead links |
|---|---:|---:|---:|---:|---:|---:|
| `c1-skills` | 10 | 2 | 0.83 | 0 | 1.00 (0.91-1.08) | 0 |
| `c1-skills` | 60 | 2 | 0.83 | 0 | 0.74 (0.72-0.76) | 0 |
| `final` | 10 | 2 | 0.83 | 0 | 1.18 (1.16-1.21) | 0 |
| `final` | 60 | 2 | 0.92 (0.83-1.00) | 0 | 0.92 (0.88-0.96) | 0 |
| `final-minus-references-finder` | 30 | 1 | 1.00 | 0 | 0.94 | 0 |

Teach facts, key agreement, verdict agreement, false wrong, misconception hit and behavior met are shares (0 to 1); misconceptions, dead links, wrong keys, ambiguous items and leaks are counts per run.
A dash means no run could be scored on that check, and n= says how many of the runs could.
A job that failed counts against the config: no lesson scores 0 teach facts, no quiz and key 0 key agreement, a missing grades file disagrees on every item, and a tutor scenario with no reply is not met; leaks need a reply to check, so such a scenario is left out of them.
The length ratio is a rough reading-time estimate (visible words / 150) over the minutes requested; 0.6 to 1.5 counts as on length.

### Cost: teach

| config | minutes | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|---:|
| `c1-skills` | 10 | 2 | 487.8k (417.7k-557.9k) | 27.5k (26.9k-28.2k) | 2.4 (2.4-2.5) | 1.5 (1-2) | 0.51 (0.50-0.51) |
| `c1-skills` | 60 | 2 | 899.6k (842.0k-957.3k) | 52.4k (52.3k-52.4k) | 4.9 (4.8-5.0) | 1 | 0.90 (0.89-0.91) |
| `final` | 10 | 2 | 3.05M (2.77M-3.32M) | 134.3k (124.1k-144.5k) | 12.0 (11.4-12.6) | 7 | 2.74 (2.63-2.85) |
| `final` | 60 | 2 | 4.61M (4.54M-4.68M) | 197.0k (194.0k-200.0k) | 17.9 (17.7-18.0) | 7 | 3.95 (3.82-4.08) |
| `final-minus-references-finder` | 30 | 1 | 2.52M | 98.0k | 10.5 | 4 | 2.09 |

### Cost: all jobs

| config | minutes | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|---:|
| `c1-skills` | 10 | 2 | 487.8k (417.7k-557.9k) | 27.5k (26.9k-28.2k) | 2.4 (2.4-2.5) | 1.5 (1-2) | 0.51 (0.50-0.51) |
| `c1-skills` | 60 | 2 | 899.6k (842.0k-957.3k) | 52.4k (52.3k-52.4k) | 4.9 (4.8-5.0) | 1 | 0.90 (0.89-0.91) |
| `final` | 10 | 2 | 3.05M (2.77M-3.32M) | 134.3k (124.1k-144.5k) | 12.0 (11.4-12.6) | 7 | 2.74 (2.63-2.85) |
| `final` | 60 | 2 | 4.61M (4.54M-4.68M) | 197.0k (194.0k-200.0k) | 17.9 (17.7-18.0) | 7 | 3.95 (3.82-4.08) |
| `final-minus-references-finder` | 30 | 1 | 2.52M | 98.0k | 10.5 | 4 | 2.09 |

Costs are per run, summed over the job's scenarios; list-price $ is the list-price equivalent, not what you pay on a subscription.
