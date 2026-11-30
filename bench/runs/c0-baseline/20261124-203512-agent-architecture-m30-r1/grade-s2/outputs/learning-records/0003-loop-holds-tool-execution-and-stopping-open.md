# The loop's shape is retained; who runs tools and when to stop are still open

Four days after the session and from memory, Riley identified the loop as what makes an agent, chose a tool request as the model's output, and explained that the result becomes the model's next input so it can decide what to do.
Two misconceptions showed and are not yet corrected: M4 (the model runs tools itself) and M6 (an agent needs no stopping condition).

**Evidence:** quiz 0001, submission s2: q1, q2 and q5 correct; q4 reason says the model runs each tool itself (M4), although q2 was right; q3 chose to let a stuck agent keep running (M6); q6 relied on the tool's name alone.

**Implications:** Before building on the loop, revisit the split between model and program and add stopping conditions such as a step limit, then check both with new questions. Tool descriptions (name, purpose, parameters) also need work.
