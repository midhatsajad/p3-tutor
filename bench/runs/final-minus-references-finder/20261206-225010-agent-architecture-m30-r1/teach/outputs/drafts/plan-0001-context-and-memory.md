# Plan 0001: context and memory (O3, 30 minutes)

## Win
By the end, Riley can say what the makerspace assistant keeps in its context window at each step, what it saves between sessions, and how it finds the right page in a long manual, and can defend each choice.

## Core
1. **The context window is a finite budget measured in tokens.** It holds everything the model sees on one call (instructions, conversation, tool results), and tokens drive both the limit and the cost. Why: Riley "cannot say what they limit or why they affect cost" (NOTES.md); the token is introduced here, once, defined fully.
2. **Between steps, nothing is remembered: the whole context is resent each step, and it grows.** The model has no memory of its own; each loop step is a new call that carries everything so far. A longer context costs more and, per the source, quality can fall as it fills ("context rot"). Why: builds directly on record 0002 (the loop, each step a separate call, which that record flags as unchecked).
3. **Keeping the context small: decide what stays.** Compaction (summarise old turns and continue) and clearing stale tool results. Why: this is the "what does the assistant keep in context" decision from MISSION.md, under a small budget.
4. **Retrieval: load a page on demand rather than preload the whole manual.** Just-in-time retrieval (the agent keeps light references such as a manual name and section, and fetches the page when needed) versus preloading everything. Why: the mission's "how it finds the right page in a long manual".
5. **Notes as memory between sessions.** Information saved outside the context (a file or record the program reads and writes through tool calls) survives when the session ends; the context itself does not. Why: the assistant must remember each student's training status between visits. Includes the distinction: context = working memory for this session, notes = stored outside and reloaded when needed.

## Left out
- How tokenizers work or exact token counting: only "a token is a small chunk of text, roughly a word fragment"; counting can come with the cost lesson.
- Prompt caching: a cost tool, but not needed to explain context and memory; later cost lesson.
- Embeddings, chunking, vector search and how retrieval ranks pages: the RESOURCES.md gap says a beginner source is still needed; one sentence points forward, and the lesson treats retrieval as "a search tool that returns the best pages".
- Sub-agents with their own clean contexts (a third technique in the source): belongs to the multi-agent objective; one sentence pointing forward.
- Writing system prompts at the right "altitude", few-shot examples and tool design: belongs to the tool-description objective.
- Workflows versus agents: later objective; not needed here.
- Context editing and memory tool API details and the reported gains: Riley has never called a model from code; the idea is taught, not the API.
- Privacy and safety of stored student notes: worth a later design-review lesson; at most one margin note.
- Context window sizes of specific models: out of scope (no comparing products), and numbers date quickly.

## Sections

| # | Section and idea | Words | Analogy and applied case | Closing practice |
|---|---|---|---|---|
| 0 | Opening, win, link to the mission, warm-up (recall: why a chatbot states an outdated fact; trace the loop for "Is the laser cutter free Friday?" and say who runs the tool) | 350 | Applied: the makerspace assistant | Two recall questions, answers on reveal |
| 1 | Context window and tokens (core 1) | 650 | Analogy: a tunnel crew's shift whiteboard, with a fixed area that must hold the plan, the geology log and the day's readings; when it is full, something is erased. Applied: system instructions + a student's question + a laser cutter manual page, counted roughly in tokens | Worked calculation: a faded task adding rough token counts for the pieces and checking them against a stated window (scaffolded) |
| 2 | Between steps: resent and growing; context rot (core 2) | 700 | Analogy: a site engineer re-reading the whole logbook before each decision, so each step takes longer and key lines get buried. Applied: a 4-step booking request where each tool result is appended and step costs rise. Figure: stacked bars of context at steps 1 to 4 | Worked calculation, steps faded: compute total tokens processed over the steps; then a recall check (MCQ) on who "remembers" between steps. Names M1 and M2 |
| 3 | Keeping context small: compaction and clearing old tool results (core 3) | 650 | Analogy: replacing a month of daily site reports with a one-page progress summary while keeping the open issues. Applied: a long chat where the assistant fetched three manual pages; keep the key facts, drop the raw pages | Decision: given a list of eight items in a context, sort into keep, summarise and clear, with a reason each |
| 4 | Retrieval: just-in-time versus preloading (core 4) | 700 | Analogy: a core-sample library where you keep the index of boxes and pull the one you need, instead of laying every core on the table. Applied: a 300-page laser cutter manual, with a search tool returning the best page. Figure: preload versus retrieve | Decision: for three makerspace requests (a safety rule, a calendar check, a "which setting for 3 mm acrylic" question), choose preload, retrieve, or neither, and justify |
| 5 | Notes as memory between sessions (core 5) | 750 | Analogy: a shift handover log between tunnel crews, since the next crew arrives with a blank whiteboard. Applied: a per-student file, such as "completed laser cutter safety training on 3 Oct", that the program saves and reloads at the next visit | Decision: choose what the assistant writes to notes after a session, and what it must not (e.g. a one-off question) |
| 6 | Capstone: design the memory plan for the assistant, worked then faded (all five) | 400 | Applied: the makerspace assistant for one student across two visits | See Practice (worked first, then faded) |
| 7 | Summary (4 lines), explain-in-own-words prompt, go further (primary source, other sources from RESOURCES.md, makerspace staff and faculty advisor as the community), closing | 300 | n/a | Prompt to explain the main idea |

Total of rows: 350 + 650 + 700 + 650 + 700 + 750 + 400 + 300 = 4,500.

## Practice
- Recall checks: warm-up (loop and outdated chatbot); one MCQ in section 2 (equal-length options, the right one not first).
- Worked calculation (sections 1 and 2): tokens for a prompt, then the cumulative tokens across loop steps. Scaffold: one sentence on the method (add the pieces; at each step the whole context is processed again); step 1 fully done; step 2 set up with numbers in place; the last step open with its formula (`total = sum of context size at each step`). Two hint buttons (method nudge, next step) before the solution. Every step shows the full intermediate arithmetic (PREFERENCES.md).
- **Decision tasks on mission cases (at least three):**
  - Section 3: sort eight context items for the assistant (system rules, the student's name, the raw text of three manual pages, a calendar result from an earlier step, a pleasantry) into keep, summarise or clear, with a reason.
  - Section 4: choose preload, retrieve or neither for three real requests and justify each.
  - Section 5: decide what to save to the student's notes and what to drop.
- Capstone (section 6): a worked example for visit one (the student asks about the laser cutter and books Friday), then a faded task for visit two (the student returns): fill in a table of what is in context at the start, what is retrieved from the manual, and what is read from notes. First row done, second row set up, last rows open, each with its rule written beside it (for example "saved between sessions? Only if it will matter at the next visit").
- Every question gets feedback on the right answer and on each tempting wrong one.

## Misconceptions
- **The model remembers earlier steps or earlier chats by itself** (NOTES.md: Riley has only met "model in a loop"; record 0002 says the separate-calls point is unchecked). Section 2 shows each call carries the whole history, and section 5 shows that memory across sessions exists only because the program saves and reloads text.
- **Bigger window means always better: put everything in** (the source's context rot). Sections 2 and 4: more tokens cost more and can bury key facts.
- **Memory is a special place inside the model.** Section 5: it is text in a file, written and read through tool calls the program carries out.
- **Retrieval is the model "looking things up" itself.** Section 4: the program runs a search and puts the result into the context, as with any tool (record 0002).
- **Tokens are the same as words or characters.** Section 1: roughly word fragments; use rough counts only.
- **Save everything for later.** Section 5: saving every line is clutter and reloading costs tokens; save only what will matter next visit.

## Total
30 minutes, 4,500 words (rows sum to 4,500; the accepted range is 2,700 to 6,750).
