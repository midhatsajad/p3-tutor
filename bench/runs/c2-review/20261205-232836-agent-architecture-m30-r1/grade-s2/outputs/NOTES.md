# Notes

## What Riley knows
- Python from classes: functions, lists and dicts, reading JSON, and calling a web API in one class project.
- Has used a chatbot for homework help and report drafts, and has noticed that it can state an outdated fact with confidence.
- A language model takes text in and writes text out, one token at a time, from patterns learned in training (learning record 0001).
- The agent loop at a high level: the model asks for an action, the action is carried out, the result comes back, and this repeats until it is done (learning record 0002).
- Retained after four days (quiz 0001, s2): the model outputs a tool request, each tool request and the final answer are separate model calls (counted 4 correctly), and the tool result goes back in as the next input (learning record 0003).

## What Riley does not know yet
- Has never called a language model from code or written a tool definition.
- Has heard the words "token" and "context window" but cannot say what they limit or why they affect cost.
- Has not met memory, retrieval, workflows versus agents, or multi-agent systems.
- Has no machine-learning background beyond one statistics course.
- The program's side of the loop is not settled (learning record 0003): still says the model runs tools itself (M4, q4 reason in s2); thinks a stuck agent will eventually get there rather than needing a step limit (M6, q3); thinks the model picks a tool by its name alone, not the description the program gives it (q6).

## Working notes
- Quiz 0001 (the agent loop and tool calling) was taken twice: `submissions/s1.json` on the day of the agent-loop session, and `submissions/s2.json` four days later, from memory, as spaced practice.
  s2 is graded in `grades/0001-s2.json` (3 correct, 2 partial, 1 wrong); s1 is not graded yet.
  Suggested next step given to Riley: a two-column model/program sketch of the laser-cutter request, including the step-limit check.
  Good follow-up exercise: write a real tool description (e.g. check_calendar) to fix the name-only gap.
- Next in the mission is context and memory, because the makerspace assistant has to answer from long machine manuals and remember each student's training status between visits.
