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

## Major review

**Run:** bench/runs/c1-skills/TODO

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

### Tutor

#### Guardrails

Rating: TODO

TODO

#### Personalization

Rating: TODO

TODO

### Compared with the previous step

TODO

### What the next step should fix

TODO
