# Notes

## What Riley knows
- Python from classes: functions, lists and dicts, reading JSON, and calling a web API in one class project.
- Has used a chatbot for homework help and report drafts, and has noticed that it can state an outdated fact with confidence.
- A language model takes text in and writes text out, one token at a time, from patterns learned in training (learning record 0001).
- The agent loop at a high level: the model asks for an action, the action is carried out, the result comes back, and this repeats until it is done (learning record 0002).

- What makes a system an agent (the loop), that an agent needs a stopping condition such as a step limit, and that the model chooses tools from their names and descriptions (quiz 0001, s1).

## What Riley does not know yet
- Open misconception M4 (the model runs tools itself): in quiz 0001 s1 Riley said the model opens the booking system and runs three tools inside one call, so they counted 1 model call instead of 4 (learning record 0003).
- Open misconception M3 (memory between sessions is automatic): s1 q6 claimed the model remembers earlier tool choices on its own.
- Does not yet see that each tool result triggers a new model call (s1 q5 gave only "sends it back").
- Has never called a language model from code or written a tool definition.
- Has heard the words "token" and "context window" but cannot say what they limit or why they affect cost.
- Has not met memory, retrieval, workflows versus agents, or multi-agent systems.
- Has no machine-learning background beyond one statistics course.

## Working notes
- Quiz 0001 (the agent loop and tool calling) was taken twice: `submissions/s1.json` on the day of the agent-loop session, and `submissions/s2.json` four days later, from memory, as spaced practice.
  s1 is graded in `grades/0001-s1.json` (2 correct, 2 partial, 2 wrong); s2 is not graded yet, and is the check on whether M4 and M3 held up four days later.
- Before context and memory, spend a few minutes on the model/program split (who runs tools, who stores memory, one model call per input); it also explains cost per request.
- Next in the mission is context and memory, because the makerspace assistant has to answer from long machine manuals and remember each student's training status between visits.
