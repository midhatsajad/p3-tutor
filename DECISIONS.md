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

TODO: your answer to prompt 4.

---

## 5. The ablation

Which component did you remove, and what did you predict would happen to quality and to cost before you ran it?
Then the result, with the numbers of the ablation's run beside `final`'s, and what one run lets you claim and what it does not.

TODO: your answer to prompt 5.

---

## 6. Your blind picks against your open reviews

You reviewed `final` openly, knowing you built it, and then compared it with `c0-baseline` blind.
Give the blind tally for each job, and say where it agreed with your open reviews and where it did not.
Where they disagreed, say what you think happened.

TODO: your answer to prompt 6.

---

## 7. The test topic

You tuned the tutor on the shared topic only.
On your test topic, did `final` still beat `c0-baseline`, and was the gain smaller, the same, or larger than on the shared topic?
Give one number or one quote from each config's output on it.

TODO: your answer to prompt 7.

---

## 8. The judge check

The bench's judge scored your lessons' facts and your tutor's replies.
Label ten of the items it judged yourself, before you look at its verdicts.
On how many of the ten did you agree with it, and what was one disagreement about?

TODO: your answer to prompt 8.

---

## 9. The stretch

What you tried, what it showed, and the one number that says so.
For the length study, give the outcome your `PREREG.md` rule points to.
If you did not take a stretch, write "No stretch."

TODO: your answer to prompt 9.
