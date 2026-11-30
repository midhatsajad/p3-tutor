# Open misconception: the model runs tools itself (M4)

On the first attempt at quiz 0001, Riley answered that the model opens the booking system itself, and that three tools run inside a single model call.
Riley recognised the loop and the need for a step limit, but had not yet separated what the model does (writes a request or an answer) from what the program does (runs the tool and calls the model again).

**Evidence:** quiz 0001, submission s1, items q2 and q4 (wrong); q1 and q3 (correct); q5 gave what happens to a tool result but not why.

**Implications:** Check this split before building on it with tool definitions, context or cost per request. Submission s2 is a later attempt that has not been graded, so it may change this picture.
