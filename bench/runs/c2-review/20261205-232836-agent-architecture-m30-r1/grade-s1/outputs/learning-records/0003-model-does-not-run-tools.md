# Riley still thinks the model runs the tools itself (M4)

Riley has the agent loop, stopping conditions and tool choice from descriptions down, but believes the model carries out tool calls on its own: they picked "the model reads the calendar itself" and counted a three-tool run as 1 model call.
They also assumed the model remembers earlier sessions on its own (M3). Both point the same way: the program, not the model, runs tools, calls the model again and supplies any memory. The next lessons should make this split explicit before context and memory.

**Evidence:** quiz 0001, submission s1: q2 (option a, M4), q4 (answered 1, "it runs the 3 tools itself", M4), q5 (named the result going back but not the next call), q6 (added automatic memory across sessions, M3). Correct on q1 and q3.

**Implications:** Learning record 0002's open question is answered: Riley does not yet see that the program runs each tool or that every step is a separate model call. Grade submission s2 (spaced practice) to see whether this persists.
