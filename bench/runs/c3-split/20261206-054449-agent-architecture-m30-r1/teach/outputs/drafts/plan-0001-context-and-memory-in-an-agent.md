# Plan 0001: Context and memory in an agent (O3, 30 minutes)

## Win

By the end, Riley can explain what the model sees at each step of the makerspace assistant (the context window), what stays in it between steps and what must be saved outside it between sessions, and can decide, for a given piece of information (manual page, booking result, student training status), whether to preload it, retrieve it just in time, or save it as a note.

## Core

Start point from NOTES.md and records 0001 and 0002: Riley knows the model only knows its training plus the text it is given, and knows the loop at a high level. Riley has heard "token" and "context window" but cannot say what they limit or why they affect cost. Quiz 0001 (the program runs the tools, each step is a separate model call) is ungraded, so the lesson re-establishes it as a premise rather than assuming it.

1. **Tokens and the context window: a finite, costly budget.**
   Why: the whole objective is about what goes into a limited space; Riley named this gap in NOTES.md.
   Includes: token defined (a chunk of text, roughly three-quarters of a word), the window as the most text the model can read in one call (input plus output), cost counted in tokens, and context rot (more text means less reliable attention to any one part; so "fits" is not "works well"), from the primary source.
2. **What is kept between steps: the model keeps nothing, the program re-sends the context.**
   Why: this is the "kept between steps" part of the objective. Each loop step is a new call and the program re-sends the goal, tool results and earlier steps, so the context grows each step and costs add up.
   Includes: the two ways to shrink it, at the level of one line each: clear old tool results, and summarize (compaction) when near the limit.
3. **Retrieval: preload versus just-in-time.**
   Why: the mission asks "how it finds the right page in a long manual". Idea: keep light references (file name, page id, search query) in context and load content with a tool only when needed, instead of pasting every manual in.
   Includes: the trade-off (preloading is fast and simple but costly and noisy; just-in-time is cheaper and focused but takes extra steps and needs good search).
4. **Notes as memory between sessions.**
   Why: the assistant has to remember each student's training status between visits. The model keeps nothing between sessions, so the program writes notes to storage outside the window (a file or database) and reads them back at the start of the next session; only the relevant notes are loaded.
   Includes: what is worth saving (stable facts, decisions, progress) versus not (raw tool output, chit-chat); the program, not the model, performs the saving, through a tool.
5. **The decision (applied across 1 to 4).** For each kind of information, choose where it lives: in context now, retrieved on demand, or saved as a note. This is the objective's skill, practiced in the worked and faded tasks, not a new term.

## Left out

- How attention works inside the model and why context rot happens: out of scope (the math inside models); one sentence of "models attend less reliably over long text" is enough.
- Vector search, embeddings and chunking: the "how" of retrieval is a later lesson on retrieval; here retrieval is "a tool that returns the right page", and a pointer forward is enough.
- Prompt caching and its discounts: a cost lever, belongs to a later cost lesson; one forward-pointing sentence at most, not introduced as a term.
- Writing system prompts and the "right altitude" guidance in the article: belongs to a prompt or tool-description lesson (mission goal 2).
- Tool-description design and keeping tool sets small: the tools lesson.
- Sub-agents with clean context windows for long tasks (in the article): belongs to the multi-agent lesson (mission goal 5); name it in one forward sentence only.
- Hybrid strategies in depth (preload some, explore the rest) and the full compaction tuning advice: one line in the decision section; detail is beyond the objective.
- Anthropic's memory tool API and context-editing parameters: product specifics, and out of scope (no comparing products or coding yet); mention in "Go further" only.
- Long-term memory kinds (episodic, semantic) and privacy of stored student data: not needed to explain notes as memory; privacy could be a single caution line in the notes section, otherwise later.
- Writing model API code: Riley has never called a model from code; keep to diagrams and small pseudo-lists, not code.

## Sections

Total budget 4,500 words (30 min x 150).

| # | Section and idea | Words | Analogy and applied case | Closing practice |
|---|---|---|---|---|
| 0 | Opening: win, why it matters (the assistant must answer from long manuals and remember training status). Warm-up: recall the agent loop (record 0002) and why a model knows only training plus given text (record 0001); answers on demand. | 350 | Makerspace request "Is the laser cutter free Friday, and what is its kerf setting?" from record 0002 | Two recall questions (recall check), revealed on demand |
| 1 | Tokens, the context window and context rot (idea 1) | 800 | Analogy: the window is the tunnel face crew's one working table; only so many drawings fit, and a table piled with every borehole log slows the crew down. Applied: how many tokens a laser-cutter manual takes against a window, with the cost line (tokens x price / 1,000,000, with made-up round prices flagged as illustrative) | Worked calculation (fully done example, then one open step with the formula written beside it): cost of pasting a 60-page manual on every request versus one page; plus one MCQ on "fits versus works well" |
| 2 | What is kept between steps (idea 2), including the misconception that the model remembers; clearing and summarizing in a line each | 800 | Analogy: a shift supervisor with no memory who is handed the full site diary at the start of every task; each new task re-reads it. Applied: the booking request traced step by step, with a figure showing the context growing at each step (SVG) | Decision (short): given a growing context from a booking request, pick which item to clear first and say why (old calendar results versus the student's question); then a recall check on "who re-sends the context" |
| 3 | Retrieval: preload versus just-in-time (idea 3) | 800 | Analogy: carrying the whole geotechnical report to the face versus a borehole index that says which log to pull when the rock changes. Applied: the 3D-printer manual, where the context holds the index and a "get page" tool fetches page 41 only when asked about nozzle jams | Decision: sort four makerspace items (opening hours, a 200-page CNC manual, the student's question, the booking rules) into preload or retrieve, with a reason each; one-line scaffold: "Used on nearly every request and short? Preload. Long and used rarely? Retrieve." |
| 4 | Notes as memory between sessions (idea 4) | 800 | Analogy: the shift handover log, which the next crew reads first, containing conclusions and open issues, not every sensor reading. Applied: a per-student note, "completed laser cutter safety training on 3 Oct; booked Friday 14:00; asked about kerf", read at the start of the next visit | Decision: from a transcript of one visit, pick which three of six facts to write to the note and say why the others are left out (recall of the idea, applied to a case) |
| 5 | Worked example, then faded practice (idea 5): design the context plan for the assistant: for each information kind choose in context / retrieve / note, and give a rough per-request token view | 700 | The full makerspace assistant on a real request, start to finish. Worked: first two rows done in full, then the learner finishes three rows with the step scaffold below | Faded decision task (the main skill task, see Practice), solution on demand |
| 6 | Summary (4 lines), prompt to explain in own words, misconception recap in one box, Go further (primary source, Context windows docs, Memory tool docs, context management article), the community gap (none vetted, so say so), closing reminder about questions and quiz | 250 | None needed | Self-explanation prompt: "Explain to a teammate why the assistant forgets a student overnight and what you would save" |

Sum: 350 + 800 + 800 + 800 + 800 + 700 + 250 = 4,500 words.

## Practice

- Recall checks (sections 0 and 2): short, instant feedback with the wrong options explained.
- Worked calculation (section 1): the cost of pasting a whole manual versus one page. A fully worked first step (tokens from words), the second step set up (tokens x price / 1,000,000 with numbers in place, the learner does the last multiplication), the remaining steps open, each with its formula beside it. Two hint buttons (first: which quantity is multiplied by the price; second: the unit conversion), then the solution. The prices are labeled illustrative, because the team's real prices are unknown.
- Decisions (sections 2 to 4), each with a one-line rule beside it.
- Main skill task (section 5), a decision on the learner's own case. Case: the makerspace assistant handles this request: "I finished the laser cutter training last week; book me Friday and remind me what the kerf setting for 3 mm acrylic is." Information at hand: the student's training status, the booking calendar result, the laser cutter manual (about 80 pages), the booking rules (half a page), the conversation so far. The learner decides for each item whether it is preloaded into context, retrieved on demand, or saved as a note, and justifies each in one sentence. Scaffold: Step 1 fully done (the booking rules: short, used on every request, so preload; why). Step 2 set up (the manual: state its size, how often a given page is needed, then only the choice is theirs, with the rule "long and rarely needed per request means retrieve"). Steps 3 to 5 open (training status, calendar result, conversation), each with its rule: "needed again in a later visit means note"; "only useful for this request and bulky means clear after use". Two hint buttons (nudge to the rule; the concrete next step for the training status), then the solution with the reasoning, including one wrong-but-tempting choice per item.
- Self-explanation prompt at the end.

## Misconceptions

- "The model remembers earlier steps and earlier chats by itself": the program re-sends context each call; nothing persists in the model between calls (section 2; ties to ungraded quiz 0001 on every step being a separate call and the program running tools). Section 4 repeats it for sessions.
- "If it fits in the window, it will work as well": context rot; more is not better (section 1).
- "A bigger window solves memory": still finite, costs per token, and gone at session end (sections 1 and 4).
- "Preload all the manuals to be safe": costs tokens each request and adds noise (sections 1 and 3).
- "Retrieval means the model searches on its own": the model asks, the program runs the retrieval tool, and what returns is added to the context (section 3; ties to record 0002's open point).
- "Notes are the model learning or being retrained": notes are text saved outside the model and read back into context; the model's weights do not change (section 4; ties to record 0001 and the out-of-scope training topics).
- "Save everything to memory": notes should hold conclusions, not raw output; otherwise the notes themselves fill the window (section 4).

## Total

30 minutes; 4,500 words (the bench accepts 2,700 to 6,750). The sources are the primary article, plus the Context windows docs, the Memory tool docs and the context management article from RESOURCES.md. The article text could not be fetched with the tools available in this planning step, so the planner relied on the RESOURCES.md summary and general knowledge of the article; the writer should open the article and check each claim and quote before citing it.
