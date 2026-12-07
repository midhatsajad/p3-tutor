# Plan: lesson 0001, context-and-memory (objective O3, 60 minutes)

**Writer, read first:** the planner could not open web pages, so neither the primary source nor the other URLs in `RESOURCES.md` were read.
What this plan says about them comes from the summaries in `RESOURCES.md` and the planner's background knowledge.
Open [Effective context engineering for AI agents](https://anthropic.com/engineering/effective-context-engineering-for-ai-agents) and check every claim attributed to it before citing it.
All token counts, prices and window sizes below are invented for teaching; label them as illustrative in the lesson.

## Win

By the end of this lesson Riley can explain what the makerspace assistant's model sees in its context window, what the program keeps between steps and between sessions, and how retrieval and notes serve as memory, and can justify where each piece of information should live.

## Core

1. **Context window and tokens.** The window is everything the model can see in one call (instructions, tool descriptions, messages, tool requests and results, and the reply it is writing), measured in tokens and limited in size.
   Why: it is the first thing the objective names, and Riley has heard both words but cannot say what they limit.
2. **Nothing carries over between calls by itself.** Each step is a new model call; the program keeps the history and sends it again.
   Why: this is the answer to "what is kept between steps", and record 0002 says it has not been checked.
3. **The history grows, and input is paid for on every call.**
   Why: it is the reason not to keep everything, and the mission has a small budget.
4. **More context is not better.** Attention is finite, and irrelevant or stale text can make the model miss what matters (the source's "context rot").
   Why: without it, "use a bigger window" looks like a complete memory design.
5. **Keeping a long run small: clearing old tool results and compaction.** Compaction means replacing older history with a summary.
   Why: it decides what is kept between steps when the history gets long, and what can be lost.
6. **Between sessions, only what the program saves and loads again survives.** Distinguish conversation history, a saved record, and the system of record that holds the current truth.
   Why: "between sessions" is in the objective, and Riley's first quiz attempt says the model remembers on its own.
7. **Notes as memory.** The model asks to write a short note through a tool; the program stores it outside the window and puts it back when needed.
   Why: named in the objective.
8. **Retrieval as memory.** Keep long material outside the window and fetch only the relevant part when needed: split into chunks, search by keyword or by meaning, or let the agent look things up just in time through references such as titles and page numbers.
   Why: named in the objective, and the mission requires finding the right page in a long manual.
9. **Choosing where each piece lives:** always in context, in this session's history, saved between sessions, retrieved on demand, or looked up live with a tool.
   Why: it is the design decision the mission asks Riley to defend, and it ties ideas 1 to 8 together.

Already known, recall only: a model turns input text into output text and knows only its training plus that input (record 0001); the agent loop (record 0002).

## Left out

- Embeddings and vector math: "search by meaning" is enough here, and model math is out of scope; a later retrieval lesson can show them as a tool.
- BM25 internals and reranking: not needed to explain retrieval as memory; later retrieval lesson.
- The Contextual Retrieval technique (adding context to chunks): an improvement to a pipeline Riley has not built; one pointer in Go further.
- Vector databases and chunk-size tuning: implementation choices; the build stage.
- Prompt caching: changes the price of repeated input, not what memory is; one sentence in section 3 saying a later cost lesson covers it.
- Provider window sizes, overflow error behavior and server-side conversation state: product details, and comparing providers is out of scope; one sentence that overflow does not fix itself and that some services store history for you but the model still receives it.
- Output limits and extended thinking: not needed beyond "the reply also takes room".
- Writing system prompts and choosing few-shot examples: part of context engineering but not memory; later lesson.
- Writing tool descriptions: belongs to the tool objective (O2); recall only.
- Sub-agent architectures: the source's third long-task technique, but it belongs to the multi-agent objective; one forward-pointing sentence at the end of section 5.
- Coding-agent file search and hybrid setups (for example project instruction files): section 8 states the upfront-versus-just-in-time choice without the product examples.
- The source's long-running game example and any vendor memory tool: not needed once section 7 has a makerspace case.
- The term "context engineering": at most one sentence naming the source's subject, not a new idea to learn.
- Workflows versus agents: later mission objective.
- Step limits and stopping: objective O1, already covered by the loop session; feedback on quiz 0001 is the place for it.
- Fine-tuning: out of scope; section 7 only says that saving notes does not retrain the model.
- Privacy and retention of student records: matters for a real build but not for O3; one sentence in section 6 telling the team to settle it.

## Sections

| # | Section and idea | Words | Analogy | Applied case | Closing practice (type) |
|---|---|---|---|---|---|
| 0 | Opening: time, win, big picture (what the model sees versus what the system remembers), mission tie | 300 | none | one student request followed through the whole lesson: "Can I book the laser cutter Friday, and how do I set it up for 6 mm plywood?" | none |
| 1 | Warm-up on records 0001 and 0002 | 250 | none | a new loop case, not the laser-cutter availability trace or any quiz item: a student asks whether the 3D printer manual allows a certain filament | two recall questions with reveals: where a model's knowledge can come from; who carries out a requested tool and where the result goes |
| 2 | Idea 1: context window and tokens | 800 | a site engineer's desk during a design check: only drawings and logs laid on it can be used, and it has a fixed area | label the parts of the window for the plywood request; small table of rough token sizes | recall check: which of five items are in the window for a given call (a manual sitting on the server is not) |
| 3 | Idea 2: kept between steps | 850 | an outside geotechnical consultant with no recollection of earlier visits, handed the whole project file at every visit | the messages list as a short Python list of dicts, shown growing over three calls; figure of the program resending it | recall and predict: if the program drops the calendar result before the next call, what can the model say about Friday, and why |
| 4 | Idea 3: growth and cost | 1000 | a tunnel haul route that lengthens with every ring: the same trip costs more the further the face advances | worked calculation of the plywood request over four calls (numbers in Practice); mention that output is billed too and left out of the sum | worked calculation, faded: whole manual instead of one section |
| 5 | Idea 4: more is not better | 650 | a drawing with every service layer switched on: the one clashing pipe is easy to miss | an old and a revised laser settings table both in the window, plus 40 pages on other machines | decision, quick: choose which of four context bundles to send for a ventilation question, with feedback on each |
| 6 | Idea 5: clearing old results and compaction | 850 | a TBM shift handover: the next shift gets a summary of open faults and decisions, not every sensor reading | a 30-turn troubleshooting chat about a failing 3D print; before-and-after figure of the history | decision: sort history entries into keep, summarize, clear |
| 7 | Idea 6: between sessions | 800 | site records after the crew goes home: what was not written down is gone the next morning | Riley returns next week; training status comes from the training database, bookings from the calendar, a stated preference from a saved record keyed to the student | decision: for three facts, name where the next session gets each one, or that it is lost |
| 8 | Idea 7: notes as memory | 800 | a face-mapping log: short, structured observations that a later engineer reads instead of re-inspecting | a note such as "student: Dana (invented); printing PETG; bed adhesion still failing; tried 80 C" written mid-task and loaded next visit | decision: choose the best of three candidate notes and say what makes the others poor (too long, vague, or a copy of a fact that changes) |
| 9 | Idea 8: retrieval as memory | 1000 | a borehole log archive: pull the logs near the current chainage using the index, not the whole archive | long machine manuals: figure of chunk, search, insert top results; keyword search suits an error code, meaning search suits "the cut edge is charred"; upfront versus just-in-time; a short manual may simply go in whole (check against the Contextual Retrieval page, whose window sizes are dated) | decision, scaffolded: pick whole-in-context, keyword search or meaning search for a new manual question and justify it |
| 10 | Idea 9: choosing where each piece lives, with a figure of the five places and a worked example then faded task | 1300 | a project's information plan: what is pinned on the site office wall, kept in the shift log, filed in the archive, or read live from instruments | the makerspace assistant's full memory design | decision, scaffolded: the main design task below |
| 11 | Summary in five lines and an explain-it-to-a-teammate prompt | 250 | none | design review framing: "what does it remember, and what does that cost?" | self-explanation (recall) |
| 12 | Go further and closing | 150 | none | primary source; Context windows docs; Contextual Retrieval; Letta forum (marked in `RESOURCES.md` as seen but not read); reminder to ask questions and that a quiz is ready | none |

Sum: 300 + 250 + 800 + 850 + 1000 + 650 + 850 + 800 + 800 + 1000 + 1300 + 250 + 150 = **9000 words**.

Writing notes for every section: plain words before the term; define each new term fully (token, context window, history, compaction, memory, notes, retrieval, chunk), saying what it is, what problem it solves and how it differs from its nearest neighbor (window versus memory; history versus saved record; notes versus retrieval).
Three or four inline SVG figures (sections 3, 6, 9, 10); their captions count toward the budgets.
Each applied case above doubles as the second concrete example; keep the civil and tunneling analogies short and say where each stops fitting if it could mislead (the desk keeps papers overnight, the window does not).

## Practice

General: instant feedback on every question, including why each tempting wrong option is wrong; multiple-choice options of equal length with the right one in varied positions; no item copied from quiz 0001.

**Section 4, worked calculation.**
Illustrative figures: instructions 600 tokens, tool descriptions 900, question 100; calendar request and result add 300; the manual section adds 4,000; the training record adds 200; input price 3 dollars per million tokens.
Worked in full: call inputs 1,600; 1,900; 5,900; 6,100; total 15,500; cost = 15,500 x 3 / 1,000,000 = 0.0465 dollars.
Learner's task: the program inserts the whole 60,000-token manual instead of the 4,000-token section.
- Approach line: the manual stays in the history, so find every call that carries it; start by listing the four inputs.
- Step 1 (done): calls 1 and 2 are unchanged, 1,600 and 1,900.
- Step 2 (set up): call 3 = 1,900 + 60,000 = ____.
- Step 3 (open): call 4 = call 3 input + training record = ____ + ____.
- Step 4 (open): total = call 1 + call 2 + call 3 + call 4 = ____.
- Step 5 (open): cost = total tokens x 3 / 1,000,000 = ____; then cost per 1,000 requests = cost x 1,000.
- Hint 1: a result added once is sent again on each later call. Hint 2: call 4 is call 3 plus 200.
- Solution: 61,900; 62,100; total 127,500; 0.3825 dollars per request, 382.50 per 1,000, against 46.50 with the section only.

**Section 9, retrieval decision.**
Case: a student types an error code shown on the CNC router, whose manual is long.
- Approach line: first ask whether the manual is small enough to send whole, then what in the question can be searched for.
- Step 1 (done): the manual is long and most of it is irrelevant, so retrieve.
- Step 2 (set up): the question contains an exact code; rule "exact strings suit ____ search; descriptions in the student's own words suit ____ search".
- Step 3 (open): what goes into the window = instructions + question + ____ (rule: only the chunks that answer the question).
- Step 4 (open): what the assistant should do if the chunks do not mention the code (rule: answer only from what is in the window, otherwise search again or say it was not found).
- Hint 1: look at what the student typed. Hint 2: compare how a code and a description would appear on a manual page.

**Section 10, main design decision (the skill the objective and mission are about).**
Worked example: place four items with a reason each: safety rules that apply to every answer (always in context); the long laser cutter manual (retrieved); Friday's bookings (looked up live with a tool); the calendar result just returned (this session's history).
Learner's case, new items for the same assistant: (a) a student's training status; (b) "I prefer metric units"; (c) the unresolved fault from last week's 3D printing session; (d) a 20-page tool-return log read an hour ago in a long chat; (e) the drill press manual.
Learner decides the place for each and writes one sentence of justification, including what it costs or risks.
- Approach line: ask the questions in order, starting with item (a): can it change, and who holds the true value?
- Rules to print beside the open steps: changes and has an owner system, look it up live; needed on every call and small, keep in context; needed only now, history; needed next visit and held nowhere else, save as a record or note; large and needed in parts, retrieve; already used and re-fetchable, clear it.
- Step 1 (done): (a) is looked up in the training database each time, because a copy in notes can go stale and booking depends on it.
- Step 2 (set up): (b) needed next visit? ____; held elsewhere? no; therefore ____.
- Steps 3 to 5 (open): (c), (d), (e), each with the blank "changes? ____ size? ____ needed when? ____ place: ____ because ____".
- Hint 1: separate "needed again this session" from "needed next visit". Hint 2: for (c), what would the assistant have to be given at the start of the next session?
- Solution: (b) saved preference loaded at session start; (c) a short note saved and loaded next visit; (d) cleared or reduced to one line, re-read if needed; (e) retrieved. Accept other placements that come with a sound reason, and say so.

## Misconceptions

No misconception ids are named in the files the planner read, so none are assigned here.
Do not quote quiz 0001 answers back in the lesson; it has not been graded.

| Wrong idea | Source | Section |
|---|---|---|
| The model remembers on its own what happened in earlier sessions | `submissions/s1.json`, last answer | 7, previewed in 3 |
| The model runs the tools itself, or one call covers the whole loop | `submissions/s1.json` and `s2.json`; record 0002 flags it as unchecked | 1 and 3: the program runs tools, and each step is a separate call |
| The model keeps the conversation inside itself between steps | record 0002 implications | 3 |
| The window holds only the user's question, and cost is one charge per question | `NOTES.md`: cannot say what tokens limit or why they affect cost | 2 and 4 |
| A bigger window or more text always gives better answers | primary source (verify) | 5 |
| A summary keeps everything that mattered | primary source on compaction (verify) | 6 |
| Saving notes or adding documents trains the model | follows from record 0001 | 8 |
| A saved note is as good as the live record | design risk | 7 and 10 |
| Retrieval always brings back the right page, or the model has read the whole manual | Contextual Retrieval source (verify) | 9 |

## Total

60 minutes; 9000 words (150 per minute); nine core ideas, about one per 6 to 7 minutes.
