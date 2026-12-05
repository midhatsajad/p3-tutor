# The loop's flow is solid; the program's role is not yet

On spaced practice (quiz 0001, s2), Riley chose the right model output for a tool call, counted model calls correctly, and explained that a tool result goes back into the model's next input so it can decide its next step.
Still open: Riley's reasoning says the model runs each tool itself (M4), they expected a looping agent to fix itself with more steps (M6), and they think the model picks tools by name alone.
All three come down to underrating the program around the model, which runs tools, enforces stopping and supplies the tool descriptions.

**Evidence:** quiz 0001, submission s2: q2, q5 correct; q4 right count with M4 reasoning; q3 wrong (M6); q6 name only. In s1, q4 and q2 showed M4 outright, so M4 has shrunk but persists.

**Implications:** Before context and memory, spend a few minutes on a "model writes / program does" split of one request, including a step limit; revisit tool descriptions when Riley writes their first one.
