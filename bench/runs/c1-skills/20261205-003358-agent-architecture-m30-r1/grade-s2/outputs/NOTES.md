# Notes

## What Riley knows
- Python from classes: functions, lists and dicts, reading JSON, and calling a web API in one class project.
- Has used a chatbot for homework help and report drafts, and has noticed that it can state an outdated fact with confidence.
- A language model takes text in and writes text out, one token at a time, from patterns learned in training (learning record 0001).
- The agent loop at a high level: the model asks for an action, the action is carried out, the result comes back, and this repeats until it is done (learning record 0002).
- Retained after four days (quiz 0001, s2): a tool call is a structured request the model outputs; the tool result goes back into the model's next input; each tool request and the final answer is a separate model call (learning record 0003).

## What Riley does not know yet
- Has never called a language model from code or written a tool definition.
- Has heard the words "token" and "context window" but cannot say what they limit or why they affect cost.
- Has not met memory, retrieval, workflows versus agents, or multi-agent systems.
- The program's role in the loop (learning record 0003): still reasons that the model runs tools itself (M4, in q4's reasoning); expected a stuck agent to fix itself with more steps (M6, q3; s1 got this right); thinks the model picks tools by name alone (q6).
- Has no machine-learning background beyond one statistics course.

## Working notes
- Quiz 0001 (the agent loop and tool calling) was taken twice: `submissions/s1.json` on the day of the agent-loop session, and `submissions/s2.json` four days later, from memory, as spaced practice.
  s2 is graded in `grades/0001-s2.json`; s1 is not graded yet.
- Suggested next step given to Riley: redraw the q4 run as "model writes / program does" columns with a step-limit check. Revisit M4 and M6 briefly before starting context and memory.
- Next in the mission is context and memory, because the makerspace assistant has to answer from long machine manuals and remember each student's training status between visits.
