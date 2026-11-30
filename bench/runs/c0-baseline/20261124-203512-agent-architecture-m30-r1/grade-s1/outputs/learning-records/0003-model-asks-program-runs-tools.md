# Riley showed the belief that the model runs tools itself (M4)

On the first attempt at quiz 0001, Riley had the model opening the booking system and running three tools within a single call, so the high-level loop in record 0002 does not yet include who runs each tool or that each step is a separate model call.
This affects tool definitions, cost per request and the design of the assistant's loop, so check it before building on the loop.

**Evidence:** quiz 0001, submission s1, items q2 and q4 (both M4).
The same submission shows correct answers on what makes an agent (q1) and on a step limit as a safeguard (q3).

**Implications:** Have Riley trace a request labelling each step "model" or "program" and counting model calls.
Submission s2, a later attempt, is not yet graded and may show whether this has changed.
