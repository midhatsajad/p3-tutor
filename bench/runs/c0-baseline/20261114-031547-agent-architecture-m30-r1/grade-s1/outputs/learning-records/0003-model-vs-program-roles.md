# Misconception to work on: the model runs the tools itself (M4), and remembers on its own (M3)

On quiz 0001 (submission s1), Riley answered that the model opens the booking system and "runs the 3 tools itself" in one call, and that it remembers its tool choices from earlier sessions.
In fact the program runs each tool and calls the model again for every step, and the model carries nothing between sessions unless the program supplies it.
Riley did show that the agent needs a stopping condition and that the model picks tools from their descriptions.

**Evidence:** quiz 0001, submission s1, items q2, q4 and q6 (wrong or partial); q1 and q3 correct.

**Implications:** Before building on context and memory, have Riley separate "what the model writes" from "what the program does", and count model calls in a trace. Memory should be taught as something the program puts into the input.
