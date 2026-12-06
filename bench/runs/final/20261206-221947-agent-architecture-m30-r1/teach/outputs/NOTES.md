# Notes

## What Riley knows
- Python from classes: functions, lists and dicts, reading JSON, and calling a web API in one class project.
- Has used a chatbot for homework help and report drafts, and has noticed that it can state an outdated fact with confidence.
- A language model takes text in and writes text out, one token at a time, from patterns learned in training (learning record 0001).
- The agent loop at a high level: the model asks for an action, the action is carried out, the result comes back, and this repeats until it is done (learning record 0002).

## What Riley does not know yet
- Has never called a language model from code or written a tool definition.
- Has not been checked on context and memory (lesson 0001 covers it; quiz 0002 is ready, nothing graded).
- Has not met workflows versus agents, or multi-agent systems.
- Has no machine-learning background beyond one statistics course.

## Working notes
- Quiz 0001 (the agent loop and tool calling) was taken twice: `submissions/s1.json` on the day of the agent-loop session, and `submissions/s2.json` four days later, from memory, as spaced practice.
  Neither attempt has been graded yet.
- Lesson 0001 (`lessons/0001-context-and-memory-in-an-agent.html`, O3, 30 minutes) covers the context window, history between steps, notes between sessions and retrieval. Quiz 0002 and its key are ready.
- Lesson 0001's warm-up asks Riley to re-check that the program runs tools and every step is a separate model call; that point from record 0002 is still unchecked until quiz 0001 is graded.
- Riley relates to tunnelling and geotechnics analogies; lesson 0001 uses the site engineer's desk, shift log and borehole log.
- Next in the mission: workflows versus agents, then tool descriptions, then multi-agent trade-offs. Prompt caching and how search finds the right chunk (embeddings, BM25) were deferred as later cost and retrieval lessons.
- No community for agent builders has been vetted yet (see `RESOURCES.md` gaps).
