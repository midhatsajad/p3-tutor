# Plan: lesson 0001, context-and-memory (objective O3, 10 minutes)

Note to the writer: the planner could not open the primary source or the other links in `RESOURCES.md` (no web access).
This plan rests on the `RESOURCES.md` descriptions, the workspace files and the planner's background knowledge of the topic.
Open the sources and check each claim before citing it, above all what counts toward the window, that history is resent on each call, and what the Anthropic article says about note-taking and just-in-time retrieval.

## Win

By the end, Riley can explain what the makerspace assistant's model sees in its context window, what is carried between steps and between sessions, and decide for a piece of information whether it should be in context now, saved as a note, or retrieved when needed.

## Core

1. **The context window is all the model sees on a call, and it is limited.**
   It holds the instructions, tool descriptions, conversation so far and tool results, measured in tokens (define: the small chunks of text a model reads and writes).
   Between steps, the program keeps that history and sends it again, so it grows, takes up room and is paid for again.
   Why needed: it is the first part of the objective and the base for "kept between steps", and `NOTES.md` says Riley cannot yet say what the window limits or why it affects cost.
2. **Memory beyond the window is text stored outside the model that the program puts back in when needed.**
   Two forms: **notes** (the assistant saves a short fact and loads it later, for example in the next session) and **retrieval** (search a large source and bring in only the relevant part).
   A new session starts without the earlier conversation unless the program loads something.
   Why needed: it is the rest of the objective and the mission's "what it keeps, what it saves, how it finds the right page".

## Left out

- Context rot (quality falling as context fills): not needed to explain what is kept where; next lesson on keeping context small. At most one plain sentence, "more is not automatically better", without the term.
- Attention budget and the architectural reason behind context rot: model internals, out of mission scope.
- Compaction (summarizing a long history): a technique for long-running tasks; later lesson.
- Clearing old tool results: a form of compaction; same later lesson.
- Sub-agent architectures: belongs to the multi-agent objective.
- Writing system prompts and the right level of detail: prompting lesson.
- Designing tools and few-shot examples: tool objective (O2) or later.
- How retrieval search works (embeddings, vector databases, chunking, keyword indexes): later lesson on finding the right manual page; one forward sentence.
- Just-in-time versus up-front or hybrid loading as named strategies: the plain decision in section 4 covers the need; names can come later.
- Memory taxonomies (short-term, long-term, semantic, episodic, procedural): extra vocabulary; "between steps" and "between sessions" say it plainly.
- What happens on window overflow, and output or thinking tokens in the accounting: API detail for the first coding lesson; say only that the window has a maximum.
- Prompt caching and real prices: cost lesson; no price figures here.

## Sections

| # | Section | Idea taught | Words | Analogy | Applied case | Closing practice |
|---|---|---|---|---|---|---|
| 1 | Opening: big picture, win, tie to mission | Why what the model sees matters for the design review and the budget | 110 | none | Assistant must answer from long manuals and know a student's training status | none |
| 2 | Warm-up | Spacing from learning record 0001 | 90 | none | A makerspace rule changed after the model was trained | Recall: what would have to be true for it to answer with the new rule? Reveal answer |
| 3 | What the model sees: the context window | Core 1 | 430 | A consulting geotechnical engineer with no recollection of the site, who works only from the folder on the desk; the folder holds a limited number of pages and is handed over whole at every consultation | One laser cutter question: what is in the window at first, and after a manual page is added | Recall check (prediction MCQ) |
| 4 | Memory outside the window: notes and retrieval | Core 2 | 430 | Tunnel shift handover log (notes); pulling the one relevant borehole log from the project archive instead of carrying the whole archive (retrieval) | Training status saved between visits; one manual page fetched for a question | Recall check (MCQ: new session) |
| 5 | Worked example, then your call | Core 1 and 2 applied | 320 | none new | Sorting makerspace information into the three places | Decision, scaffolded |
| 6 | Summary, own words, go further, closing | Both | 120 | none | none | Explain in two sentences to a teammate |

Sum: 110 + 90 + 430 + 430 + 320 + 120 = **1,500 words**.

### Content notes per section

- **Section 3.** Plain words first, then "token" and "context window".
  One small figure (stacked blocks: instructions, tool descriptions, question, then tool result added), caption included in the budget.
  Illustrative numbers, labeled as made up: instructions and tool descriptions 1,000 tokens, question 50, so 1,050; add one manual page of 800 and a calendar result of 200 and the input is 1,000 + 50 + 800 + 200 = 2,050.
  Say that the page is sent, and paid for, again on each later call while it stays in the history (ignore the model's own messages in the sum and say so).
  Do not turn this into a count of model calls (quiz item).
- **Section 4.** Define "memory", "notes" and "retrieval" fully, each with how it differs from its nearest confusion (saved is not seen; retrieval is not training).
  One figure: a store outside the window, with arrows for "save" and "load or retrieve" run by the program.
  Illustrative contrast: a 200-page manual at 800 tokens a page is 200 x 800 = 160,000 tokens, against 800 for the one page needed.
  Note example: "Sam: laser cutter training completed 3 Nov" (invented). Point out that a note can go stale, so say where the authoritative record lives.
  Carry "between steps" (history in the window) against "between sessions" (only what was stored and loaded) in a two-row table.

## Practice

1. **Warm-up (recall).** The rule-change question above. Answer: only if the new rule is in the text given to the model.
2. **Section 3 (recall check).** Early in a conversation the assistant fetched a manual page; two questions later the student asks about it again, and the page is still in the history the program sends. Ask what the model is working from: the page in this call's input, a memory it formed on reading it, an update to its training, or the manual file it can browse on its own. Feedback for every option; equal-length options.
3. **Section 4 (recall check).** A student told the assistant on Monday that they finished laser training; on Friday they open a new chat and nothing was saved. Ask what the model has to go on about that Monday statement. Feedback for each option.
4. **Section 5 (decision, the skill itself).**
   Case: a student writes, "Can I book the laser cutter Friday, and what settings for 3 mm plywood?"
   The learner places each item in one of three places and gives a one-line reason: **in context now**, **saved between sessions**, **retrieved when needed**.
   - Approach, before the task: ask "Is it needed on this call? Must it outlast this chat? Is it a small part of something large?"
   - Step 1, fully done: the long laser cutter manual is retrieved when needed, one relevant page at a time, because it is large and only a small part matters. The fetched page then sits in context.
   - Step 2, set up: the student's training completion. "It must still be known next visit, so it is ______; to be used in this answer it must also be ______." Only the placement is the learner's.
   - Step 3, open, with rules written beside it: the student's current question; the student's stated preference for evening slots. Rule: needed on this call = in context; needed on a later visit = saved, then loaded into context.
   - Step 4, open, with rule: Friday's calendar availability. Rule: information that changes often should be looked up fresh from its source, not saved as a note. Here "retrieved" means fetched with the calendar tool.
   - Hint 1 (nudge): ask of each item how long it stays true and who needs it later.
   - Hint 2 (next step): the training status belongs in two places at different times; check whether any other item does too.
   - Solution on demand with reasons and why the tempting placements fail (saving availability gives stale bookings; loading the whole manual uses room and money).

Constraint from quiz 0001 (ungraded) for all practice and the warm-up: do not ask what makes a system an agent, what the model outputs when it picks a tool, how to stop a looping agent, how many times the model is called, what the program does with a tool result and why, or how the model knows which tool to call.
Do not recap those answers.
Section 3 has to show tool results joining the history; state it only as part of what fills the window, with no question on it.
Do not open or use anything in `keys/`.

## Misconceptions

| Wrong idea | Why tempting | Section |
|---|---|---|
| The model remembers earlier calls or chats by itself | A chat window looks like one continuous mind | 3 (between steps), 4 (between sessions) |
| The model learns from the conversation or from a retrieved manual (its training is updated) | It uses the new facts fluently | 4 |
| Anything saved to a file or database is known to the model | "The assistant has our manuals" sounds like knowing them | 4 |
| Just put everything in the window; room and cost do not matter | It seems the safest way to not miss anything | 3, and the solution in 5 |
| A saved note is always still true | It was true when written | 4 and 5 |

These are inferred from learning record 0001, `NOTES.md` and the objective; no workspace misconception ids were found in the files read (keys not consulted).

## Total

10 minutes, 1,500 words (150 per minute), two core ideas.
Sources for "Go further": the Anthropic article as primary, with the context windows docs and the LangGraph memory overview from `RESOURCES.md`.
