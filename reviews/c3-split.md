# Reviews: c3-split

Your quick rounds while you split up the teach job, and then the major review of `c3-split`.
Add one subagent of the teach pipeline per round, so the run before it shows the lesson without it and the run after it shows the lesson with it.
The major review covers the lesson only, and its previous step is `c2-review`.
`reviews/README.md` says how to write each part.
You write your thoughts, ratings and feedback; Claude Code writes only the What changed part of each round.
Keep every heading as it is, because `p3 check` reads them, and add a round by copying the last one with its marker lines.

## Quick rounds

### Round 1

**Run:**  bench/runs/_live/20261206-002155-agent-architecture-m30-r1

**My thoughts:**

The lesson provides a good introduction to context and memory in an agent. I particularly liked the way it builds from the context window to what is retained between calls, what is stored between sessions, and how retrieval helps find information in large manuals. The makerspace examples and engineering analogies make the concepts easier to understand, and the worked example explains the token calculations clearly by showing each model call separately.

One strength is that the lesson explains not only what each technique does but also why it matters. For example, it distinguishes prompt caching from reducing context size and explains why retrieving a few relevant manual sections can be better than loading an entire manual. The practice questions and design task also give learners opportunities to apply the concepts.

There are still areas that could be improved. The lesson introduces several topics, including context rot, compaction, and sub-agents, which may be more detail than learners need for this objective. Some of these topics could be explained more briefly or moved to a later lesson. I would also like to see more practical exercises where learners decide what information should remain in the context window, what should be retrieved, and what should be saved between sessions.

For the next round, I want to examine how the teach pipeline can be divided into smaller tasks handled by separate sub-agents. The aim is to improve the lesson's technical accuracy and teaching quality without simply increasing the number of review steps or the token cost.

**What changed:**

- Kind: new subagent
- Files: tutor/.claude/agents/lesson-planner.md, tutor/.claude/skills/teach/SKILL.md
- Why: You found the lesson held more than the objective needs (context rot, compaction, sub-agents) and wanted more decision practice, so a planner subagent now chooses about one core idea per 6 to 7 minutes, lists everything else under "Left out", sets a word budget per section and plans at least one decision task, and the teach skill writes the draft from that plan, with no new reviewer step.

### Round 2

**Run:** bench/runs/_live/20261206-045108-agent-architecture-m30-r1, an --only run of teach.

**My thoughts:**

I think the lesson-planner made a useful improvement to the teach pipeline. The revised lesson has a clearer structure, moving from the context window and information retained between steps to memory between sessions and retrieval. I particularly liked that sub-agents and prompt caching were moved to the topics left for later lessons, keeping the focus on the O3 objective.

The capstone is also an improvement. Instead of only asking learners to recall definitions, it asks them to decide where six different pieces of information belong: in the context, in saved notes, or in retrieval. This directly tests the main learning objective and gives learners a practical design task.

The benchmark results remained clean, with 1.00 factual accuracy, zero misconceptions, and zero dead links. Token usage decreased from 2.78M to 2.67M, while runtime changed from 7.7 to 7.5 minutes. The planner therefore did not increase the measured cost in this run, although one comparison is not enough to conclude that it makes the pipeline cheaper.

One concern is the length ratio, which decreased from 0.85 to 0.79. The lesson is still requested as a 30-minute lesson, so I would like to understand whether the reduced length leaves enough time for learners to work through the examples and exercises. I also noticed that the two reviewer passes still returned "revise", although the skill corrected their findings without a third pass.

I would keep the planner because it improved the lesson's focus and practical application without increasing measured runtime or token usage. For the next round, I would like to separate another part of the teach pipeline and evaluate whether it adds value without duplicating the planner's work.

For the next round, I would like to add a writer sub-agent that develops the lesson text from the planner's plan. The reviewer findings about inconsistent capstone hints and solutions, ambiguous terminology, and incorrect section timings suggest that the lesson needs a more focused drafting stage. I want to test whether separating lesson planning from writing improves the consistency and quality of the final lesson without adding unnecessary review steps.

**What changed:**

- Kind: new subagent
- Files: tutor/.claude/agents/lesson-writer.md, tutor/.claude/skills/teach/SKILL.md
- Why: You asked for a writer that drafts the lesson from the planner's plan because the reviewers kept finding capstone hints that contradicted their solutions, a word used for two things and section times that did not add up, so a writer subagent now writes the draft to the plan's budgets, writes each solution before its hints, keeps one word for one thing and states the minutes in each heading, and the teach skill starts it and sends its draft to the same two review passes.

### Round 3

**Run:**  bench/runs/_live/20261206-050740-agent-architecture-m30-r1, an --only run of teach

**My thoughts:**

The writer helped improve the lesson, particularly its structure, length, and consistency. The length ratio increased from 0.79 with the planner alone to 0.85 with the planner and writer, and the section timings now add up to the requested 30 minutes. The lesson also follows the planner's objective well, moving from the context window to information retained between steps, memory between sessions, and retrieval. The decision practice at the end gives learners a chance to apply these ideas to a practical makerspace assistant.

The writer also appears to have improved the drafting process without adding another review pass. It writes the lesson from the planner's plan, checks calculations and terminology, and prepares the draft for the existing reviewers. The benchmark remained clean, with factual accuracy at 1.00, zero misconceptions, and zero dead links. Token usage decreased from 2.67M to 2.12M, although runtime increased from 7.5 to 10.6 minutes. Since these are individual runs, I would not conclude that the writer reduces cost based on this comparison alone.

However, the reviewer findings show that some of the problems the writer was intended to prevent remain. Pass 1 still found an unscaffolded task and a decision rule that contradicted one of its items. Pass 2 also found that the rule gave away an answer. These issues were corrected, but they suggest that the writer's checks do not yet reliably catch inconsistencies between instructions, hints, and practice questions before review.

I would keep the writer because the lesson is better structured and closer to its intended length, and the pipeline did not require an additional review pass. For the next round, I would like to examine whether another specialized role can improve the lesson in an area that the planner and writer do not already cover.
For the next round, I would like to add a references-finder sub-agent that checks the lesson's factual claims, source attributions, and links against primary sources. Technical and source-related findings appeared in both review passes in this run and in earlier runs, suggesting that source verification deserves a separate stage rather than relying only on the writer and lesson reviewers.

**What changed:**

- Kind: new subagent
- Files: tutor/.claude/agents/references-finder.md, tutor/.claude/agents/lesson-writer.md, tutor/.claude/skills/teach/SKILL.md
- Why: You found that technical and source findings appeared in both review passes, so a references-finder subagent now runs after the planner, reads and checks a source for every claim the plan needs and records each number's conditions in a claims file, the writer takes its facts and links from that file, and the teach skill starts it as a new step, with no extra review pass.


### Round 4

**Run:** bench/runs/_live/20261206-052509-agent-architecture-m30-r1, an --only run of teach

**My thoughts:**

The references finder helped identify weakly supported claims and verify sources before the lesson was written. It checked 39 claims, found 35 supported and 3 partly supported, and reported no failed links. It also fetched 17 pages. The number of factual findings in the lesson review decreased from 5 across both passes in the planner-and-writer run to 3 in this run. This suggests that checking sources before drafting can improve the lesson's technical reliability.

However, identifying a problem in the claims file does not guarantee that the writer will address it. The finder flagged the missing caching caveat and the weakly supported token-to-word ratio, but the first reviewer still found both problems in the draft. This suggests that the handoff between the references finder and writer needs improvement. The writer should explicitly check the conditions and qualifications recorded in the claims file before using a claim.

There was also a disagreement about window sizes. The planner and finder recommended leaving exact sizes out because they change over time, while the reviewer requested them. I would not automatically treat this as a missing fact. The lesson should explain that window sizes vary by model and direct learners to current documentation rather than encourage memorisation of a particular number.

The benchmark remained clean, with factual accuracy at 1.00, zero misconceptions, and zero dead links. The lesson length ratio increased from 0.85 to 0.90, and runtime was almost unchanged at 10.4 minutes compared with 10.6 minutes. Token usage increased from 2.12M to 3.10M, approximately 46%. Since this is a single-run comparison, I cannot attribute the entire increase to the references finder.

The run completed successfully in about 10.4 minutes, with all five subagent executions running as intended and both reviewer passes completing. There was one Bash permission denial, but it did not prevent the lesson from being written or reviewed.

I would keep the references finder because it improves source discovery and helps identify unsupported claims before drafting. However, the handoff between the finder and writer needs improvement, particularly to ensure that qualifications and source limitations are reflected in the lesson. I would not add another sub-agent at this stage. I am satisfied with the current three-role pipeline and would freeze it for the major review.

**What changed:**

- Kind: other
- Files: tutor/.claude/agents/lesson-writer.md
- Why: You found that the claims file flagged the missing caching caveat and the weakly supported token ratio and the writer still left both in, so the writer now lists every hedge, condition and unsupported item from the claims file before it writes, puts each beside its claim, says in one sentence that a figure left out because it changes (a window size, a price) varies and where to look it up, and re-checks the draft against its list before reporting where each qualification appears.


## Major review

**Run:** bench/runs/c3-split/20261206-054449-agent-architecture-m30-r1

**Live tries:**

TODO

### Lesson

#### Technical correctness and facts

Rating: 4/5

The lesson explains the context window, token costs, context rot, clearing, compaction, retrieval, and persistent notes accurately. It distinguishes sourced information from illustrative assumptions and its own rules of thumb. The examples and calculations are generally consistent. A few explanations are simplified, particularly the statement that the model keeps nothing between calls, but these simplifications are reasonable for an introductory lesson.

#### Pedagogy

Rating: 4/5

The lesson follows a logical progression, starting with recall and introducing the context window, information between calls, retrieval, and notes before combining them in a worked example. The makerspace and tunnelling analogies, worked calculations, and decision exercises make the material practical. However, some practice tasks are over-scaffolded. In the final "Finish the plan" exercise, items A and B are already worked through, yet their answers are repeated in the solution. This adds unnecessary text without providing further practice.

#### Alignment with the learning goal

Rating: 5/5

The lesson stays focused on Objective O3 and repeatedly asks learners to decide whether information belongs in the current context, should be retrieved when needed, or should be saved as a note. The worked example and final practice exercise directly assess this decision-making objective. Topics such as sub-agents and prompt caching are kept for later lessons rather than distracting from the current objective.

#### Overall quality

Rating: 4/5

The final lesson is well structured, practical, and focused on the intended learning outcome. Separating planning, source verification, writing, and review produced a coherent lesson with clean factual benchmark results. However, the final artifact still contains a known editing issue: items A and B in the "Finish the plan" exercise are marked as already completed, but their answers are repeated in the solution. This shows that identifying an issue during review does not guarantee that the correction reaches the final lesson. The final review process should verify the actual lesson after edits are applied.

### Compared with the previous step

Compared with c2-review, the c3-split lesson pipeline used 2.69M tokens instead of 2.32M, an increase of approximately 16%, and took 10.2 minutes instead of 7.8 minutes. It used five subagents rather than four, separating planning, source verification, and writing while retaining two reviewer passes. Factual accuracy remained at 1.00, with zero misconceptions and zero dead links. The length ratio decreased from 0.95 to 0.83, meaning the final lesson was shorter relative to the requested 30-minute duration.

The full benchmark run used fewer tokens than c2-review (4.54M compared with 5.22M), but the quiz and grading costs also changed substantially even though those skills were not modified. I would therefore avoid attributing the reduction in total-run cost to the teach pipeline alone. The main benefit of c3-split is the clearer separation of responsibilities and the additional source-verification stage, rather than a demonstrated reduction in cost.

### What the next step should fix

The next improvement should focus on the final quality-control handoff. The second reviewer identified that items A and B should be removed from the final exercise, but the correction did not reach the final lesson. A final artifact check should compare required reviewer changes against the actual HTML after editing, rather than relying only on the reviewer's report. This would address a concrete weakness without adding another sub-agent.



## Major review

**Run:** bench/runs/c3-split/20261206-054449-agent-architecture-m30-r1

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

### Compared with the previous step

TODO

### What the next step should fix

TODO
