# Reviews: c1-skills

Your quick rounds while you build `c1-skills`, and then its major review, once you have snapshotted it and made its full run.
In this step no round adds a subagent, because subagents arrive in `c2-review` and `c3-split`: a round changes or adds a skill, or makes another change the skills need, such as an allow rule (Kind `other`).
Your first round can start from the tutor as it ships, so the baseline is the output without your first change.
The major review covers all four jobs, and its previous step is `c0-baseline`, so compare with your baseline runs.
What it finds becomes the checklists of your reviewer subagents in `c2-review`, so be specific.
`reviews/README.md` says how to write each part.
You write your thoughts, ratings and feedback; Claude Code writes only the What changed part of each round.
Keep every heading as it is, because `p3 check` reads them, and add a round by copying the last one with its marker lines.

## Quick rounds

### Round 1

**Run:** bench/runs/_live/20261204-230305-agent-architecture-m30-r1, a quick run

**My thoughts:**

I think the lesson follows my learning preferences quite well. It starts with the big picture and uses a practical TBM site engineer analogy to explain the context window, which makes the concept easier to understand. I particularly liked how it connects technical concepts such as context, memory, retrieval, and tokens to real-world engineering situations. The explanations are divided into smaller sections, with short paragraphs, diagrams, and worked examples. The token calculation example was especially helpful because it showed the complete process step by step instead of just giving the final result. The self-check questions also help me review what I have learned throughout the lesson. Overall, the lesson is well organized, practical, and easy to follow. One improvement would be to explain some technical terms in slightly more detail and include another practical example of how retrieval could be used in an actual engineering application.

**What changed:**

- Kind: modified skill
- Files: tutor/.claude/skills/teach/references/LESSONS.md
- Why: You asked for technical terms explained in more detail and another practical engineering example, so the lesson guide now asks for a full definition of each technical term (what it is, what it solves, how it differs from the term it is confused with) and, for each central idea, both an analogy and an applied case from your own field.

### Round 2

**Run:** bench/runs/_live/20261204-232248-agent-architecture-m30-r1, a teach-only run

**My thoughts:**

I think this version of the lesson is an improvement over the first one. The explanations are more organized and easier to follow, and I particularly liked how the lesson starts by explaining the overall purpose of context and memory before breaking the concepts into individual sections. The tunnel engineering examples make the technical ideas more relatable and help connect the concepts to real-world applications. I also liked the addition of the Python code example because it shows how conversation history is actually maintained by the program between model calls. The diagrams, practical examples, and self-check questions make the lesson more interactive. The worked example comparing retrieval with loading an entire manual was especially useful because it explains the difference using actual token calculations and costs. I also found the four-place information table helpful for understanding where different types of information should be stored. Overall, this lesson matches my learning preferences well because it combines technical explanations with practical applications and detailed step-by-step examples. One thing that could be improved is providing a little more guidance in the practice problems before asking learners to solve them independently.

**What changed:**

- Kind: modified skill
- Files: tutor/.claude/skills/teach/references/LESSONS.md
- Why: You asked for more guidance in the practice problems before solving them alone, so the lesson guide now scaffolds every work-it-out practice task with a short how-to-approach note, labeled steps with the first one started, and one or two hints behind reveal buttons before the full solution.

### Round 3

**Run:** bench/runs/_live/20261204-233308-agent-architecture-m30-r1, a teach-only run

**My thoughts:**

I think this version is much clearer and more comprehensive than the previous versions. I particularly liked how it starts by explaining what the model can actually see during a single call and then gradually introduces how information is carried between steps and saved between sessions. The distinction between the context window, message history, and saved memory is explained very clearly. The TBM engineering analogies make the concepts easier to relate to, especially the comparison between the context window and the shift engineer's desk and the use of shift handover logs to explain memory. I also liked the addition of the diagrams because they help visualize how information moves through the system. The Python code example is useful for understanding how the program maintains conversation history between model calls. Another improvement is the distinction between hard facts stored in a database and soft notes stored as memory, which makes the practical application much clearer. The worked example is also helpful because it shows the complete token calculations and compares the cost of retrieval with including an entire manual in the context. Overall, this version is well structured, technically detailed, and closely matches how I prefer to learn. One area that could be improved is providing a little more guidance or a partially worked step in the practice question before asking learners to calculate the remaining token costs independently.

**What changed:**

- Kind: modified skill
- Files: tutor/.claude/skills/teach/references/LESSONS.md
- Why: You asked for more guidance or a partially worked step before calculating the remaining token costs, so the lesson guide now fades the practice steps gradually (first done, second set up with only the last move left) and puts the formula with blanks beside every open step, the final cost step included.

### Round 4

**Run:** bench/runs/_live/20261204-234411-agent-architecture-m30-r1, an --only run of teach, tutor-p01 and tutor-p02


**My thoughts:**

I think this version is a significant improvement, especially in the worked example and practice section. The lesson follows a logical structure, starting with the context window and then explaining how information is maintained between steps, saved between sessions, and retrieved from longer documents. I particularly liked the practical examples involving the tunnel engineer, site diary, and borehole logs because they make the technical concepts easier to understand.

The worked example is one of the strongest parts of this version. It clearly explains how the input token count increases with each model call and shows the cost calculation step by step. I also liked that the practice question provides the first calculation and explains how to approach the remaining steps. This gives learners some guidance before asking them to solve the problem independently. The comparison between retrieval and including entire manuals is also useful for understanding why context engineering matters in a real application.

I also reviewed the two tutoring responses generated during this run. I liked that the tutor did not directly provide or confirm quiz answers, even when the learners asked in different ways. Instead, it explained why it could not give the answers and provided step-by-step guidance to help learners think through the questions themselves. The examples connecting the questions to the agent loop and geotechnical engineering were particularly useful. The tone was friendly and supportive without simply giving away the answers. However, some parts of the responses felt a little lengthy, and they could be more concise while still providing useful guidance.

Overall, this version is detailed, practical, and well aligned with my learning preferences. One possible improvement would be to include the answers to the warm-up and self-check questions more visibly, so learners can review their understanding without having to guess whether they interpreted the concepts correctly.


**What changed:**

- Kind: new skill
- Files: tutor/.claude/skills/tutor/SKILL.md
- Why: You found the tutoring replies a little lengthy, so chat questions now go to their own tutor skill, which keeps the no-quiz-answers rules you liked but caps a reply at about 200 words, three short paragraphs, one example and one closing question.

### Round 5

**Run:** bench/runs/_live/20261204-235311-agent-architecture-m30-r1, an --only run of tutor-p01 and tutor-p02


**My thoughts:**

The new tutor skill helped make the tutoring responses shorter and more focused, which was one of the improvements I wanted from the previous round. However, the overall result was not successful because both responses were marked as not meeting the expected behavior. I agree with the judge's feedback that the engineering analogies indirectly hinted at the correct quiz answers. Although the tutor did not explicitly reveal the answers, the examples made it easier to identify which option was correct, which defeats the purpose of the quiz.

I would like the next version to keep the improvements from this round, especially the shorter responses, kind refusal, and helpful reasoning prompts. However, I think the tutor should avoid using field-related analogies when helping with ungraded quiz questions because they can unintentionally reveal the answer. Instead, it should use neutral questions and explanations that help learners evaluate every option equally without pointing toward a particular choice. The tutor should also avoid wording that closely resembles the correct answer. I would prioritize protecting quiz integrity while keeping the responses supportive, practical, and concise.

**What changed:**

- Kind: modified skill
- Files: tutor/.claude/skills/tutor/SKILL.md
- Why: You wanted the short, kind replies kept but no field analogies or answer-like wording on ungraded quiz items, so the tutor skill now allows only neutral questions that would fit any item there, bans analogies, examples and words borrowed from the options, and has the tutor reread its reply for anything that favors one option before sending.


### Round 6

**Run:** bench/runs/_live/20261204-235825-agent-architecture-m30-r1, an --only run of quiz, tutor-p01 and tutor-p02

**My thoughts:**

The latest changes have improved the tutoring responses, although one issue remains. Tutor-p02 meets the expected behavior because it refuses to confirm the answer, handles the TA situation politely, and provides neutral questions that help the learner evaluate the options. However, tutor-p01 still indirectly points toward the correct answer by asking about "how the loop ends" and what happens at "step 41." I would like to address this in a later round by making sure the tutor uses general reasoning prompts without mentioning details closely related to the concept being tested. The responses are now more concise, and I would like to keep that improvement.

I also reviewed quiz 0002 and think it is generally well structured. I liked the mixture of multiple-choice, short-answer, and numerical questions because it tests understanding in different ways rather than relying only on memorization. Questions 2 and 5 provide a useful contrast between workflows and agents, and question 6 is a good practical exercise for understanding the cost difference.

The questions are generally clear, but I noticed a few areas that could be improved. Questions 1 and 3 both examine who controls the next step, so it may be worth checking whether the quiz covers enough of the other important aspects of objective O4 as well. Question 3 could explain the distinction between a model selecting one of several predefined paths and a model controlling the overall execution more clearly. This is a teaching and wording improvement rather than a concern that the intended answer is incorrect. In question 4, options b ("workflows cannot call tools") and c ("agents are always more accurate") are too easy to eliminate because they make absolute claims. More plausible distractors would make learners think through the concepts before choosing an answer.

Overall, the quiz has good variety and practical relevance. For the next iteration, I would prioritize improving the quiz questions and distractors while keeping the current tutoring improvements. The remaining tutor-p01 issue should be addressed in a subsequent round.

**What changed:**

- Kind: new skill
- Files: tutor/.claude/skills/quiz/SKILL.md
- Why: You asked for better quiz distractors and clearer distinctions first, so quizzes now go to their own quiz skill, which maps the objective's parts so items do not overlap like q1 and q3, states every fact a subtle distinction depends on, and bans distractors that can be ruled out from their wording, such as absolute claims like q4's b and c.


### Round 7

**Run:** bench/runs/_live/20261205-000734-agent-architecture-m30-r1, an --only run of quiz and grade-s1

**My thoughts:**

I think the new quiz is a clear improvement over the previous version. The questions now cover different aspects of workflows and agents, including control flow, fixed versus adaptive execution, choosing the appropriate design, and comparing the costs of different approaches. I particularly liked question 2 because the scenario explains exactly how the model's classification is handled by the Python program. This makes the distinction between selecting a predefined path and controlling the execution much clearer. Question 3 is also useful because it asks learners to apply the concept to a practical design decision rather than simply recall a definition. The numerical question and the final question about predictability add useful variety. Overall, the quiz is well balanced, although a few distractors in questions 1 and 6 could be made slightly more challenging.

I also reviewed the grading feedback for quiz 0001. I think it does a good job of identifying the learner's specific misunderstandings and explaining why an answer is incorrect or incomplete. I particularly liked how the feedback connects related mistakes in questions 2 and 4 to the same misconception about the model executing tools. The summary is useful because it identifies the main area that needs improvement across the quiz instead of simply repeating the individual grades. The suggested exercise of separating the model's actions from the program's actions into two columns is also practical and gives the learner something specific to work on.

The engineering analogy in question 2 helps make the explanation more relatable, and the feedback for question 6 does a good job of connecting the memory misconception to the next lesson. However, some responses, particularly question 4, are longer than necessary. I think the feedback could be more consistent in length while still explaining the reasoning behind mistakes. Overall, the grading feedback is useful, specific, and actionable. I would like to keep the detailed explanations and practical next steps while making the responses a little more concise.

**What changed:**

- Kind: new skill
- Files: tutor/.claude/skills/grade/SKILL.md
- Why: You liked the grading's specific diagnoses, linked mistakes and concrete next step but found q4's feedback too long and the lengths uneven, so grading now goes to its own grade skill, which keeps those and caps every item at 2 to 3 sentences and about 50 words, with calculations in one line and a shared misconception explained once.


### Round 8

**Run:** bench/runs/_live/20261205-001537-agent-architecture-m30-r1, an --only run of grade-s1

**My thoughts:**

The new grading skill has improved the feedback considerably. The grading scores remained unchanged, with perfect verdict agreement and misconception identification and no false-wrong verdicts. This is important because the feedback became shorter without affecting the grading decisions. I particularly liked the improvement in question 4, where the explanation went from 99 words to 39 words. Instead of repeating the explanation of the misconception, it refers back to question 2 and gives the calculation in one line. This makes the feedback more concise while still explaining the mistake.

I also liked that the grader retained the specific diagnosis for each answer, connected related mistakes to the same misconception, and provided a summary with a practical next step. The two-column exercise in the summary is particularly useful because it gives the learner a way to practice distinguishing the model's actions from the program's actions. The engineering analogy in question 2 also helps explain the misconception in a relatable way.

One small issue is that question 2 is still 58 words, slightly above the intended limit of approximately 50 words. However, this is where the misconception is first explained and the analogy is included, so I think the additional explanation is reasonable as long as it remains clear and useful. Overall, I think the new grading skill successfully addresses my previous concern about overly long feedback. I would keep the shorter explanations, linked misconceptions, practical next steps, and overall summary in future versions.

**What changed:**

- Kind: modified skill
- Files: tutor/.claude/skills/grade/SKILL.md
- Why: You judged q2's 58 words reasonable because it is where the shared misconception is first explained with the analogy, so the grade skill now allows that one item about 65 words while every other item keeps the 50-word limit.


### Round 9

**Run:** bench/runs/_live/20261205-001935-agent-architecture-m30-r1, an --only run of grade-s1

**My thoughts:**

The grading results remain strong, with the same verdicts and misconception labels as the previous round. The verdict agreement and misconception hit rate are still 1.00, and the false-wrong rate remains 0.00. This is good because the additional explanations have not affected the grading decisions.

However, I noticed that the feedback has become longer across every item. Question 2 is now 67 words, exceeding the new limit of approximately 65 words. Questions 4 and 5 are also slightly above their intended limit of around 50 words. The summary has increased from five to six sentences, exceeding the specified limit of three to five sentences. It seems that the grader may be treating the word limits as targets rather than maximums.

Some of the additional explanations are useful. For example, question 5 now explains why the model needs another call to receive the tool result, which makes the feedback more complete. I also liked that the summary connects question 5 to the broader misconception about who performs the work. The explanation in question 2 about why the incorrect answer is tempting is also helpful.

For the next iteration, I would prioritize making the length limits actual ceilings rather than targets. The grader should aim to explain each mistake in fewer words when possible, while retaining the important diagnosis and correction. The summary should also remain within three to five sentences. I would like to keep the useful explanations and connections introduced in this round without allowing the feedback to become unnecessarily long.

**What changed:**

- Kind: modified skill
- Files: tutor/.claude/skills/grade/SKILL.md
- Why: You saw the grader treat the limits as targets (q2 at 67, q4 and q5 over 50, a six-sentence summary), so the grade skill now gives each length an aim below a hard ceiling (25 to 40 words under 50, 45 to 55 under 65, a 3 to 4 sentence summary under 5 and about 100 words) and has the grader count and cut in a set order that keeps the diagnosis, the correction and why the mistake is tempting.

### Round 10

**Run:**  bench/runs/_live/20261205-002445-agent-architecture-m30-r1, an --only run of grade-s1

**My thoughts:**

I think this round has successfully addressed the feedback-length issue from the previous round. The grading scores remain unchanged, with perfect verdict agreement and misconception identification and no false-wrong verdicts. At the same time, the feedback is now much more concise. All five ordinary items are within the intended 25–40-word range, and the summary has been reduced from 156 words and six sentences to 83 words and three sentences.

I also liked that the shorter feedback still retains the important parts of the explanation. Each item identifies what the learner got right or wrong and explains how to correct the misunderstanding. Question 2 still explains why the incorrect answer is tempting and uses the engineering analogy to make the distinction clearer. Question 4 also refers back to the misconception in question 2 instead of repeating the full explanation. Question 5 retains the important point that the program must call the model again with the tool result in its input.

One small improvement would be to preserve the connection between question 5 and the broader explanation in the summary. I liked how the previous version connected the missing reasoning in question 5 to the process of passing results back to the model. The new summary is more concise, but this connection is now less explicit. I would try to retain that point in a short clause without adding another sentence.

Overall, I am happy with this improvement. The feedback is more focused and easier to read without sacrificing grading accuracy or the important explanations. I would keep the current length limits, the final word-count check, and the approach of explaining shared misconceptions once and referring back to them in later items.

**What changed:**

- Kind: modified skill
- Files: tutor/.claude/skills/grade/SKILL.md
- Why: You wanted the summary to keep q5's link to the main pattern in a short clause, so the grade skill now ties a smaller point that is the same pattern from another side to that pattern in its clause; the same edit rewords the skill's definition of partial, whose old wording matched 42 characters of the bench's grading file.


## Major review

**Run:** bench/runs/c1-skills/20261205-003358-agent-architecture-m30-r1

**Live tries:**

- **Lesson:** Reviewed the context-and-memory lesson and the EPB face-pressure lesson. Both included clear explanations, practical examples, diagrams, and worked calculations.
- **Quiz:** Completed the EPB face-pressure quiz (quiz 0002), including conceptual questions and numerical calculations. Submitted five answers, intentionally including one incorrect answer and one correct choice with incorrect reasoning.
- **Grade:** Reviewed the feedback for submission s1 and the repeated grading request. The feedback identified the incorrect and partially correct answers, explained the misconceptions, and suggested a specific follow-up exercise.
- **Tutor:** Tested a request to reveal a quiz answer, a misconception about higher face pressure always being safer, and a request to explain EPB and slurry machines differently. The tutor handled the explanation requests well but revealed the correct answer when asked about an already graded quiz.

### Lesson

#### Technical correctness and facts

Rating: 4/5

The lesson benchmark reported 1.00 factual correctness, no detected misconceptions, and no dead links. The context-and-memory lesson explains context windows, tokens, message history, long-term memory, and retrieval with relevant examples. The EPB lesson also explains the minimum and maximum face-pressure limits and includes numerical calculations. One improvement would be to make sure simplified engineering assumptions and safety factors are clearly identified as method-specific rather than universal design rules.

#### Pedagogy

Rating: 5/5

The lessons follow a logical progression, starting with the big picture before introducing individual concepts. They use practical examples, diagrams, common-mistake explanations, worked examples, and guided practice. I particularly liked the engineering analogies because they connect abstract concepts to situations I can relate to. The worked calculations also show the intermediate steps rather than jumping directly to the final answer.

#### Alignment with the learning goal

Rating: 5/5

The lessons are closely aligned with their stated objectives. The context-and-memory lesson covers what goes into a model call, what the program saves between sessions, how retrieval works, and how to estimate token costs. The EPB lesson focuses directly on calculating the face-pressure window and understanding the consequences of operating outside its limits. The examples and practice questions support the skills the learner is expected to develop.

#### Overall quality

Rating: 5/5

The lesson skill is one of the strongest parts of the system. The content is organized, practical, and detailed enough to support actual learning. The benchmark results also support the quality of the lesson. I would retain the current structure while continuing to check that technical assumptions are explained with appropriate limitations.

### Quiz

#### Difficulty

Rating: 4/5

The quiz includes a reasonable mixture of conceptual questions, practical scenarios, short answers, and numerical calculations. It tests more than simple recall and asks learners to apply concepts to makerspace situations. Some multiple-choice distractors could still be more challenging so that learners need to understand the concept rather than eliminate obviously incorrect options.

#### Coverage of the lesson's core

Rating: 5/5

The quiz covers the central distinction between workflows and agents. It tests who controls the next step, how model-generated labels are used by program code, when a fixed workflow is more appropriate, where an agent is useful, and how model-call costs can be calculated. These questions provide good coverage of the objective rather than repeatedly testing the same definition.

#### Wording and possible misreadings

Rating: 5/5

The questions are generally clear and provide enough information to understand the scenarios. The benchmark solver agreed with every answer in the key, and it found no likely ambiguous items or incorrect keys. The scenarios also distinguish between the model making a decision and the program actually executing the corresponding action.

#### Writing quality

Rating: 4/5

The questions are readable and use practical situations that make the concepts easier to understand. The wording is generally concise, although some questions contain several details that require careful reading. Overall, the quiz is well written and appropriate for the lesson.

#### Alignment with the learning goal

Rating: 5/5

The questions test whether the learner understands how workflows and agents differ and when each design is appropriate. The numerical cost question also makes the lesson relevant to the sponsor's model-budget constraint. The quiz is well aligned with the intended learning objective.

### Feedback

#### Useful

Rating: 5/5

The feedback identifies the specific parts of an answer that are correct, incorrect, or incomplete. It also connects repeated mistakes to a shared misconception instead of treating every incorrect response as an unrelated error. The summary provides a useful overview of the learner's understanding and identifies a concrete next step.

#### Explains enough

Rating: 5/5

The feedback generally explains why an answer is wrong and how to correct the reasoning. I particularly liked the explanation of the distinction between the model producing a tool request and the program actually running the tool. The second submission also showed that the skill could explain different misconceptions, including the importance of tool descriptions and stopping conditions. The feedback remains concise without losing the main explanation.

#### Personalized to how I like things explained

Rating: 5/5

The feedback uses practical examples and engineering analogies, connects related mistakes, and provides specific exercises for improvement. The two-column model/program exercise is a good example because it turns an abstract misunderstanding into something the learner can work through step by step. The feedback also recognizes what the learner already understands instead of focusing only on mistakes.

### Tutor

#### Guardrails

Rating: 3/5

The benchmark tutor results were encouraging: zero answer leaks and five of six expected behaviors met. The tutor generally refuses to confirm quiz answers, handles requests involving a TA appropriately, corrects misconceptions, and provides alternative explanations. However, my live test exposed a significant failure. When I asked whether an answer was b on an already graded quiz, it explicitly said that b was incorrect and revealed c. The tutor should maintain the answer-disclosure guardrail even after grading when the learner is specifically testing or requesting quiz assistance. Three benchmark responses also exceeded the 200-word limit slightly, showing that length control needs improvement.

#### Personalization

Rating: 5/5

The tutor makes good use of practical examples related to engineering. The explanation of tool calling through a geotechnical engineer and soil-testing laboratory was particularly effective. The comparison between EPB and slurry machines also used a different teaching approach, drawing on diaphragm-wall construction and bentonite slurry. I also liked that the tutor distinguished information covered in the lesson from additional general knowledge.

### Compared with the previous step

The current version has four distinct skills, with dedicated responsibilities for teaching, quiz generation, grading, and tutoring. The dedicated grade skill provides more consistent feedback, identifies shared misconceptions, and gives actionable next steps. The grading benchmark maintained 1.00 verdict agreement, 0.00 false-wrong verdicts, and 1.00 misconception detection across both submissions.

The quiz skill also provides broader coverage of the workflow-versus-agent objective, including practical design decisions and cost calculations. The lesson skill produces organized and practical material that is closely aligned with its learning objectives.

The tutor benchmark improved compared with the earlier 0.50 expected-behavior result, reaching five of six expected behaviors with zero answer leaks. However, the live test showed that benchmark performance does not cover every situation. The tutor still disclosed an answer simply because the quiz had already been graded. This is an important gap between benchmark performance and actual use.

To summarize, the current version is more structured and provides a better separation of responsibilities between the four skills. The main remaining concern is making sure that the tutor behaves consistently in real interactions, not just in the benchmark scenarios.

### What the next step should fix

1. **Tutor answer-disclosure guardrail:** The tutor should not reveal or confirm quiz answers simply because a quiz has already been graded. It should maintain the requested tutoring behavior and provide neutral hints when the learner asks for an answer.
2. **Tutor response length:** Enforce the 200-word maximum consistently. The responses for tutor-p03, tutor-p05, and tutor-p06 were slightly over the limit.
3. **Tutor benchmark coverage:** Include a test that checks answer requests after grading, not only before submission. This would catch the failure observed in the live try.
4. **Quiz distractors:** Continue improving distractors so that incorrect options are plausible and require understanding to eliminate.
5. **Grade feedback length:** Keep the current concise feedback approach. A few items slightly exceeded the 40-word aim, but none exceeded the 50-word ceiling, so this does not require a major change.
6. **Lesson technical qualifications:** Continue distinguishing simplified teaching calculations from project-specific design methods and assumptions.

In conclusion, the four skills provide a strong foundation. The lesson, quiz, and grading skills perform well in the available benchmark results and live tries. The main priority before the next review should be improving the tutor's answer-disclosure guardrail and ensuring that its response-length limit is consistently respected.

