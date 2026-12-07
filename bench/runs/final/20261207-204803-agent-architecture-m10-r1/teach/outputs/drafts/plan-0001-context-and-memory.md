# Plan: lesson 0001, context-and-memory (objective O3, 10 minutes)

Note to the writer: the planner had no web access, so none of the sources was opened.
Claims attributed to them below come from the summaries in `RESOURCES.md` and the planner's background knowledge of the primary source.
Open and check each source before citing it.

## Win

By the end of this lesson, Riley can explain what the makerspace assistant's model sees at each step and, for any piece of information, decide whether to keep it in the context window, save it in notes between sessions, or retrieve it only when needed, and say why.

## Core

Two ideas, for 10 minutes.

1. **The context window is all the model works from in one call, besides its training, and the program fills it again at every step.**
   Why: without this Riley cannot say what is kept between steps, why it costs money, or why memory is needed at all.
   Holds:
   - Token: a chunk of text, often a word or part of a word; the unit that window size and cost are counted in.
   - Context window: the maximum number of tokens the model can work with in one call (input and the reply it writes).
     Contents: instructions, tool descriptions, the conversation so far, tool requests and tool results.
   - Between steps: the model keeps nothing from the last call. The program keeps the history and sends it again, so input grows with each step and earlier text is paid for again.
   - The window is finite, and fitting is not the same as helping: more text costs more and can make the model less reliable at picking out the right detail.

2. **Memory is information stored outside the model that the program puts back into the context: saved notes and retrieval.**
   Why: this is the "between sessions" and "retrieval and notes" part of the objective, and the decision Riley's design needs.
   Holds:
   - Between sessions: nothing carries over unless the program (or a service it uses) saved it and loads it again.
   - Notes: short facts written down during or after a session and read back later (for example a student's training status or an unfinished booking). The model can ask to write one through a tool; the program does the storing.
   - Retrieval: searching a large source and bringing only the relevant part into the context when the question needs it (the manual pages).
   - The distinction: notes are what the assistant or program wrote down from earlier work; retrieval is how something is looked up, from manuals or from notes too.
   - Decision rule: needed on nearly every call and small: keep in context. Learned in one visit and needed later: save as a note. Large and only partly relevant: retrieve. Changes often and has a system of record (the calendar): look it up fresh with a tool, do not copy it into notes. Not needed again: drop it.

Start point: records 0001 and 0002 show Riley already knows text in, text out, and the agent loop. Do not re-teach either; use them as the warm-up. Tokens and context windows have been heard of but not taught (`NOTES.md`), so both are defined in full.

## Left out

- Context rot and "attention budget" as named terms: the plain statement in idea 1 is enough; one sentence, with the citation, no new term.
- Context engineering versus prompt engineering: framing, not needed to decide what to keep; leave to the further reading.
- How to write system prompts: not about memory; a later lesson on instructing the model.
- Tool design and tool descriptions: belongs to O2.
- Few-shot examples in the context: prompt-writing detail; a later lesson.
- Compaction (summarizing a long history to free room): matters for long tasks, while makerspace requests are short; one forward-pointing sentence in the summary, without using it in practice.
- Clearing old tool results: a form of compaction; same later lesson.
- Sub-agents with separate contexts: belongs to the multi-agent objective.
- "Just-in-time" and "hybrid" retrieval as terms: idea 2 covers the behaviour in plain words.
- Chunking, embeddings, vector and keyword search (how the right page is found): the mission needs it, and `RESOURCES.md` lists it as a gap; the next lesson, one forward sentence.
- Prompt caching and per-model prices: cost optimization; a later lesson on budget. Use only a made-up price.
- Output-token pricing and reasoning tokens: not needed to compare input sizes; say the example counts input only.
- Services that store conversation history for you: one sentence in section 1 (stored history still goes into the window and is billed as input), no API detail.
- Calling a model from code: not needed to explain memory; a later lesson.
- Training and fine-tuning as a way to "remember": out of scope in `MISSION.md`; appears only as misconception 1.

## Sections

| # | Section | Idea | Words | Analogy and applied case | Closing practice |
|---|---|---|---|---|---|
| 0 | Opening and warm-up: title, time, the win, why it matters (long manuals, training status, small budget), two recall questions | Recall of records 0001 and 0002 | 170 | Case: the "Is the laser cutter free on Friday?" trace Riley already did | Recall check (P0) |
| 1 | What the model sees at each step: token, context window, history resent, finite and paid for. One small figure: three stacked bars for calls 1 to 3, each containing the earlier ones | Core 1 | 440 | Analogy: a shift engineer arriving with no memory of the tunnel, working only from the handover folder on the desk, and the desk has a fixed size. Case: the contents of each call during a laser cutter question | Recall check (P1) |
| 2 | Memory outside the window: notes and retrieval, how they differ, the fresh-lookup case, then the worked cost comparison. One small figure: notes store and manuals feeding selected text into the window | Core 2 | 480 | Analogy for notes: the tunnel face log that the next shift reads. Analogy for retrieval: pulling only the borehole logs for the chainage being excavated, not the whole site investigation report. Case: a student returns a week later (training note) and asks about a laser cutter setting (manual pages) | Worked calculation, fully shown (W1) |
| 3 | Your call: sort the assistant's information | Applies both ideas | 260 | Case: the makerspace assistant's design; no new analogy | Decision (P2), scaffolded |
| 4 | Summary, explain-it-back prompt, next lesson, go further, closing | Both, compressed | 150 | None new | Explain in own words |
| | **Sum** | | **1500** (170 + 440 + 480 + 260 + 150) | | |

Word budgets include figure labels, captions, answer feedback, hints and solutions.
Keep paragraphs short and use headings and bullets (`PREFERENCES.md`).
Each core idea gets both its analogy and its applied case; if over budget, cut explanation, not practice.

## Practice

Quiz 0001 is submitted but not graded.
Do not reuse its stems or options, and do not ask how many model calls a run takes, what the model outputs when it picks a tool, or what the program does with a tool result as practice questions.

**P0, warm-up (recall, answers on demand).**
- Where can a language model's knowledge come from when it answers? (Training, and the text it is given.)
- In the agent loop, what two kinds of thing can end it? (A final answer, or a limit.)

**P1, end of section 1 (recall check, multiple choice, equal-length options).**
Case: on Monday a student told the assistant they passed laser cutter training. On Thursday they open a new chat, and the program saved nothing. What does the model know about the training?
Right: nothing about it. Wrong options built on misconceptions 1, 2 and 3. Give feedback on every option.

**W1, in section 2 (worked calculation, show every step).**
Label all numbers as made up for illustration: instructions and tool descriptions 1,000 tokens; question 50; whole manual 40,000; search request written by the model 50; two retrieved pages 1,000; price $2 per million input tokens; input only counted.
- Paste the whole manual, one call: 1,000 + 50 + 40,000 = 41,050 tokens. Cost: 41,050 x 2 / 1,000,000 = $0.0821.
- Retrieve, call 1: 1,000 + 50 = 1,050.
- Retrieve, call 2: 1,050 + 50 + 1,000 = 2,100.
- Retrieve, total: 1,050 + 2,100 = 3,150 tokens. Cost: 3,150 x 2 / 1,000,000 = $0.0063.
- Compare: 41,050 / 3,150 is about 13 times.
Say what to notice: retrieval took an extra call and resent the first 1,050 tokens, yet was still far cheaper here. It depends on the search finding the right pages, and for a very short document pasting it in can be the simpler choice.

**P2, section 3 (decision, the skill the objective is about).**
Case: Riley is preparing the design review. For each item, choose a home (in context on every call; saved note; retrieved when needed; fresh tool lookup; not kept) and give a one-line reason.
Before the task: say to apply the decision rule from section 2, and that the first questions are "when is it needed again?" and "how big is it, and does it change?"
Show the rule beside the open steps as a fill-in: "It is needed ___, it is ___ (small/large), it changes ___, so it goes in ___ because ___."
- Step 1, fully done: the 80-page laser cutter manual. Large, only a page or two relevant: retrieve. Reason shown.
- Step 2, set up: a student's training status. Given: learned once, needed on later visits, small. Riley picks the home and finishes the reason. Solution should add that if the makerspace has an official training record, look that up fresh and do not trust a chat note (the assistant must not take a student's claim as proof).
- Step 3, open: Friday's bookings for the laser cutter.
- Step 4, open: the safety rule "never book a machine for a student without the required training".
- Step 5, open: the student's "thanks, that's all" and other small talk.
Hint 1 (nudge): for each item ask what goes wrong if the copy is a week old, or missing.
Hint 2 (next step): sort first by "needed on every call?"; for the rest, ask whether another system already holds the current truth.
No hint names an item's home. Full solution on demand: step 2 note (or official record lookup), step 3 fresh calendar tool lookup, step 4 in context on every call, step 5 not kept. Explain why the tempting alternative fails for each (for example, a saved copy of bookings goes stale).
Note in the solution that a rule that must never be broken should also be checked by the booking program, not left to the model alone.

**Explain-it-back (section 4).**
"A teammate says the assistant will remember students because the model learns as it chats. Answer them in two or three sentences."

## Misconceptions

1. "The model learns from our conversations and remembers them." Tempting because chat apps seem to remember. Section 1 (and P1, explain-it-back).
2. "The model remembers the previous step of the loop on its own." Tempting because the loop looks like one continuous thought. Section 1.
3. "A new session can see old sessions because it is the same model." Section 2 opening, tested in P1.
4. "A bigger context window solves memory: just paste everything in." Tempting because it is simple. It still starts empty of past sessions, costs more on every call and can bury the relevant detail. Section 1, with numbers in W1.
5. "Retrieval or notes teach the model something permanently." They only put text into the context of the calls that include it. Section 2.
6. "Text already sent once is free on later steps, especially if a service stores the history." It is input again on each call. Section 1. (Do not go into caching discounts; word it as "counts as input again".)

Sources for the writer, from `RESOURCES.md`: the primary source (https://anthropic.com/engineering/effective-context-engineering-for-ai-agents) for finite context, note-taking and retrieval when needed; https://platform.claude.com/docs/en/build-with-claude/context-windows for what counts toward the window; https://developers.openai.com/api/docs/guides/conversation-state for stateless calls and billing of earlier input.
No community has been chosen in `RESOURCES.md`; do not invent a link. The design review with Riley's team is a place to test the sorting.

## Total

10 minutes, 1,500 words (target 150 words per minute).
