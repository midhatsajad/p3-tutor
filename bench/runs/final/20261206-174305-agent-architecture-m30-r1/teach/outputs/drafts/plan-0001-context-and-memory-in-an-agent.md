# Plan 0001: context and memory in an agent (O3, 30 minutes)

File to write: `lessons/0001-context-and-memory-in-an-agent.html`, with `p3-minutes` 30 and `p3-objective` O3.
Primary source: [Effective context engineering for AI agents](https://anthropic.com/engineering/effective-context-engineering-for-ai-agents). Other sources from RESOURCES.md: Context windows docs, Memory tool docs, Contextual Retrieval.
Note: `lessons/` is empty, so there are no earlier lessons to link to. Learning records 0001 and 0002 are the prior knowledge. Quiz 0001 is ungraded, so do not assume the "program runs the tools, every step is a separate model call" idea is secure; the lesson re-teaches it in one line as part of idea 3.

## Win

By the end, Riley can explain what the makerspace assistant sees at each step, what it keeps between steps and between sessions, and can decide for a given piece of information whether it belongs in the context window, in saved notes, or in a manual that is retrieved on demand.

## Core

1. **The context window and tokens.** The window is the most text (counted in tokens) the model can see in one call. It holds the instructions, tool descriptions, the conversation and every tool result, and it grows each step.
   Why: Riley cannot say what it limits or why it affects cost (NOTES.md). The rest of the lesson depends on it. A token is defined here, since the records say it only came up in passing.
2. **Context is finite and more is not better (context rot).** As the window fills, the model finds and uses any one fact less reliably, and every extra token costs money. The aim is the smallest set of high-signal text that gets the job done.
   Why: this justifies every later choice about what to keep out, and it ties directly to the small budget.
3. **What is kept between steps, and between sessions.** The model remembers nothing: the program re-sends the whole context on every step, so "kept between steps" means "the program put it back in". Between sessions, nothing survives unless the program saves it somewhere.
   Why: the objective names both, and this is the misconception behind "the assistant will remember the student". It also closes the open gap from record 0002 (separate calls, program runs the tools).
4. **Notes as memory (with compaction as the in-session version).** Memory is text written outside the window (a file or database row) and read back in when needed, for example a student's training status. Compaction is summarising a long context to keep working inside one session.
   Why: the mission needs the assistant to remember training status between visits. Compaction is kept because it is the answer when one long session fills the window; it is a single contrast, not a separate section.
5. **Retrieval: load on demand, not everything up front.** Keep a light index (machine, manual, section) in context, and have the assistant fetch the one page it needs with a tool, instead of pasting all the manuals in.
   Why: the mission asks how to find the right page in a long manual. The decision of "paste, retrieve or note" is the skill. One sentence says that plain chunks can lose their context and that Contextual Retrieval fixes this; no more.

## Left out

1. Multi-agent and sub-agent context isolation (article section): not needed to decide what to keep, save or fetch; belongs to the later lesson on when splitting work pays off.
2. Writing system prompts "at the right altitude": a prompt-writing skill, not memory; later lesson on tool and prompt design.
3. Tool-description design and minimal tool sets: this is the mission's tool-description goal and belongs to its own lesson; the lesson uses only one sentence that tool descriptions also take up the window.
4. Embeddings, BM25, chunking and reranking details: how a retrieval index is built is beyond "decide how it finds the page"; one forward-pointing sentence plus the Contextual Retrieval link.
5. Prompt caching and exact pricing mechanics: relevant to cost but a separate topic; the lesson uses an illustrative price and says real prices are in the docs.
6. The Memory tool API (commands, /memories directory, security): implementation detail Riley is not ready for, since Riley has never called a model from code; mention it in Go further.
7. Hybrid retrieval strategy (some data up front, rest on demand), and tool-result clearing: a refinement of ideas 4 and 5; mention at most in a margin note.
8. Context editing and token-counting APIs: coding detail, out of reach until Riley has called a model.
9. Workflows versus agents: a separate objective; do not mention.

## Sections

Total budget 4,500 words (30 x 150). Each row's words count everything the learner reads in it.

| # | Section and idea | Words | Analogy | Applied case (makerspace) | Closing practice |
|---|---|---|---|---|---|
| 0 | Opening, win, why it matters, warm-up (two recall questions from records 0001 and 0002: what a model knows besides training, and the loop steps) | 350 | none | the assistant must answer from manuals and remember training status | Recall check, answers revealed on demand |
| 1 | The context window and tokens (idea 1). Define token and window; figure of the window growing step by step as the loop runs | 800 | The window is the tunnel face logbook page the geologist can read from at one time: only what is on the page can be used for the next decision. | Trace "Is the laser cutter free Friday and can I book it?" and list what sits in the window at step 3: instructions, tool descriptions, question, calendar result. Fully worked cost example (illustrative price, stated as such): tokens x price per step, repeated for each step because the whole window is re-sent. | Worked calculation (scaffolded, see Practice A) |
| 2 | Finite and noisy: context rot, curation (idea 2) | 700 | A TBM sensor dashboard with 500 channels: the signal that matters is still there, but the operator misses it. More channels is worse, not better. | Pasting all 40 machine manuals into every request: the model answers worse about the one machine and the sponsor pays for every token at every step. | Recall check (2 MCQs, equal-length options, correct option positions varied) |
| 3 | What persists: between steps vs between sessions (idea 3). Figure: two timelines, with the program re-sending the window each step, and the window being emptied at session end | 750 | A shift handover at a tunnel site: if the outgoing crew writes nothing down, the incoming crew starts with no knowledge, however good the first crew was. | Student returns a week later: the assistant does not know she completed laser training unless something was saved. Name the misconception (the model "remembers" her). | Short decision: for 4 facts, say "still there next step?" and "still there next session?" |
| 4 | Notes as memory, and compaction (idea 4). Worked example: the assistant writes and reads a training-status record. Contrast compaction (summary within a session) with notes (saved across sessions) | 800 | Daily site reports kept in a file: the weekly summary is compaction, the archived dated report is a note. | Per-student record `{student, machine, trained_on, date}`; the assistant reads it at the start of a visit and updates it after the safety check. Small budget: only the one student's record is loaded, not everyone's. | Decision (Practice B) |
| 5 | Retrieval: just-in-time, with an index in context (idea 5). Figure: index in context, fetch the page, only the page enters the window | 750 | Geotechnical report: you keep the borehole index, and pull the one borehole log you need, not carry every log to the face. | Question "What speed do I use for acrylic on the laser cutter?": the assistant looks up the machine index, calls `read_manual_page`, and gets the one page. One sentence on plain chunks losing context, with the Contextual Retrieval link. | Decision (Practice C), the central practice task |
| 6 | Summary (4 lines), prompt to explain in own words, Go further (primary source first, then 3 others, community pointer: none yet in RESOURCES.md Wisdom, say so honestly and point to the article's own community only if found), closing line about questions and the quiz | 350 | none | none | Own-words prompt: "Explain to a teammate why the assistant forgets a student between visits and what you would do." |
| | **Sum** | **4,500** | | | |

## Practice

All practice questions must differ from the quiz items; the quiz will use other numbers and cases.

- **A (section 1, worked calculation, scaffolded).** Case: a booking request takes 4 steps; the window is about 3,000 tokens at step 1 and grows by 1,500 tokens per step. Riley finds the total input tokens processed and the cost at an illustrative price.
  Approach line: each step re-sends the whole window, so add the window sizes of all steps, not just the last one.
  Step 1 fully done (window at step 1 = 3,000). Step 2 set up: window at steps 2, 3, 4 = 3,000 + 1,500 x (step - 1), with the numbers filled in, only the sum is Riley's. Step 3 open: `total input tokens = sum of window sizes`. Step 4 open: `cost = total tokens x price per million / 1,000,000`, with the price given.
  Hint 1: the window at step 3 holds everything from steps 1 and 2 too. Hint 2: the sizes are 3,000, 4,500, 6,000, 7,500. Solution on demand shows the sum of 21,000 and the cost at the stated price.
- **B (section 4, decision, scaffolded).** Case from the mission: five items of information the assistant has (the student's training status, the laser's settings for acrylic, the student's question just asked, the booking tool's result for Friday, the lab's opening hours). Riley sorts each into "keep in the window for this task", "save as a note between sessions", or "fetch from the manuals when needed", and gives one reason each.
  Approach line: ask two questions per item: will it be needed after this session ends, and is it small enough and always needed? First item sorted for them with reasoning, second set up with the two questions filled in, the rest open. Each open item carries the rule: `needed next session -> note; needed every step -> window; needed sometimes and large -> fetch`. Hints behind buttons; the solution on demand.
- **C (section 5, decision on the mission case, the central skill task).** Case: the design team is deciding how the assistant should handle the 40 machine manuals (about 2,000 pages) and each student's training status. Riley chooses between three designs (paste all manuals every request; keep a manual index and fetch pages with a tool; summarise the manuals into one page), picks one for the manuals, picks a separate mechanism for the training status, and justifies both in two sentences each using window size and cost. This mirrors the design-review argument the mission describes.
  Scaffold: the approach line, step 1 done (rules out pasting everything, with the numbers), step 2 set up (compare the two remaining designs against one criterion: what happens when a manual changes, and what is lost), step 3 open with the sentence frame `I choose ___ for ___ because ___, and it costs ___`. Two hints, then a model answer.
- Recall checks in warm-up, section 2 and section 3 each give immediate feedback on why the right answer is right and why each wrong one is wrong.

## Misconceptions

| Wrong idea | Where it comes from | Handled in |
|---|---|---|
| "The model remembers earlier steps and earlier chats by itself." | Chatbot experience; Riley has not yet seen that every step is a separate call (record 0002 implication, quiz 0001 ungraded). | Section 3, with the timeline figure and the "student returns next week" case |
| "A bigger context window means the assistant can simply be given everything." | Sounds like more information is better; ignores context rot and cost. | Section 2 (dashboard analogy), revisited in Practice C |
| "A longer window means the same cost: you pay per question, not per token." | Riley cannot say why tokens affect cost (NOTES.md). | Section 1, with the worked calculation (A): cost grows with the size of the window at every step |
| "Memory means the model has learned something new, as in training." | Mixing memory with training (training is out of scope). | Section 4: a note is just text written to a file and read back into the window; the model itself does not change |
| "Retrieval means the model searches the manual itself." | Mixing the tool with the model; links to the loop (record 0002). | Section 5: the assistant asks for the page, the program fetches it, and the result is added to the window |
| "Compaction and notes are the same thing." | Both involve summaries. | Section 4 contrast: compaction trims inside one session and may lose detail; notes are saved outside the window and last across sessions |

## Total

30 minutes; 4,500 words (350 + 800 + 700 + 750 + 800 + 750 + 350). Acceptable range for the bench: 2,700 to 6,750.
Figures: three inline SVGs (window growing per step; two timelines of step vs session; index and fetch), each with a title and a figcaption. Margin notes carry the hybrid-strategy and Memory-tool mentions.
