# Riley has the loop's shape but not yet the program's side of it

On the spaced retake of quiz 0001 (four days later, from memory), Riley got the loop's structure right: what makes an agent, that the model outputs a tool request, how many model calls a run takes, and that the tool result goes back in as the next input so the model can decide its next step.
What is not settled is what the program around the model does. Riley's q4 reason said the model "can only run one tool itself" each call (M4), even though they picked the right output in q2. They also chose "no change, it will eventually fix the bug" for a stuck agent (M6), and said the model picks a tool by its name alone rather than by the description the program gives it.

**Evidence:** quiz 0001, submission s2: q1, q2, q5 correct; q4 partial (M4 in the reason); q3 wrong (M6); q6 partial (name only).

**Implications:** Before or alongside context and memory, contrast the model's and the program's roles explicitly (who runs tools, who supplies tool descriptions, who enforces stopping conditions). Writing a real tool description for the makerspace assistant is a good next exercise, because it serves the mission goal and fixes the q6 gap.
