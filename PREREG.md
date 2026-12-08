# Pre-registration: the length study

This file is for 598E students, for whom the length study is the required rider, and for 498E students who chose it as their stretch.
Everyone else can ignore it or delete it.

A pre-registration is a claim you write down, with the analysis that will judge it, before you can see the answer.
Its value is that the claim can be wrong in a way anyone can check, and that you cannot bend it afterwards to fit the numbers.
A clear "no difference as large as the one I cared about" scores as well as a confirmation, so you have no reason to hedge.

**Git history is how I will know the order.**
Fill in sections 1 to 4 and commit this file before the first of the eighteen length-study runs.
`uv run p3 check --final` reads `git log` and confirms that the commit came first.
After that commit, do not edit sections 1 to 4.
If something must change, add a dated entry in section 6 and leave the original as it was.
Section 5 you write at the end, after the runs and the comparisons.

Each section that needs your words ends with a marker line.
Replace that line with your answer; `uv run p3 check --final` fails while one is left.

The design is fixed: two configs, three lengths, three teach-only runs in each cell, on the shared topic.

| | 10 minutes | 30 minutes | 60 minutes |
|---|---|---|---|
| `c1-skills` | 3 runs | 3 runs | 3 runs |
| `final` | 3 runs | 3 runs | 3 runs |

```
uv run p3 bench --config c1-skills --only teach --minutes 10 --repeats 3
uv run p3 bench --config c1-skills --only teach --minutes 30 --repeats 3
uv run p3 bench --config c1-skills --only teach --minutes 60 --repeats 3
uv run p3 bench --config final --only teach --minutes 10 --repeats 3
uv run p3 bench --config final --only teach --minutes 30 --repeats 3
uv run p3 bench --config final --only teach --minutes 60 --repeats 3
```

After the runs, one blind comparison per length, each pairing only the study's teach-only runs at that length, three pairs each:

```
uv run p3 compare c1-skills final --job teach --teach-only --minutes 10
uv run p3 compare c1-skills final --job teach --teach-only --minutes 30
uv run p3 compare c1-skills final --job teach --teach-only --minutes 60
```

`--teach-only` matters at 30 minutes, where the ladder's full runs of `c1-skills` and `final` hold a 30-minute lesson too; it keeps them out, so every length is paired the same way.
These three sessions are your second blind comparison of the project, beside `c0-baseline` against `final`, and you make no other on top.
The numbers for every cell come from one command:

```
uv run p3 report --configs c1-skills,final --teach-only
```

---

## 1. Hypothesis

One or two sentences: as the requested length grows from 10 to 60 minutes, which config loses more quality, in which measure, and why you expect it.
For example: "The single-agent `c1-skills` loses more than `final` as lessons get longer, because one context writing a 60-minute lesson drifts from the plan, so its `teach_facts_correct` falls further from 10 to 60 minutes, and `final` wins more of the blind pairs at 60 minutes than at 10."
It should be something you could be wrong about.

I expect c1-skills to lose more factual accuracy than final as lesson length increases from 10 to 60 minutes, measured by teach_facts_correct. The additional planning, writing, and review steps in final should help maintain factual coverage and correctness in longer lessons, while the simpler c1-skills pipeline may be more vulnerable to omissions or errors as the amount of material grows.

---

## 2. The smallest difference that matters

Choose one primary measure now, so you cannot pick the better one afterwards, and say how large a difference in it would matter to a learner, and why that size.
Call it Δ (delta).

Know what three runs per cell can show before you choose.
There are three blind teach pairs at each length, and even 3 of 3 for one config has a two-sided sign-test p-value of 0.25, so no single length can settle a preference on its own.
Across all three lengths there are nine pairs: 8 of 9 gives a p-value of about 0.04, and 7 of 9 about 0.18.
An objective measure, such as `teach_facts_correct` or the judge's level fit, gives three numbers per cell, and you can see a difference only when it is larger than the spread between the three runs.
So choose a Δ that is large enough to matter and large enough for three runs to see.

My primary measure is teach_facts_correct, the share of the six target facts judged correct. I set Δ = 1/6, approximately 0.167, because one fact represents about 16.7 percentage points of this measure. I consider a difference of this size meaningful because it represents one additional target fact being judged correct. Differences smaller than Δ will not count as a meaningful quality difference for this study. I will report the mean and range of the two runs in each cell, recognizing that two runs provide limited evidence and that run-to-run variation may make smaller differences difficult to distinguish.

---

## 3. The measures

Name each measure you will report, and how you will compute it.
At least these:

- **Your primary measure** from section 2, per cell, as the mean and the range of the three runs.
- **The blind comparison** of `c1-skills` against `final` at each length, one session per length, never across lengths, and `final`'s share of the non-tie picks at each.
- **Length accuracy:** `teach_length_ratio` per cell, the lesson's estimated reading time against the minutes requested.
  It is a rough estimate at 150 words a minute, and a "60-minute" lesson that is really 35 confounds every other measure, so say now what you will do with a cell whose lessons miss their length.
- **Cost against length:** tokens per minute of lesson for each config, and whether `final`'s overhead grows in step with length or faster.
  Say whether you divide by the minutes requested or by the estimated minutes.

I will report the following measures:

- Primary measure: teach_facts_correct for c1-skills and final at 10 and 60 minutes, reported as the mean and range across the two runs in each cell.

- Blind comparison: I will compare c1-skills against final separately at 10 and 60 minutes, using only the two teach-only runs at each length. I will report the number of wins, losses, and ties, final's share of non-tie picks, and my could-tell share for each comparison.

- Thirty-minute results: I will report the existing 30-minute ladder results descriptively, but will not include them in the primary length-study comparison or blind comparisons. These are not the two teach-only runs specified for the study.

- Lesson quality: I will also report teach_facts_present, teach_misconceptions, teach_dead_links, and the judge's level-fit rating for each cell. These are secondary measures and will not replace the primary measure.

- Length accuracy: I will report teach_length_ratio for every run and the mean and range for each cell. The benchmark considers ratios from 0.6 to 1.5 on length. I will flag a cell if either run falls outside this range. If either the 10-minute or 60-minute cell for a configuration is flagged, I will treat that configuration's 10-to-60-minute quality comparison as inconclusive because the requested lengths were not reliably achieved. I will still report all results rather than discard runs.

- Cost against length: I will calculate tokens per estimated minute of lesson by dividing each run's total token use by its estimated lesson minutes. I will report the mean and range for each cell. I will compare final's tokens-per-estimated-minute ratio against c1-skills at 10 and 60 minutes. If this ratio increases from 10 to 60 minutes, final's overhead relative to c1-skills grows with lesson length; if it remains similar, the relative overhead is approximately stable; if it decreases, the relative overhead becomes smaller.

I will also report elapsed time and monetary cost for each cell as supporting efficiency measures. I will use estimated lesson minutes, rather than requested minutes, when calculating tokens per minute so that the calculation reflects the actual length produced.

---

## 4. The analysis, and what each result will mean

The comparison is the change from 10 to 60 minutes in your primary measure, for each config, read against the spread of the three runs.
Write the rule now.
This is the default rule, and you can tighten it, but do not loosen it after you see your numbers.

| The result | I will say |
|---|---|
| the two configs' changes differ by Δ or more in the direction I predicted, and the two runs' ranges at 60 minutes do not overlap | supported |
| they differ by Δ or more in the other direction, and the ranges at 60 minutes do not overlap | contradicted: the opposite holds on these runs |
| they differ by less than Δ | no difference as large as Δ on these runs, with the ranges reported |
| anything else | inconclusive with two runs per cell, and I say so |

Then name the threats to validity you will report (lecture 22): blinding failures (your could-tell share at each length), judge bias toward longer outputs (lecture 24), the rough length estimate, and three runs per cell.
Say which one worries you most for your hypothesis.

I will use the decision rule in the table above without loosening it after seeing the results. For each configuration, I will calculate the change in mean teach_facts_correct from 10 to 60 minutes. I will then compare the size and direction of those changes. The difference between the two configurations' changes must be at least Δ = 1/6 (approximately 0.167), and the ranges of their two runs at 60 minutes must not overlap, before I call the hypothesis supported or contradicted. If the difference is smaller than Δ, I will report that no difference as large as one target fact was observed in these runs. Other results will be reported as inconclusive. If either the 10-minute or 60-minute cell for a configuration falls outside the benchmark's 0.6–1.5 length-ratio band, that configuration's 10-to-60-minute quality comparison will also be treated as inconclusive.

I will report four threats to validity:

- Blinding failures: I may recognize which configuration produced a lesson. I will report my could-tell share separately at 10 and 60 minutes because recognizing a configuration could influence my preferences.
- Judge bias toward longer outputs: the judge may favor longer lessons because they contain more detail or appear more comprehensive, even when that additional material does not improve learning.
- Rough length estimation: reading time is estimated at 150 words per minute, so teach_length_ratio may not represent the actual time a learner needs to understand the material.
- Small number of runs: two runs per cell provide limited evidence, and individual run variation may strongly affect the means and ranges.

The threat I am most concerned about is judge bias toward longer outputs. The primary measure depends on the judge evaluating factual correctness, and longer lessons may contain more claims and detail that influence its assessment. This could affect the comparison between configurations independently of whether the additional content genuinely improves learning.

---

## 5. Outcome (write this after the fact)

What did each measure show, cell by cell?
Which row of the table in section 4 is it?
Did the lessons meet their lengths, and what did the cost per minute of lesson do?
What would you do next, and what would you want a reader to take from this?

The primary measure, teach_facts_correct, showed that c1-skills averaged 0.833 at both 10 and 60 minutes, while final averaged 0.833 at 10 minutes and 0.917 at 60 minutes. The change was therefore 0.000 for c1-skills and +0.083 for final, a difference of 0.083. This is less than the preregistered Δ of 0.167, so the applicable row in Section 4 is: "they differ by less than Δ." I therefore found no difference as large as one target fact in factual-accuracy change on these runs. The hypothesis was not supported: c1-skills did not lose factual accuracy as lesson length increased. The 60-minute ranges overlapped (0.833 for c1-skills and 0.833–1.000 for final).

The blind comparison favored c1-skills 2–0 at 10 minutes and was tied 1–1 at 60 minutes. I could not identify the configuration in any of the four pairs. Neither comparison was statistically conclusive with only two non-tie picks; the results provide a descriptive preference signal rather than strong evidence of a preference.

All eight runs met the preregistered length-accuracy band of 0.6–1.5. The mean length ratios were approximately 1.00 and 0.74 for c1-skills at 10 and 60 minutes, respectively, and 1.18 and 0.92 for final. Thus, c1-skills was closer to the requested length at 10 minutes, while final was closer at 60 minutes. No cell was flagged as inconclusive for length.

Final used more tokens per estimated lesson minute than c1-skills at both lengths: approximately 257,300 versus 49,900 at 10 minutes, and 83,900 versus 20,300 at 60 minutes. The final-to-c1-skills overhead ratio decreased from 5.16 to 4.13, indicating that its relative overhead became smaller as lesson length increased, although final remained substantially more resource-intensive. Its mean list-price cost per run was $2.74 at 10 minutes and $3.95 at 60 minutes, compared with $0.51 and $0.90 for c1-skills.

The secondary checks showed no misconceptions or dead links in any run, and the judge's level-fit rating was 4 throughout. I would next examine whether the additional planning and review stages in final improve learning outcomes enough to justify their higher cost, using learner performance or a larger set of blind comparisons rather than relying only on judged factual coverage. The main takeaway is that final maintained factual accuracy at longer lengths, but this small study did not show an improvement as large as the preregistered threshold, and it required substantially more resources.

---

## 6. Amendments

Dated entries only, one per change, each saying what changed and why.
Leave this section as it is if nothing changed.
