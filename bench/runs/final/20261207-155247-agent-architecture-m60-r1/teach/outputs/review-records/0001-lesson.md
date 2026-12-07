# Review record: lesson 0001, context-and-memory (O3)

Two passes ran. Pass 1 verdict: revise. Pass 2 verdict: revise. Every finding was fixed; there was no third review, so the pass-2 fixes have not been re-reviewed.

## T. Technical correctness and facts

- T1 (pass 1): Figure 3 said only the bottom box reaches the model. Fixed caption and figure text. Source: https://platform.claude.com/docs/en/build-with-claude/context-windows
- T1 (pass 1): predict question dropped a tool result but kept its request. Now drops both. Source: https://platform.claude.com/docs/en/agents-and-tools/tool-use/handle-tool-calls
- T1 (pass 1): "training" defined with the glossary's fine-tuning wording. Reworded. Source: https://platform.claude.com/docs/en/about-claude/glossary
- T1 (pass 1): the ordered decision questions contradicted the worked answers. Replaced (see P3).
- T3 (pass 1): rules of thumb stated flatly. Labelled or removed.
- T3 (pass 2): "that" rule of thumb for search types was never stated. Stated and marked as the tutor's own. Basis: https://anthropic.com/research/contextual-retrieval
- T4 (pass 1): token estimate attributed to a page that did not support it. Re-attributed; added that newer tokenizers can give more tokens. Source: https://platform.claude.com/docs/en/about-claude/glossary
- T4 (pass 1): re-fetching cleared data attributed to the docs. Rewritten and marked as design advice. Source: https://platform.claude.com/docs/en/build-with-claude/context-editing

## P. Pedagogy

- P2 (pass 1): record versus note, and meaning search, under-explained; some terms undefined. Added definitions.
- P3 (pass 1): decision procedure split into two questions; chunk-ranking example added; Python listing made valid.
- P3 (pass 2): no branch for finished text that cannot be fetched again; added. Placed the plywood trace under upfront versus just-in-time.
- P4 (pass 1): open parts handed over the answers. Replaced rules with blanks; added a hint.
- P5 (pass 1): added why tempting alternatives fail.

## A. Alignment

- A2 (pass 1): who runs a tool was treated as known. Added a visible misconception box and check.
- A2 (pass 2): added that the model does not remember earlier tool choices; replaced the new check, which was close to quiz 0001 q2.

## Q. Overall quality

- Q3 (pass 1): explained figure 2's accent outlines; fixed figure 3.
- Q4 (pass 1): footer names quiz 0002; the quiz was written in the same session.

## Not reviewed

- Quiz 0002 had only the tutor's own check; no quiz-reviewer pass.
- The lesson's script and layout were not run or rendered.
- The lesson covers ground tested by quiz 0001, which is submitted but not yet graded.
