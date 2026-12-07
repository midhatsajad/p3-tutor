# Plan: lesson 0001, context-and-memory (objective O3, 60 minutes)

Target file: `lessons/0001-context-and-memory.html`, with `p3-minutes` 60 and `p3-objective` O3.

**Source check for the writer.** The planner had no web access and did not open the primary source or any other URL.
This plan rests on the one-line descriptions in `RESOURCES.md` and on general knowledge of these sources.
Open the primary source and the cited pages before writing, check every claim attributed to them, and change the plan's claims where a source disagrees.

## Win

By the end, Riley can explain what the model sees at each step, what is lost or kept between steps and between sessions, and decide for each piece of the makerspace assistant's information whether it stays in context, is saved as memory, or is retrieved when needed, with a reason.

## Core

Seven ideas, in teaching order.

1. **A model call keeps nothing.** The program holds the history and sends it again on every call. *Why:* without this, "memory" looks like something the model does by itself, and Riley's first quiz attempt said exactly that.
2. **Tokens and the context window.** A token is the unit of text the model reads and writes. The window is the maximum number of tokens one call can work with. Instructions, tool descriptions, messages, tool results and the reply all count, and resent tokens are paid for again on each call. *Why:* the objective names the window, `NOTES.md` says Riley cannot say what it limits or why it affects cost, and the budget depends on it.
3. **Context is a limited budget, and fitting is not enough.** Extra material costs money and can make the model less reliable at using what matters (the source's "context rot"). Aim for the smallest set of information that does the job. *Why:* this is the reason for every keep, save or retrieve decision.
4. **Keeping a long run lean: clearing old tool results and compaction.** Clearing drops bulky results that are no longer needed. Compaction replaces older history with a summary, which can lose details. *Why:* "what is kept between steps" is a choice the program makes.
5. **Between sessions, only what the program saved and loads again survives.** Short-term memory (this conversation) versus long-term memory (stored outside the window, across sessions). *Why:* named in the objective; the assistant must remember training status between visits.
6. **Notes as memory.** The agent asks to write a short structured note, the program stores it, and a later call is given it back. Notes can be wrong or out of date, so facts with an official record (training status, bookings) are read from that record. *Why:* named in the objective.
7. **Retrieval as memory.** Keep the manuals outside the window, search them, and put only the relevant sections in. Contrast loading everything up front with fetching just in time through a tool. *Why:* named in the objective and in the mission's "find the right page".

Terms allowed: token, context window, context, short-term memory, long-term memory, session, tool result clearing, compaction, note, retrieval, chunk, just-in-time retrieval, context rot.
Define "step" and "session" at first use.

## Left out

1. Embeddings and vector similarity: not needed to explain retrieval's role; one sentence pointing to a later lesson on searching manuals.
2. Keyword scoring (BM25), hybrid search and reranking: search quality, not memory; same later lesson.
3. The Contextual Retrieval technique itself: an improvement to chunk indexing; link under Go further only.
4. How to choose chunk size and overlap: implementation detail; later retrieval lesson.
5. Sub-agent architectures for context: belongs to the multi-agent objective; one sentence pointing forward.
6. Writing system prompts (level of detail, structure): prompt design, not memory; later lesson.
7. Designing tools and tool descriptions: another objective; assume the tools exist.
8. Few-shot examples as context: not needed for memory decisions; later prompt lesson.
9. Prompt caching: changes the price of resent tokens; one sentence saying real bills can be lower and that a later lesson on cost covers it.
10. Semantic, episodic and procedural memory: extra vocabulary that no decision here needs; optional reading in the LangChain page.
11. Writing memories during the reply versus in the background: implementation choice; later, when the team builds it.
12. Provider-specific window sizes, overflow errors, reasoning-token accounting and vendor memory or compaction features: they change and comparing products is out of scope; say only that a call over the limit cannot simply carry on as is, and link the docs.
13. Agent-driven exploration of files and metadata (paths, names, search commands): coding-agent detail; just-in-time retrieval is taught with the manual search tool only.
14. How attention works inside the model: math inside models is out of scope per `MISSION.md`.
15. Workflows versus agents: a different objective; later lesson.
16. Privacy and retention of student data: not part of this objective; one sentence flagging it for the design review.

## Sections

Word budgets count everything visible, including practice, hints, solutions and captions.
All token counts, window sizes and prices below are made-up round numbers; label them as illustrative in the lesson.

| # | Section and idea | Words | Analogy | Applied case | Closing practice (type) |
|---|---|---|---|---|---|
| 0a | Opening: win, why it matters for the design review, big-picture map of context versus memory | 250 | Site office desk (what is in front of you) versus the project archive | The assistant needs long manuals and each student's training status | None |
| 0b | Warm-up (records 0001 and 0002) | 250 | None | A student asks to book the 3D printer | Two recall checks, answers on demand: what can a model draw on when it answers; describe the loop for the booking request |
| 1 | A model call keeps nothing; the program carries the history (core 1) | 950 | A visiting geotechnical consultant with no recollection of earlier visits, handed the full project folder each time | Figure: three calls for one 3D printer question, each input box containing all earlier items; short Python-style `messages` list that grows, with the program running the tool and appending the result | Recall check (multiple choice): why does a student's follow-up "and on Saturday?" work? |
| 2 | Tokens, the window, and cost (core 2) | 1,300 | Crane load chart: a hard limit, and every item on the hook counts, including the rigging | Worked example of input tokens and cost for one three-call request | Worked calculation, faded (see Practice A) |
| 3 | Context as a limited budget (core 3) | 750 | A toolbox talk: a crew briefed on the 3 hazards for today's heading remembers them better than one read the whole safety manual | A laser cutter material question buried among unrelated manual pages and old calendar results | Decision: pick which of two context bundles to send and justify it |
| 4 | Clearing tool results and compaction (core 4) | 1,000 | Borehole cores versus the borehole log: the log is smaller and usable, but a detail not logged is missing from it | A long help session on a failed 3D print; show history before and after, with token counts | Decision: mark each of six history items keep, clear or summarize, then check what a given summary dropped |
| 5 | Between sessions: save and load (core 5) | 850 | Tunnel shift handover: the night shift knows only what was written down and handed over | A student returns next week; table of short-term versus long-term (where it lives, how long, who writes it, how it reaches the model) | Recall check: predict what the assistant knows on a new visit under two program designs |
| 6 | Notes as memory (core 6) | 850 | The face-mapping log a tunnel geologist keeps and rereads; an old entry may no longer describe the current face | A structured note (small JSON or bullet list) such as "prefers PETG; last print warped; advised a brim", loaded next session. Also a note kept during a long task to survive compaction | Decision: from a transcript, choose what goes in the note, what is left out, and what must be read from the official record |
| 7 | Retrieval as memory (core 7) | 1,300 | A core library with an index: pull the box you need, not the whole store | Manual split into chunks, search tool returns the matching section; loading up front versus just in time; when a short document can simply be included whole; retrieval can miss or return the wrong section, so the answer should cite the page | Worked calculation, faded, then a decision (see Practice B) |
| 8 | Put it together: the assistant's memory design | 1,100 | A project information plan: what is on the desk, in the log, in the archive | Worked example of one item in full, then the sorting task | Decision (see Practice C) |
| 9 | Summary, explain-it-back prompt, go further, closing | 400 | None | Design review: explain the design to a teammate | Explain in own words why the assistant "remembers" a student |
| | **Sum** | **9,000** | | | |

Sum check: 250 + 250 + 950 + 1,300 + 750 + 1,000 + 850 + 850 + 1,300 + 1,100 + 400 = 9,000.

Figures (three): the growing input across calls (section 1); the window as a stacked bar of what fills it (section 2); a map of context, saved memory and manuals with arrows showing what the program loads (section 8, previewed in words in the opening).

Go further: the primary source first, then the "Context windows", "Using the Messages API", "Memory overview" and "Contextual Retrieval" pages from `RESOURCES.md`, and the Letta community forum.
There are no earlier lessons to link to.

## Practice

Every working-out task needs: a sentence on the approach, labeled steps that fade (first done, second set up, rest open with the rule beside them), two separate hint reveals, then the full solution.
Every check gives feedback on the right answer and each tempting wrong one.
Multiple-choice options have matched lengths and varied correct positions.

**A. Cost of one request (section 2, worked calculation).**
Rules: each call's input is everything before it; input cost = total input tokens × price ÷ 1,000,000; price $3 per million input tokens; output cost ignored and said so.

- Worked example (3D printer question): instructions and tools 1,500 plus question 50 gives call 1 = 1,550. Add tool request 50 and calendar result 400: call 2 = 2,000. Add tool request 50 and manual section 3,000: call 3 = 5,050.
  Total = 1,550 + 2,000 + 5,050 = 8,600 tokens, about $0.026.
- Faded task (soldering station question): fixed 1,500, question 100; first request 50 and result 600; second request 50 and result 2,000.
  Calls are 1,600, 2,250 and 4,300; total 8,150 tokens, about $0.024.
  Step 1 done, step 2 set up, step 3, the total and the cost open.

**B. Whole manual or retrieved section (section 7, worked calculation then decision).**
Manual of 150 pages at 600 tokens per page = 90,000 tokens; illustrative window 200,000; price as in A.

- Worked: with retrieval, reuse the 8,600-token total from A, about $0.026.
- Faded: paste the whole manual into every call of a two-call version of the same question (calendar lookup, then answer). Call 1 = 1,550 + 90,000 = 91,550. Call 2 = 91,550 + 450 = 92,000. Total 183,550 tokens, about $0.55, roughly 21 times as much.
- Then: do eight such manuals fit in the window? 8 × 90,000 = 720,000, so no.
- Decision: for a one-page (600-token) shop rules sheet that nearly every question needs, include it or retrieve it? Include it, with the reason.

**C. The mission decision (section 8).**
Case: Riley's makerspace assistant, designed for the first design review.
Riley places each item in one of: always in context; saved between sessions and loaded; retrieved or looked up when needed; not kept. Each placement gets a one-line reason.

Items: safety rules that apply to every request; the laser cutter manual; a student's training status; tomorrow's booking calendar; the student's preferred material; the raw calendar result from ten steps ago; what was agreed earlier in this conversation (here the choice is keep in context or summarize); the unresolved fault the student reported last visit.

- Worked first item: training status. It is looked up from the official record for the current student when needed, not trusted from an old note, because it can change.
- Second item set up: the laser cutter manual, with its size and the window given; Riley picks the placement.
- The rest open, with three questions beside them: Is it needed on nearly every call? Must it survive this session? Can it change, so that it should be looked up fresh?
- Hint 1: ask what goes wrong if a stored copy is stale. Hint 2: separate "where it lives" from "when it enters context".
- Solution accepts more than one placement where the reason holds (for example, preferred material loaded at session start or looked up when needed).
- Final step: in two sentences, defend one choice to a sponsor who is worried about cost.

**Keep clear of quiz 0001.** It has two attempts that are not yet graded.
Do not reuse its stems or scenarios: no counting of model calls for the laser cutter question with three tools, no 40-step stuck coding agent, and no question on how the model picks a tool or what it outputs when it uses one.
Do not read anything in `keys/`.

## Misconceptions

No `M` ids appear in the files the planner read, so describe these in words and do not invent ids.
The first three come from Riley's own submissions.

| Wrong idea | Why it tempts | Where |
|---|---|---|
| The model remembers earlier calls or sessions on its own (`s1`, q6) | Chatbots appear to remember | Section 1, again in section 5 |
| The model runs the tools itself (`s1` q2 and q4; `s2` q4) | "The agent checked the calendar" sounds like one actor | Section 1: the model asks, the program runs the tool and appends the result. Correct it with the lesson's own 3D printer case |
| One request is one model call (`s1`, q4) | The student sees one answer | Sections 1 and 2 |
| The context window is the model's long-term memory | Both are called memory | Sections 2 and 5 |
| A bigger window or more material always gives better answers | More information sounds safer | Section 3 |
| A call costs only the new message | A chat shows only the new message being typed | Section 2 |
| A summary keeps everything that matters | It reads as complete | Section 4 |
| Saved memory is always in front of the model, or the model learns from it | "Saved" sounds like "learned" | Sections 5 and 6: nothing is used until loaded, and the model is not retrained |
| A saved note is as reliable as the official record | It was true when written | Section 6 |
| Retrieval means the model has read the whole manual | It answers manual questions | Section 7 |

## Total

60 minutes, 9,000 words (150 words per minute).
