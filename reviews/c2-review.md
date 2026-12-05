# Reviews: c2-review

Your quick rounds while you build the review loops on teach, quiz and grade, and then the major review of `c2-review`.
Add one reviewer subagent per round, so the run before it shows the output without it and the run after it shows the output with it.
The major review covers the lesson, the quiz and the feedback, and its previous step is `c1-skills`.
Say in it whether the problems your `c1-skills` review found are gone.
`reviews/README.md` says how to write each part.
You write your thoughts, ratings and feedback; Claude Code writes only the What changed part of each round.
Keep every heading as it is, because `p3 check` reads them, and add a round by copying the last one with its marker lines.

## Quick rounds

### Round 1

**Run:** bench/runs/c1-skills/20261205-003358-agent-architecture-m30-r1, the c1-skills full run

**My thoughts:**

I want to start with the quiz reviewer. The c1-skills run showed strong quiz results, with 1.00 key agreement and no likely ambiguous questions or incorrect answer keys. However, when I reviewed the questions, I noticed that some incorrect options could be eliminated too easily. For example, q4 includes an option that directly contradicts the definition of a workflow, and q5 has an option that repeats the main clue from the question. I want the reviewer to check whether the distractors are plausible, whether they represent realistic learner misconceptions, and whether the questions require understanding rather than simply recognizing obvious answers.

**What changed:**

- Kind: new subagent
- Files: tutor/.claude/agents/quiz-reviewer.md, tutor/.claude/skills/quiz/SKILL.md
- Why: You saw wrong options that could be ruled out without understanding (q4's contradicts the definition of a workflow, q5's repeats the stem's clue), so a quiz reviewer with a fresh context now checks distractors first, then wording, difficulty, coverage, writing and alignment, and the quiz skill drafts, has it reviewed for at most two passes, and records the loop.

### Round 2

**Run:**  bench/runs/_live/20261205-222021-agent-architecture-m30-r1, an --only run of quiz and grade-s1

**My thoughts:**

The quiz reviewer helped identify problems that were not apparent from the benchmark scores alone. Although the original quiz had 1.00 key agreement and no likely ambiguous questions or incorrect keys, the reviewer found several weaknesses in the distractors and question wording. For example, in Pass 1, it flagged options that could be eliminated too easily, answer choices that repeated clues from the question stems, and an overlap between q2 and q3. It also identified that all the classification questions were testing the same answer, so q3 was replaced with a scenario involving an actual agent.

I liked that the reviewer checked the quiz again after the first set of changes. Pass 2 identified additional issues, including absolute wording, another stem clue, and a possible overlap between answer choices. The final quiz looks more balanced and tests a wider range of concepts. However, the review loop used its full two passes and increased the run time from 1.5 to 4.8 minutes and token usage from approximately 251k to 776k, so the improvement comes with a noticeable cost.

One concern is that the reviewer introduced new misconception IDs M7 to M10. I would like to check whether these represent genuinely new misconceptions or overlap with IDs that already exist in NOTES.md. Overall, I think the reviewer adds value, but I would like to make sure its checklist is followed without unnecessarily expanding the misconception list.

**What changed:**

- Kind: modified skill
- Files: tutor/.claude/skills/quiz/SKILL.md
- Why: You were concerned that the loop added misconception ids M7 to M10 without checking them against existing ones, so the quiz skill now lists the workspace's ids first, reuses one whenever the belief is the same, adds a defined id only for a belief none covers, and ends the review record with which ids it reused, which it added and why.

### Round 3

**Run:** bench/runs/_live/20261205-223205-agent-architecture-m30-r1

**My thoughts:**

The new misconception-ID rule appears to have improved how the quiz skill handles misconceptions. The review record now lists the existing IDs, reuses an existing ID when the underlying belief is the same, and explains why each new ID needs a separate definition. I particularly liked the overlap check because it makes the decision to introduce a new misconception more transparent. This run added three new IDs instead of four in Round 2, and it reused M4 for the misconception about the model executing tools.

The quiz benchmark results remained strong, with 1.00 key agreement, no likely ambiguous questions, and no incorrect answer keys. I also think the reviewer has improved the quiz structure. Compared with Round 2, the new version includes more variety in question types, two short-answer decisions, and a mixed-design cost calculation in q6. In particular, q3 now has an equal number of workflow and agent options, so learners cannot simply identify the answer from the distribution of choices.

One issue I would still like to address is assessing learners' reasoning. The reviewer identified that no question explicitly asks learners to explain their reasoning. However, q2 and q3 test reasoning through answer choices that pair a decision with its justification. I think this is a useful way to assess understanding while keeping the short-answer benchmark compatible with exact answer matching.

Another issue is that both review passes returned "revise" again. Some findings in Pass 2 had already been considered in Pass 1, including the absence of a question asking learners to explain their reasoning and the lack of an O4 lesson. I would like the skill to pass the decisions made during the first revision to the reviewer before the second pass. This should help the reviewer focus on genuinely new problems rather than repeatedly flagging issues that were already addressed or intentionally left unchanged.

To summarize, I think the misconception-ID change is useful and the quiz structure has improved. For the next change, I want to keep the independent review process but improve communication between the two passes so that the reviewer can verify previous fixes and concentrate on new problems.

**What changed:**

- Kind: modified skill
- Files: tutor/.claude/skills/quiz/SKILL.md
- Why: You saw pass 2 re-flag findings that pass 1 had already fixed or left on purpose (no reasoning item, no O4 lesson), so the quiz skill now hands the reviewer its pass-1 decisions in pass 2 and asks it to confirm the fixes, not re-report findings left with a reason, and look for new problems.


### Round 4

**Run:**  bench/runs/_live/20261205-224951-agent-architecture-m30-r1, an --only run of quiz

**My thoughts:**
I think the change to the two-pass review loop worked as intended. In the previous run, Pass 2 repeated findings that Pass 1 had already considered, including the missing O4 lesson and the lack of a question asking learners to explain their reasoning. In this run, neither finding was repeated because the reviewer received the decisions made during the first pass. Instead, all the Pass 2 findings were new issues identified in the revised quiz. This makes the second review more useful because it checks whether the fixes worked while also looking for additional problems.

The reviewer also made several useful improvements to the quiz. It corrected the answer distribution, removed clues in the question stems, and improved the distractors. I particularly liked q3 because it gives several agent options with different justifications and asks learners to consider a specific requirement before choosing the best design. Moving the definition question to the end also helps prevent it from giving away answers to earlier questions.

The quiz benchmark remained strong, with 1.00 key agreement, no ambiguous items, and no incorrect answer keys. However, token usage increased from 713.4k to 874.5k, even though the run time was slightly lower. This is a noticeable increase in cost, especially since the reviewer again used both passes and returned "revise".

Overall, I am happy with the improvement to the review loop. Passing the first-pass decisions to the reviewer helped prevent repeated findings without stopping it from identifying new problems. I would keep this change, but continue monitoring token usage to determine whether the quality improvements justify the additional cost.

For the next round, I want to add a grade reviewer that checks feedback against the three criteria: usefulness, sufficient explanation, and personalization. I will use the feedback issues identified in the c1-skills review as the starting point for its checklist, then evaluate the change with the grade-s1 benchmark.


**What changed:**

- Kind: new subagent
- Files: tutor/.claude/agents/grade-reviewer.md, tutor/.claude/skills/grade/SKILL.md
- Why: You asked for a grade reviewer that checks feedback for usefulness, enough explanation and personalization, starting from your c1-skills feedback findings, so a grade reviewer with a fresh context now checks those three criteria (linked misconceptions, a concrete next step, why a mistake is tempting, the length aims, one field analogy) and the grade skill drafts, has it reviewed for at most two passes with the pass-1 decisions handed to pass 2, and records the loop.


### Round 5

**Run:** bench/runs/_live/20261205-225858-agent-architecture-m30-r1, an --only run of grade-s1

**My thoughts:**

I think the grade reviewer worked well. In Pass 1, it identified two specific feedback problems: q6 did not explain why the learner's memory misconception was tempting, and q5 credited the learner with something they had not actually written. The grade skill corrected both issues, and Pass 2 confirmed that the fixes were successful. It also suggested a better next-step exercise for the learner, rather than reusing a calculation they had already seen.

I was particularly pleased that the reviewer returned "done" on Pass 2. This is the first time either the quiz or grade review loop has ended this way. It suggests that passing the first-pass decisions to the second review is helping the reviewer verify corrections and finish when no further problems remain.

The grading benchmark stayed at its best values: 1.00 verdict agreement, 0.00 false-wrong verdicts, and 1.00 misconception detection. No verdicts or misconception IDs were changed by the review loop. All item feedback also met its word-count aim. The summary was 107 words, slightly above the approximate 100-word target, but it remained within the four-sentence limit.

The main trade-off is cost. Token usage increased from 156.0k without a reviewer to 491.8k with one, about 3.2 times as much. The run also took 2.3 minutes instead of 0.8 minutes. I think the improvements justify keeping the reviewer for now, but I want to continue monitoring the cost.

Overall, I would keep the grade reviewer and its two-pass process. For the next round, I want to add a reviewer to the teach skill so that all three skills—quiz, grade, and teach—have an independent review loop.

**What changed:**

- Kind: new subagent
- Files: tutor/.claude/agents/lesson-reviewer.md, tutor/.claude/skills/teach/SKILL.md
- Why: You asked for a reviewer on the teach skill so all three jobs have a loop, so one lesson reviewer with a fresh context now makes four separate reviews (facts checked against sources with web search, including your c1 point that simplified assumptions and safety factors be labelled method-specific; pedagogy; alignment; overall quality), and the teach skill drafts, has it reviewed for at most two passes with the pass-1 decisions handed to pass 2, and records the loop.




## Major review

**Run:** bench/runs/c2-review/TODO

**Live tries:**

TODO

### Lesson

#### Technical correctness and facts

Rating: TODO

TODO

#### Pedagogy

Rating: TODO

TODO

#### Alignment with the learning goal

Rating: TODO

TODO

#### Overall quality

Rating: TODO

TODO

### Quiz

#### Difficulty

Rating: TODO

TODO

#### Coverage of the lesson's core

Rating: TODO

TODO

#### Wording and possible misreadings

Rating: TODO

TODO

#### Writing quality

Rating: TODO

TODO

#### Alignment with the learning goal

Rating: TODO

TODO

### Feedback

#### Useful

Rating: TODO

TODO

#### Explains enough

Rating: TODO

TODO

#### Personalized to how I like things explained

Rating: TODO

TODO

### Compared with the previous step

TODO

### What the next step should fix

TODO
