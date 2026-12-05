# Riley still credits the model with running tools and remembering

Riley knows what makes a system an agent, why it needs a stopping condition, and that the model picks tools from their descriptions.
But on the day of the agent-loop session Riley believed the model runs tools itself (M4) and remembers earlier sessions on its own (M3), so they missed that every tool result means a new model call.
This matters directly for the makerspace budget, since cost scales with model calls, and the next session on context and memory should start from who does what: the model writes requests, the program runs tools, feeds results back and stores anything kept between sessions.

**Evidence:** quiz 0001, submission s1: q2 (chose "opens the booking system on its own"), q4 (answered 1 call, "it runs the 3 tools itself"), q5 (gave the what but not the new call), q6 (claimed the model remembers earlier tool choices on its own).
