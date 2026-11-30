# Riley has the result-feeding step, but tool execution and stopping still need work

Riley explained from memory that a tool result goes back to the model as its next input so it can decide what to do next, and recognised the agent loop and a tool request as the model's output.
Still open: M4 (the q4 reason says the model runs one tool itself per call, despite the correct choice on q2) and M6 (chose to let a stuck agent run longer instead of adding a step limit); Riley also said the model picks a tool by its name, leaving out the rest of the description.

**Evidence:** quiz 0001, submission s2: q1, q2 and q5 correct; q3 wrong (M6); q4 partial (M4); q6 partial.

**Implications:** Before or while starting context and memory, revisit who runs tools and add stopping conditions, then check both with new questions.
Practise writing a tool description, which the mission needs anyway.
