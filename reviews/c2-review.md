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

**Run:** bench/runs/c2-review/20261205-232836-agent-architecture-m30-r1


**Live tries:**

No separate live tries were recorded for this step. This review is based on the full benchmark run and its generated outputs.

### Lesson

#### Technical correctness and facts

Rating: 4/5

The lesson was factually strong, and the benchmark recorded 1.00 factual accuracy, zero misconceptions, and zero dead links. The independent reviewer still caught several issues that the benchmark did not capture. Most importantly, it found that the prompt-caching cost comparison did not state its assumptions clearly and that the worked example needed consistent token counts. It also caught an incorrect description of the caching cost and statements that needed qualification. These corrections made the technical explanation more reliable. I am giving it 4 rather than 5 because the first draft contained several avoidable technical and explanatory issues, even though the review loop corrected them.

#### Pedagogy

Rating: 4/5

The lesson uses a good progression from the context window to conversation history, long-term memory, and retrieval. It also connects the concepts to the makerspace assistant and uses engineering analogies, which makes the material easier to relate to practical systems. The reviewer improved the teaching by defining terms such as prompt caching and prefix, correcting a practice question whose correct answer was too easy to identify, and adding a formula to a practice exercise. It also corrected the section timings to fit the requested 30 minutes. The lesson is well structured, although some technical sections remain dense.

#### Alignment with the learning goal

Rating: 5/5

The lesson stays focused on O3: context and memory in an agent. It explains where information lives, how it is carried between model calls, what persists between sessions, and how retrieval brings relevant information into the context window. The worked example and practice exercise connect these concepts to the makerspace assistant. The reviewer found no alignment issues in either pass.

#### Overall quality

Rating: 4/5

The final lesson is a useful and technically detailed learning resource. It includes practical examples, engineering analogies, figures, a worked calculation, and opportunities to check understanding. The review loop improved both its technical accuracy and presentation. The benchmark length ratio was 0.95, close to the requested duration. I would keep this lesson, although its technical density means that some learners may need additional explanation.

### Quiz

#### Difficulty

Rating: 4/5

The quiz has a reasonable mix of conceptual questions, practical scenarios, short answers, and a numerical question. It tests whether learners understand who controls the next step in a workflow or agent, rather than relying only on definitions. The hybrid-design question and the cost calculation add useful application. Some questions are still relatively direct, but overall the quiz requires learners to apply the distinction in different situations.

#### Coverage of the lesson's core

Rating: 5/5

The quiz covers the central distinction between workflows and agents, including control flow, model decisions, tool use, and hybrid designs. It also includes a numerical comparison of the cost of two designs. The questions test the main learning objective from different angles rather than repeating the same definition. The reviewer improved coverage by adding a mixed-design question and reducing overlap between items.

#### Wording and possible misreadings

Rating: 4/5

The reviewer caught several issues that could have made questions easier to answer through clues rather than understanding. It improved distractors, removed some wording that gave away answers, and corrected questions that lacked a clear decision criterion. The two-pass process also helped identify new problems after the first revisions. However, both review passes returned "revise", so the quiz did not reach a final "done" verdict. The benchmark nevertheless recorded 1.00 key agreement, zero likely ambiguous questions, and zero incorrect keys.

#### Writing quality

Rating: 4/5

The questions are generally clear and use practical makerspace examples. The reviewer improved the answer options and made the question set more varied. I particularly liked the use of scenarios where learners must decide which part of a system should be controlled by code and which part should be handled by an agent loop. Some stems are still fairly long, but the wording is generally understandable.

#### Alignment with the learning goal

Rating: 5/5

The quiz is aligned with the workflow-versus-agent learning objective. It tests the difference between a model producing information and a model controlling the next step in a process. The hybrid-design question is especially useful because it asks learners to apply the distinction to a system containing both fixed steps and an agent loop.

### Feedback

#### Useful

Rating: 5/5

The feedback identifies what the learner got right and what needs correction. The grade reviewer caught cases where feedback did not explain why a misconception was tempting or credited the learner with something they had not actually written. It also improved the next-step exercise so that it addressed the learner's needs rather than repeating an earlier calculation. These are meaningful improvements to the usefulness of the feedback.

#### Explains enough

Rating: 4/5

The feedback generally explains the correct concept, identifies the misconception, and provides a reason or example. The benchmark remained strong, with 1.00 verdict agreement, 0.00 false-wrong rate, and 1.00 misconception hit rate. The reviewer also improved explanations that were incomplete or unclear. However, the s2 review needed both passes to correct problems introduced during the first revision, and its second pass still returned "revise". This shows that the feedback process can improve substantially but does not always reach a fully satisfactory result within two passes.

#### Personalized to how I like things explained

Rating: 5/5

The feedback uses practical examples and engineering analogies, connects related mistakes, and gives learners a concrete next step. It also follows the preference for explaining why an answer is wrong rather than simply providing the correct answer. The feedback-length guidance helped keep most item explanations concise while preserving the reasoning needed to understand a misconception.

### Compared with the previous step

The main improvement in this step was the addition of independent reviewers to the teach, quiz, and grade skills. The c1-skills benchmark already showed strong scores, but those scores did not reveal every issue in the generated material. The reviewers found problems with technical assumptions in the lesson, question construction in the quiz, and the accuracy and completeness of grading feedback.

The changes improved the quality of the outputs without reducing the benchmark scores. Lesson factual accuracy remained 1.00, quiz key agreement remained 1.00, and grading verdict agreement remained 1.00 with a zero false-wrong rate. The review records also show that the reviewers checked the revisions rather than simply accepting the first changes.

The main trade-off was cost. The full run increased from 2.33M tokens and 9.2 minutes in c1-skills to 5.22M tokens and 18.9 minutes in c2-review. This is approximately 2.2 times the token usage and about twice the runtime. I think the additional cost is justified by the qualitative improvements, but it should continue to be monitored.

The tutor was not changed in this step. Its benchmark score was 0.67, compared with 0.83 in c1-skills, but the difference came from different tutoring questions failing in the two single runs. The two questions that were not met in c2-review missed specific requirements rather than getting the core concepts wrong. These tutor findings should be considered in the final review, not treated as a result of the three review loops.

### What the next step should fix

The next step should focus on the tutor and the overall system rather than adding more review loops. The tutor should follow explicit requests more closely, especially when a learner asks for an everyday analogy, and should finish explanations with a question or short example that checks understanding. When recommending an agent architecture, it should also explain that additional agents should only be introduced when a measured problem justifies the extra complexity.

I would also continue monitoring the review loops' token usage and look for ways to reduce unnecessary review work without losing the quality improvements. In particular, the quiz loop did not reach "done" within two passes, and the s2 grading loop found further problems in its second pass. The next step should examine whether the reviewers are consistently distinguishing essential corrections from optional improvements and whether the two-pass limit is sufficient.

Overall, I would keep the three independent review loops. They caught issues that the benchmark scores alone could not identify and improved the final learning materials and feedback. The main remaining priorities are improving tutor behavior and making the review process more cost-efficient.

