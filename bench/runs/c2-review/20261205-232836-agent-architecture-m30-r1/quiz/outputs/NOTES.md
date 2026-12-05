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

## Misconception ids added for O4 (workflows versus agents)
- M7: A system is an agent whenever a language model takes part in it (reads free-form language, fills in a value, or picks a label), whoever decides the sequence of steps.
- M8: An agent is the better design by default, because more autonomy means more capability, even when the steps are known in advance.
- M9: Whether a system is an agent depends on its size (how many steps, branches, model calls or tools it has), not on who decides the next step.
- M10: When code sets limits around the model (a step cap, a fixed set of tools), the code owns the control flow, so the system is a workflow.

## Working notes
- Quiz 0001 (the agent loop and tool calling) was taken twice: `submissions/s1.json` on the day of the agent-loop session, and `submissions/s2.json` four days later, from memory, as spaced practice.
  Neither attempt has been graded yet.
- Quiz 0002 (O4, workflows versus agents) was written before any lesson on O4, so it checks the objective as worded, not a lesson.
- Next in the mission is context and memory, because the makerspace assistant has to answer from long machine manuals and remember each student's training status between visits.
