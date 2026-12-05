# Notes

## What Riley knows
- Python from classes: functions, lists and dicts, reading JSON, and calling a web API in one class project.
- Has used a chatbot for homework help and report drafts, and has noticed that it can state an outdated fact with confidence.
- A language model takes text in and writes text out, one token at a time, from patterns learned in training (learning record 0001).
- The agent loop at a high level: the model asks for an action, the action is carried out, the result comes back, and this repeats until it is done (learning record 0002).

## What Riley does not know yet
- Has never called a language model from code or written a tool definition.
- Has heard the words "token" and "context window" but cannot say what they limit or why they affect cost.
- Has not met memory, retrieval, workflows versus agents, or multi-agent systems.
- Has no machine-learning background beyond one statistics course.

## Working notes
- Quiz 0001 (the agent loop and tool calling) was taken twice: `submissions/s1.json` on the day of the agent-loop session, and `submissions/s2.json` four days later, from memory, as spaced practice.
  Neither attempt has been graded yet.
- Next in the mission is context and memory, because the makerspace assistant has to answer from long machine manuals and remember each student's training status between visits.
- 2026-12-04: taught O3 (context and memory) in `lessons/0001-context-and-memory.html`, 30 minutes, with quiz 0002 and `cheatsheets/context-and-memory.html`.
  Covered, not yet shown: context window and tokens, stateless calls with the program re-sending history, token cost growth per step, context rot, compaction and tool-result clearing, notes as long-term memory, retrieval up front vs just in time.
  The lesson uses a made-up price of $3 per million input tokens for arithmetic; real prices are on the pricing page in `RESOURCES.md`.
- Misconception ids in use: M1 (a longer prompt is what makes an agent), M3 (assistants automatically remember earlier conversations), M4 (the model runs tools itself), M6 (an agent needs no stopping condition), all from key 0001.
  New with quiz 0002: M7 (a bigger context is always better, so just load the whole document), M8 (the model itself remembers earlier steps of a run; it is not stateless).
  M2 and M5 are not defined in any file; do not reuse those numbers for something new.
- Analogies used so far for O3: site engineer's desk vs filing cabinet (context window), tunnel shift handover log (history re-sent each call), borehole logs indexed by chainage (retrieval).
