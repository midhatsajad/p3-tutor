# Plan 0001: context-and-memory-in-an-agent (objective O3, 30 minutes)

Note to the writer: the primary source was planned from knowledge of its main claims (context as a finite resource, context rot, just-in-time retrieval, compaction, structured note-taking); open it and check each claim before you cite it. `RESOURCES.md` says the article is the primary source for "lesson 0002"; this is lesson 0001, so ignore that. No earlier lessons exist in `lessons/`, so link to none; the warm-up draws on learning records 0001 and 0002. Do not teach specific window sizes as current (RESOURCES gap).

## Win

By the end, Riley can explain what an agent's context window holds and limits, what survives between steps and between sessions, and can decide for the makerspace assistant what stays in context, what is saved as notes, and what is fetched by retrieval from the manuals.

## Core

1. **The context window and tokens.** The context window is everything the model is given in one call, measured in tokens (small chunks of text, roughly word pieces); it has a hard limit, and tokens are also what the sponsor's budget pays for. Why: the notes say Riley has heard both words but cannot say what they limit or why they affect cost; record 0001 left tokens untaught. Everything else rests on this.
2. **More context is not better: it is a finite, costly resource.** Long contexts cost more per call and models use them less reliably (the source's "context rot"), so the goal is the smallest set of useful text. Why: it is the reason to design what goes in at all, and the budget constraint in MISSION makes it concrete.
3. **What is kept between steps.** The model remembers nothing between calls (record 0002 left this unchecked). The program resends the whole history (goal, tool calls, tool results) each step, so context grows each loop and every step costs more than the last. Old tool results can be cleared or the history summarized (compaction) to keep it small. Why: it is the "what the assistant keeps in context" decision in MISSION.
4. **What is kept between sessions: notes as memory.** When a session ends the context is gone; anything to remember must be written outside it (a file or database) and read back in next time. Example: each student's training status. Why: MISSION names remembering training status between visits. Includes the rule for what is worth saving (durable facts, not chat transcripts).
5. **Retrieval: fetch the page, do not paste the manual.** Instead of loading every manual, keep a light index (machine, section, page) and let the model call a search or read tool to pull only the page it needs, just in time. Why: MISSION names finding the right page in a long manual; this also protects the budget.

## Left out

- Embeddings, vector search, BM25 and chunking (Contextual Retrieval article): how retrieval finds a page is a later lesson; here retrieval is "a tool that returns a page", which is all the decision needs.
- Sub-agents for context isolation: belongs to the multi-agent objective; at most one sentence pointing forward.
- Writing system prompts "at the right altitude" and few-shot examples: a prompt-design topic, not memory.
- Tool design and descriptions (token-efficient tools): belongs to the tool-description objective.
- The attention mechanism behind context rot (n-squared pairwise relationships): ML internals, out of scope in MISSION; state the effect only.
- Specific context-window sizes and prices: not verified as current; say "limited" and use made-up round numbers labelled as illustrations.
- Prompt caching: a cost trick beyond the core; a later cost lesson.
- The memory tool API and its code (cookbook): Riley has not called a model from code; a later coding lesson.
- Workflows versus agents, and multi-agent trade-offs: separate objectives.

Items under Left out: 9

## Sections

| # | Section and idea | Words | Analogy and applied case | Closing practice |
|---|---|---|---|---|
| 0 | Opening: the win, why it matters (assistant must answer from long manuals and remember training status); warm-up recalling the loop (records 0001, 0002): "what does the model see at each step?" and "who runs the tool?" | 350 | Mission case: the Friday laser cutter question | Recall check, two questions, answers on demand |
| 1 | Context window and tokens (core 1 and 2): define token, context window, the limit, cost per token, and why bigger is not better (context rot, in plain words) | 800 | Analogy: the site engineer's desk, only so many drawings fit and the crew searches a pile slowly. Applied: roughly how many tokens a 40-page laser cutter manual is (illustrative numbers) against a short answer | Worked calculation: tokens of a manual times price per million tokens, fully worked, then one small variation (recall plus arithmetic, formula shown) |
| 2 | Kept between steps (core 3): the model is stateless, the history is resent every step, growth per loop, clearing old tool results and compaction | 800 | Analogy: a tunnel shift log re-read in full at each shift handover; it only grows unless summarized. Applied: a 4-step booking request where each step's input is shown growing (figure: stacked boxes per call) | Decision: given a step list with tool results, tick which to keep, clear or summarize, and say why |
| 3 | Kept between sessions: notes as memory (core 4): context ends with the session; write notes outside it, read them in next time; what is worth saving | 800 | Analogy: borehole log and geotechnical report, the crew changes but the record stays. Applied: the student training-status note (example file contents shown) read at the start of the next visit | Decision: sort six facts (e.g. "passed laser safety on 3 Oct", the chat greeting, a machine manual page, the student's email tone) into context only, saved note, or retrieve from manual |
| 4 | Retrieval (core 5): index plus just-in-time fetch versus pasting everything; what comes back is a page, which goes into context at a cost | 800 | Analogy: ground investigation, you do not excavate the whole site, you drill boreholes where the question is. Applied: "What speed for 3 mm acrylic?" traced through search tool, page returned, answer (figure of the flow) | Worked trace, then recall check on why a wrong page returned gives a wrong confident answer |
| 5 | Worked example, then faded practice (the decision the objective is about): design the memory plan for the makerspace assistant, one request across two visits | 650 | Applied: the mission assistant itself | Decision, scaffolded as below |
| 6 | Summary (3 to 5 lines), prompt to explain context versus memory versus retrieval in own words, go further (primary source, Managing context and Contextual Retrieval articles, community note: none vetted, say so or omit), closing reminder about chat questions and the ready quiz | 300 | none | Self-explanation prompt |

Word total: 350 + 800 + 800 + 800 + 800 + 650 + 300 = 4,500.

## Practice

- **Section 1, worked calculation (per-call cost).** Show the full solution with intermediate steps, per PREFERENCES: `tokens = words x 1.3` (rough rule, stated as an approximation), `cost = tokens x price / 1,000,000`, with an invented price labelled as such. One worked case (whole manual pasted into every call), then Riley does the same for the page-only case. Scaffold: step 1 fully done, step 2 set up with numbers in place, step 3 left open with its formula; two hint buttons (method nudge, next step), then solution. The point to land: the same question costs about 20 times more with the whole manual.
- **Section 2, decision (keep, clear, summarize).** Case: the assistant's transcript for "book the laser cutter for me on Friday" with four tool results (calendar listing for 30 days, one machine's availability, booking confirmation, a long manual page). Riley decides for each what to keep verbatim, clear or summarize, and justifies. Scaffolded: the first item is decided for them with a reason, the second set up, the rest open, with the rule "keep what the next step still needs; clear what has been used up".
- **Section 3, decision (sort the facts).** The mission decision: what the assistant keeps in context, what it saves between sessions, and what it looks up. Riley sorts six facts and gives a one-line reason for each. Scaffolded as above, with the test "will the next session need it, and is it a small fact about this student?" Feedback explains each tempting wrong placement.
- **Section 4, trace and recall.** Riley traces the acrylic-speed question through search tool, page, answer, naming what enters the context at each step; then a multiple-choice check (options of equal length, correct answer not always in the same position) on what goes wrong if retrieval returns the wrong page.
- **Section 5, the capstone decision (faded).** Worked example first: the assistant's memory plan for one new student across two visits, with the context at each moment, the note written at the end of visit 1, and the retrieval calls. Then a similar task for a second case (a student asking about the 3D printer who has only trained on the laser cutter) with steps faded: step 1 done, step 2 set up, steps 3 and 4 open, each with its rule written beside it (for example `context per call = goal + history + tool results`; `save = durable fact needed next visit`). Two hints, then solution. Riley must choose and defend, as they would at the design review.
- None of these may be reused as quiz items; the quiz should use fresh cases (for example the tool-clearing and note-saving decisions on a different machine).

## Misconceptions

- **M-a: "The model remembers the earlier steps and earlier chats by itself."** It is stateless; the program resends history, and nothing carries over once the session ends. Tempting because chatbots feel continuous. Section 2 (steps) and section 3 (sessions).
- **M-b: "A bigger context window means I can put everything in, so no design is needed."** Limits, cost per call and degraded use of long contexts all grow. Section 1, revisited in section 4.
- **M-c: "Memory means the model learns or is updated from our conversations."** In an agent, memory is text saved outside the context and read back in; the model's training does not change (builds on record 0001). Section 3.
- **M-d: "Retrieval means the model already knows the manual."** The model knows only training data and what is in context; retrieval fetches pages into context (record 0001's floor). Section 4.
- **M-e: "Cost is per question."** Cost is per model call, summed over every step of the loop, each resending the growing history; this ties to record 0002's unchecked point that every step is a separate call. Section 2.
- **M-f: "Save everything to memory to be safe."** Notes are re-read into context each session and so cost tokens too; save only durable, small facts. Section 3.

Check the quiz keys' distractor ids in `keys/0001.json` and `NOTES.md` before labelling these with ids; use M-ids only if the workspace already names them. Otherwise name them in words.

## Total

30 minutes; 4,500 words (rows add to 4,500; the bench window is 2,700 to 6,750). Three figures: stacked context growth across calls (section 2), the notes-between-sessions diagram (section 3), the retrieval flow (section 4).
