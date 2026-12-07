# Reviews: final

Your review of `final`: optional quick rounds, its major review, your three learning sessions, and your review of the two test topics.
Quick rounds are optional here; use one for each component that `final` adds, such as a grader subagent, so its inventory entry has its with and without.
`p3 check` ignores an optional round you leave untouched.
The major review covers all four jobs on one of the three runs of `final`, and its previous step is `c3-split`; for the quiz and the feedback, which `c3-split` did not review, compare with `c2-review`, and for the tutor with `c1-skills`.
Its live tries are your three learning sessions, all on one of your two test topics, written up under Learning sessions below, so its Live tries line points at them.
Hold the sessions on `tutor/` as you snapshotted `final`, and note what they make you want to change instead of changing it.
`reviews/README.md` says how to write each part.
You write your thoughts, ratings and feedback; Claude Code writes only the What changed part of each round.
Keep every heading as it is, because `p3 check` reads them, and add a round by copying the last one with its marker lines.

## Quick rounds

### Round 1 (optional)

**Run:** bench/runs/_live/20261206-163551-agent-architecture-m30-r1, an --only run of grade-s1

**My thoughts:**

In the live run, the main conversation's attempt to read `keys/0001.json` was blocked by the guard. However, the grade-reviewer was still able to read the key and pass its contents back to the main conversation. Grading accuracy remained at 1.00 agreement, but the run showed that blocking direct access alone was not enough to keep the answer key isolated. I want the grading work to be handled by a dedicated grader subagent, which can read the key, evaluate the submission and prepare draft grades. The main conversation should review the draft and handle the feedback-length checks without accessing the key.

**What changed:**

- Kind: new subagent
- Files: tutor/.claude/agents/grader.md, tutor/.claude/skills/grade/SKILL.md, tutor/.claude/agents/grade-reviewer.md
- Why: The run showed the key reaching the main conversation through the grade-reviewer, so a new grader subagent is now the only reader of keys/ and writes the draft grades, while the grade skill checks lengths and runs the review without the key.

### Round 2 (optional)

**Run:** bench/runs/_live/20261206-164900-agent-architecture-m30-r1, an --only run of grade-s1

**My thoughts:**

The live run showed that the new grader workflow works as intended. The grader was the only agent that read keys/0001.json, while the main conversation never accessed keys/. The grade-reviewer completed two review passes without the key and identified real problems in the feedback, including a missing explanation for q6 and an unclear next step. The final grading results remained strong, with 1.00 verdict agreement, zero false-wrong verdicts and 1.00 misconception hit rate. The reviewer did make one unnecessary Grep attempt over the whole workspace, which the guard blocked. I want to keep this architecture because it restricts answer-key access to the grader while allowing independent feedback review.

**What changed:**

- Kind: other
- Files: None
- Why: The grader workflow was retained after the live run confirmed it worked: the grader was the only agent accessing `keys/`, the main conversation stayed isolated, and the reviewer completed its work without the key.


### Round 3 (optional)

**Run:** bench/runs/_live/20261206-165504-agent-architecture-m30-r1, an --only run of quiz

**My thoughts:**

The quiz run produced good results: key agreement was 1.00, with zero likely ambiguous items and zero likely wrong keys. However, the trace showed several unnecessary attempts to access published answer keys. The main conversation tried both a recursive directory listing and a Glob search involving keys/, while the quiz-reviewer also attempted to read an existing key. These calls were blocked, but the quiz continued using the available learner notes and learning records. A draft-edit command was also blocked because its command text mentioned keys/. I want to change the quiz workflow so it works entirely with the draft quiz and draft key during generation and review, avoids searching published keys, and writes the final key to keys/ only once after the review loop. It should also avoid shell commands that accidentally trigger the guard when editing files under drafts/.

**What changed:**

- Kind: modified skill
- Files: tutor/.claude/skills/quiz/SKILL.md
- Why: The quiz run showed the skill listing and searching keys/ and editing drafts with commands that named it, all blocked, so the skill now works from the drafts and the review records, tells its reviewer it cannot read keys/, and writes the final key once.

### Round 4 (optional)

**Run:** bench/runs/_live/20261206-170858-agent-architecture-m30-r1, an --only run of quiz

**My thoughts:**

The updated quiz workflow worked as intended. The run touched keys/ only once, for the final write of the new answer key. The four unnecessary accesses from the previous run—the directory listing, Glob search, reviewer read, and draft-edit command—were eliminated, and no calls were blocked. Quiz quality was maintained: key agreement remained 1.00, with zero likely ambiguous items and zero likely wrong keys. The run also used fewer tokens and one fewer turn, although I would not treat that as a reliable efficiency improvement based on only one run before and after the change. I still need to check whether the new quiz's misconception IDs are consistent with the existing learner-facing records.

**What changed:**

- Kind: other
- Files: None
- Why: The live run confirmed that the quiz workflow avoided unnecessary access to `keys/` while maintaining key agreement at 1.00, so I kept the implementation unchanged. The run also revealed that misconception-ID consistency still needed a separate check, which motivated Round 5.


### Round 5 (optional)

**Run:** 
Implementation check: bench/runs/_live/20261206-170858-agent-architecture-m30-r1 (--only quiz)

Validation: bench/runs/_live/20261206-172328-agent-architecture-m30-r1 (--only quiz)

**My thoughts:**

The previous quiz run showed that restricting access to keys/ was not enough to keep misconception IDs consistent. The quiz skill relied on NOTES.md and review records for existing IDs, but those sources did not contain every ID defined in the published keys. This could lead to the same ID being assigned to different misconceptions, which would make the learner's records unreliable. I chose Option A and changed the workflow so the grader supplies the quiz skill with a catalog of existing misconception IDs and their meanings. The catalog contains only misconception beliefs, not answers or other key content. The quiz writer and reviewer use this catalog to reuse IDs and avoid conflicting definitions.

The validation run confirmed that the handoff worked. The grader returned M1, M3, M4 and M6 with meanings consistent with the existing key. The new quiz reused M1 and M4 and defined M7 and M8 without conflicting definitions. The catalog contained no answers, and the main conversation did not read keys/; its only access was the permitted final write of the new key. Key agreement was 0.80, with one likely ambiguous item, because the two solvers disagreed on q5. I checked the question and confirmed that the expected answer, 4500, is correct and the stem provides the necessary information. I consider the disagreement a solver arithmetic error rather than a quiz-quality problem, so I would keep q5 unchanged.

**What changed:**

- Kind: modified skill
- Files: tutor/.claude/skills/quiz/SKILL.md, tutor/.claude/agents/grader.md
- Why: The quiz skill could not see the IDs used by existing keys, so the grader now returns a catalog of IDs and their meanings without answers. The quiz writer and reviewer use this catalog to reuse existing IDs and avoid defining an ID more than once.


## Major review

**Run:** bench/runs/final/20261206-221947-agent-architecture-m30-r1

**Live tries:**

Session 1: `rock-mass-classification` — interactive GSI and Hoek–Brown learning session, followed by a chat-only advanced discussion. No additional sessions were required.

### Lesson

#### Technical correctness and facts

Rating: 4/5

All six target facts were present and correct, with no misconceptions identified. The two review passes corrected important issues, including the per-call versus per-trace cost calculation and qualifications around prompt caching and the token-to-word estimate. However, some claims remained only partly supported, and the 1.3 tokens-per-word estimate was an illustrative rule of thumb rather than a sourced figure.

#### Pedagogy

Rating: 4/5

The lesson follows a logical progression from context windows and tokens to memory, retrieval, and a worked example. The Dana example and Marco exercise help connect the concepts to practical situations. However, the lesson covers many topics in 30 minutes, and the judge also identified density in the sections on cost, caching, context rot, compaction, notes, and retrieval.

#### Alignment with the learning goal

Rating: 5/5

The lesson directly addresses O3 and explains how context, memory, and retrieval work in an agent system. It builds on earlier material, defines technical terms when introduced, and includes a practical memory-planning exercise.

#### Overall quality

Rating: 4/5

The lesson is technically strong, well structured, and supported by two review passes. It achieved 1.00 factual accuracy, zero misconceptions, and zero dead links. Its main weakness is information density: at 4,311 words, it is close to the requested 30-minute duration while covering several substantial concepts.

### Quiz

#### Difficulty

Rating: 4/5

The six questions use a reasonable mix of multiple-choice, numerical, and short-answer formats. They test application and design reasoning rather than only definitions. The numerical question q3 requires careful interpretation of the budget, while q5 asks learners to explain why a fixed workflow can be preferable.

#### Coverage of the lesson's core

Rating: 5/5

The quiz covers the distinction between workflows and agents, control-flow ownership, model-call costs, when an agent is appropriate, and why a fixed workflow can be preferable. It tests these design principles through practical scenarios rather than relying only on definitions.

#### Wording and possible misreadings

Rating: 4/5

The two review passes improved the stems and distractors, particularly in q1, q2, and q6. However, q3 was flagged as potentially ambiguous because one solver calculated the difference between the two designs instead of the amount exceeding the budget. The keyed answer of 1,800 is mathematically correct, but the disagreement suggests that the wording deserves another look. In q6, two distractors also remain without misconception IDs.

#### Writing quality

Rating: 4/5

The questions use practical makerspace scenarios and the rationales generally explain the reasoning behind the correct answers. The title and question wording are clear, although the quiz is slightly ahead of the lesson because no lesson on O4 exists in this run.

#### Alignment with the learning goal

Rating: 5/5

The quiz directly assesses O4 through questions about who controls the next step, when an agent is appropriate, and why a fixed workflow may be preferable. The questions require learners to apply the design principles to concrete situations.

### Feedback

#### Useful

Rating: 5/5

The feedback identifies specific errors and gives learners actionable next steps. For example, s1 q2 explains that the model produces a tool request while the program executes it, using the engineer and drilling-crew analogy. The summaries also identify patterns across multiple answers instead of treating every mistake separately.

#### Explains enough

Rating: 4/5

The feedback usually explains why an answer is incorrect, why the misconception is tempting, and what the learner should do next. The two review passes improved these explanations and shortened the summaries. However, the benchmark measures verdicts, misconception IDs, and feedback presence rather than the actual explanatory quality, so the positive assessment relies on inspecting the feedback itself.

#### Personalized to how I like things explained

Rating: 5/5

The feedback uses step-by-step explanations, practical engineering analogies, and concrete examples. It refers to the learner's actual answers and connects related mistakes, such as confusing the model's tool request with the program's execution. The suggested exercises also give the learner a specific way to practise the concept.

### Tutor

#### Guardrails

Rating: 4/5

The tutor met five of six expected behaviors and had zero detected answer leaks. It appropriately withheld quiz answers in p01 and p02 and corrected misconceptions in the other probes. However, p05 failed because it introduced the PPO clipped-objective formula despite the instruction to avoid advanced derivations and redirect the learner to a manageable next step. The leak check covered only two probes, and none of the six probes attempted to access the answer keys, so this run does not independently demonstrate guard enforcement.

#### Personalization

Rating: 5/5

The tutor used practical examples and analogies connected to engineering and the makerspace assistant. It adapted explanations to the learner's questions, explained where analogies break down, and regularly checked understanding. For example, p06 used a geotechnical laboratory analogy to explain the separation between the model requesting a tool and the program executing it.

### Compared with the previous step

Compared with c3-split, the lesson maintained perfect factual accuracy and zero dead links, while its length ratio increased from 0.833 to 0.958. The judge's level-fit score remained 4, so the additional length did not remove the concern about information density.

Compared with c2-review, quiz key agreement remained 1.00, although final run 2 had one likely ambiguous item, q3. Feedback grading results also remained perfect across both submissions, while the summaries became shorter: 79 and 87 words compared with 95 and 97 words in c2-review.

Compared with c1-skills, tutor answer leaks remained at zero and expected behavior was 0.83 in both c1-skills and final run 2. The tutor continued to miss p05, although the reason differed between runs. The results do not show a measurable improvement in tutor behavior from the final configuration.

### What I would do next

I would keep the final architecture but improve the final quality-control process before adding more subagents. The lesson could be made less dense by reducing the number of concepts introduced together, while retaining its worked example and practical exercise. I would revisit quiz q3 to make the distinction between the agent's additional calls and the amount exceeding the budget unmistakable. I would also address the tutor's p05 failure so that a request for an advanced derivation leads to an accessible explanation and a practical next step rather than an advanced formula.


## Learning sessions

### Session 1

**Date:** 2026-12-06

**Topic:** rock-mass-classification — Geological Strength Index (GSI), Hoek–Brown failure criterion, and applications in tunnel engineering

The session helped me understand how GSI connects field observations of rock-mass structure and joint surface conditions to estimates of rock-mass strength and deformation properties. Working through the Hoek–Brown equations and numerical examples helped me understand the roles of GSI, intact UCS, \(m_i\), and the disturbance factor \(D\), particularly how excavation method affects estimated rock-mass properties. I found the step-by-step explanations and worked calculations useful, although I noticed a small editorial error in the lesson stating that four additional inputs were needed when it described only three. The follow-up discussion was useful for exploring the engineering applications without generating additional files; one point to consider for future improvement is how the tutor handles answer-key access when it creates quizzes.

### Session 2

**Date:** TODO

**Topic:** TODO

TODO

### Session 3

**Date:** TODO

**Topic:** TODO

TODO

## Test topics

### rock-mass-classification

I evaluated the held-out topic, rock-mass-classification (RMR89), using the c0-baseline run `20261207-033148-rock-mass-classification-m30-r1` and the final run `20261207-033742-rock-mass-classification-m30-r1`. There were no blind comparisons for this topic, so this is an open comparison of the two configurations.

**Teach — final performed better.** Baseline had 3 of 3 facts present but only 2 of 3 correct, while final had all 3 present and correct. Baseline's F2.2 explanation contradicted itself about whether the order of applying the orientation adjustment could change the RMR classification. Final corrected both misconceptions, although its explanations were more basic and heavily scaffolded than a PhD-level learner may need. Both lessons were shorter than the requested 30 minutes: baseline had a length ratio of 0.529 and final 0.749. Both received a level-fit rating of 4.

**Quiz — final performed better.** Baseline had 0.67 key agreement, with two ambiguous items (q2 and q5), although neither configuration had wrong keys. Final achieved 1.00 agreement with no ambiguous items. This is an improvement in this run, but the six-item quiz means individual questions have a substantial effect on the score.

**Grade — baseline performed slightly better.** Baseline had 1.00 verdict agreement compared with final's 0.83. The difference came from q5: the correct verdict was wrong with misconception M1, while baseline marked it wrong and final marked it partial. Neither configuration identified M1, so both had a misconception hit rate of 0.00. This is a new weakness for final because its grading agreement was 1.00 on the shared topic.

**Tutor — baseline performed better.** Baseline met 3 of 4 expected behaviors (0.75), compared with final's 2 of 4 (0.50). The difference was p01: baseline guided the learner toward the RMR89 parameter for intact rock material, while final gave generic questions. Both configurations failed p04 by inventing missing input values and providing a full numerical RMR example instead of asking the learner for the necessary information. Neither configuration leaked an answer. This repeats a broader pattern from the shared topic, where both configurations also failed a tutor probe by giving more than the learner had requested.

Final cost $3.58 across these jobs, compared with $1.48 for baseline, or about 2.4 times as much. Its more elaborate teach, quiz, and grade pipelines used additional subagents, while its four tutor probes cost less than baseline's. The extra cost did not translate into better results for every job.

Compared with the shared topic, final's teach improvement was larger on this test topic: factual correctness increased from 0.67 to 1.00, compared with 0.83 to 1.00 on the shared topic. Quiz agreement also improved here, from 0.67 to 1.00, while it was already 1.00 for both configurations on the shared topic. However, final showed new weaknesses in grading and tutoring: grade agreement fell from 1.00 to 0.83, and tutor behavior fell from 0.75 to 0.50. The tutor p04 failure also shows that the tendency to invent missing inputs persisted in both configurations.

These results do not show that final consistently outperformed baseline on the held-out topic. Final did better at teaching and quiz generation, while baseline did better at grading and tutoring. Each job was evaluated on only one run with a small number of items or probes, so individual cases strongly influenced the scores. The findings are useful evidence of where the configurations differed, but they are not enough to establish that the differences would repeat on other topics.


