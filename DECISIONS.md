# Decision log

The decisions you made on the ladder, in your own words.
About one to two pages in total: each answer is two to four sentences with one number or one quote in it.

This file is the write-up of the project since version 0.2.
It replaces `EVAL.md`, which you no longer need to write.
If you already wrote a section of `EVAL.md` that answers a prompt here, keep it and point to it, such as "See EVAL.md, section 3", with one sentence that gives the answer.

The numbers come from `REPORT.md`, which `uv run p3 report --write` writes from your scored runs, so you never copy a table by hand.
Your ratings come from your major reviews in `reviews/`.
Specifics beat polish: a short, honest answer with a number in it is worth more than a long vague one, and "it did not pay off" is a full answer when you measured it.

Answer prompts 1 to 3 as you finish each step, while the decision is still fresh, and the rest once `final` has its runs.
Each prompt ends with a marker line.
Replace that line with your answer.
`uv run p3 check` reports a marker as work still to do, and `uv run p3 check --final` fails while any marker is left.

Please do not let an agent write these for you.
They are about what you chose and what you saw, and the Builder and the Guide never write them.

---

## 1. Step 1: the skill change that mattered most

Of everything you changed while building `c1-skills`, which one change to a skill made the biggest difference, and how do you know?
Name the round, and give the evidence: a rating that moved, a check in `REPORT.md` that moved, or a quote from an output before and after.

The biggest difference came from the grading skill in Round 9, when I changed the feedback-length guidance from general targets to explicit word-count ceilings and added a final word-count check. Round 10 showed that this worked: the summary dropped from 156 words and six sentences to 83 words and three sentences, while grading accuracy remained unchanged at 1.00 verdict agreement, 0.00 false-wrong verdicts, and 1.00 misconception detection. This made the feedback much easier to read without sacrificing the explanations learners need.

---

## 2. Step 2: which review loop earned its cost

In `c2-review` you put reviewers on teach, quiz and grade.
Which loop earned its cost and which did not?
For each of the two, give what it cost in tokens against `c1-skills` and one thing its reviewer caught, or say that it caught nothing.

I think the quiz review loop earned its cost, even though token usage increased from 0.25M in c1-skills to 1.01M in c2-review (4.0×). The reviewer caught several issues that the benchmark scores did not show, including q4 having no clear criterion for “should” and q6's distractors not representing specific misconceptions. I am less convinced that the teach review loop justified its additional cost: token usage increased from 1.14M to 2.32M (2.0×), although the reviewer did catch an important technical issue—the lesson's cost comparison assumed no prompt caching without stating that assumption.

---

## 3. Step 3: whether splitting the teach job paid

`c3-split` splits the teach job across subagents.
Did the lesson get better by your own ratings, and what did the split cost against `c2-review`?
Say in one sentence whether you would pay that price again.

The lesson improved in structure, practical application, and separation of responsibilities, although my ratings remained at 4/5 for technical correctness, 4/5 for pedagogy, and 5/5 for alignment. Compared with c2-review, the teach pipeline used 16% more tokens (2.69M vs. 2.32M) and took 2.4 minutes longer (10.2 vs. 7.8 minutes), while maintaining 1.00 factual accuracy, zero misconceptions, and zero dead links. I would pay this price again because the separate planning, source-verification, and writing stages make the lesson development process more organized and easier to inspect, but I would prioritize improving the final editing handoff before adding more subagents.

---

## 4. `final`: what you kept, what you dropped, and a change that did not pay

Which components did `final` keep and which did it drop, and what rule did you use to decide?
Then name one change anywhere on the ladder that did not pay off: what you expected, what you measured, and what you did about it.

I kept all 11 skills and subagents in the final configuration because each served a role in the teaching, tutoring, assessment, or review pipeline; I did not permanently drop any components. When I added the grade-reviewer in c2-review, I expected it to catch grading errors and improve the quality of feedback explanations. However, the grade job's cost increased from $0.43 to $1.05 per run, while the objective grading metrics remained unchanged. The blind comparison favored the baseline 18–6, although the review loop shortened feedback summaries from 95 and 97 words to 79 and 87 words; I retained it in final despite this mixed evidence.

---

## 5. The ablation

Which component did you remove, and what did you predict would happen to quality and to cost before you ran it?
Then the result, with the numbers of the ablation's run beside `final`'s, and what one run lets you claim and what it does not.

I tested the references-finder by removing it from the teach pipeline in the final-minus-references-finder ablation. I did not record a prediction before the run. The ablation used 2.52M tokens, took 10.5 minutes, and cost $2.09; final's two teaching runs used 2.56–4.09M tokens, averaged 10.4 minutes and $2.22, and had a mean length ratio of 0.93, compared with 0.936 in the ablation. Factual accuracy was 1.00 in both, with no misconceptions or dead links; since this was only one ablation run and source traceability was not measured, I can say that removing the finder showed no measurable decline in the evaluated lesson metrics in this run, but I cannot conclude that it has no value or that the result would repeat.

---

## 6. Your blind picks against your open reviews

You reviewed `final` openly, knowing you built it, and then compared it with `c0-baseline` blind.
Give the blind tally for each job, and say where it agreed with your open reviews and where it did not.
Where they disagreed, say what you think happened.

The blind results were mixed: teach was tied 1–1, quiz favored final 2–0, grade favored c0-baseline 18–6, and tutor narrowly favored final 7–5. The quiz and tutor results generally agree with my open reviews, where I rated final's quiz coverage 5, feedback usefulness 5, and personalization 5. The grade result disagrees with my open ratings of feedback usefulness (5), explains enough (4), and personalization (5); I think baseline often gave more direct, step-by-step explanations, concrete examples, and feedback that built on the learner's own reasoning, while final's summaries were shorter. The teach result is inconclusive: my open ratings were positive, but the blind comparison showed no preference.

---

## 7. The test topic

You tuned the tutor on the shared topic only.
On your test topic, did `final` still beat `c0-baseline`, and was the gain smaller, the same, or larger than on the shared topic?
Give one number or one quote from each config's output on it.

Final did not consistently beat c0-baseline on the held-out test topic, rock-mass-classification (RMR89). Its lesson factual-correctness gain was larger than on the shared topic (0.67 to 1.00, compared with 0.83 to 1.00), and quiz key agreement improved only on the test topic (0.67 to 1.00, compared with 1.00 to 1.00 on the shared topic); however, grading fell from 1.00 to 0.83 and tutor behavior fell from 0.75 to 0.50. The baseline tutor gave a more detailed example: "That gives a final RMR of 53," while final used a different example: "An unfavourable set (−10) gives a final RMR of 50." Both replies invented input values instead of asking the learner for the missing information, so neither passed the tutor test; the results show larger lesson and quiz gains, but weaker grading and tutoring on the held-out topic.

---

## 8. The judge check

The bench's judge scored your lessons' facts and your tutor's replies.
Label ten of the items it judged yourself, before you look at its verdicts.
On how many of the ten did you agree with it, and what was one disagreement about?

I independently labeled all ten items and agreed with the judge on 9 of 10. My one disagreement was F3.4: I marked it present and correct because the lesson explains that context adds to token costs, caching makes repeated text cheaper but not free, and long contexts can reduce recall reliability. The judge marked it not present because the lesson never explicitly says that longer context increases the time taken by a model call. Looking back, I think the judge's distinction is reasonable because F3.4 includes call time as well as cost and reliability.

---

## 9. The stretch

What you tried, what it showed, and the one number that says so.
For the length study, give the outcome your `PREREG.md` rule points to.
If you did not take a stretch, write "No stretch."

The length study did not support my hypothesis that c1-skills would lose more factual accuracy than final as lesson length increased from 10 to 60 minutes. The difference between the configurations' changes in teach_facts_correct was 0.083, below my preregistered threshold of Δ = 0.167, so the applicable Section 4 outcome is "they differ by less than Δ": no difference as large as one target fact was observed in these runs. Blind preferences were inconclusive at both lengths, while final used 5.16 times as many tokens per estimated lesson minute at 10 minutes and 4.13 times as many at 60 minutes.
