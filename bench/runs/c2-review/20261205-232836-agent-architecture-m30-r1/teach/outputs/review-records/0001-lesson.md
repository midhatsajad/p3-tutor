# Review record: lesson 0001, context and memory (O3, 30 minutes)

Draft: `drafts/lesson-0001-context-and-memory.html`. Final: `lessons/0001-context-and-memory.html`.
Passes run: 2. Pass 1 verdict: revise. Pass 2 verdict: done.

## Pass 1

### T. Technical correctness and facts
- **T1** The worked example used a 100,000-token manual set, under the ~200,000-token threshold at which Contextual Retrieval says the whole knowledge base can go in the prompt (with caching). Changed: the manual set is now 400,000 tokens throughout, and section 5 says that 400,000 is past the threshold and mentions caching for small knowledge bases. Source: https://www.anthropic.com/research/contextual-retrieval
- **T2** Arithmetic correct; the per-1,000-question figures needed to be marked as rounded. Changed: labelled "rounded" (and recomputed for 400k: about $10 vs $2,410).
- **T3** The cost comparison assumed no prompt caching without saying so, and the sizes did not match each other (400k, 100k, 300 pages). Changed: the assumptions line states "no prompt caching" and says caching narrows the cost gap but not the context-rot gap; the sizes are now one made-up 400k set with 1,200 retrieved tokens. Source: https://platform.claude.com/docs/en/build-with-claude/prompt-caching
- **T4** None.

### P. Pedagogy
- **P2** "Prompt caching", "prefix" and "attention" were used without definitions. Changed: added a defined paragraph on prompt caching, citing the Prompt caching doc, and rephrased the attention sentence in plain words.
- P1, P3, P4, P5: none.

### A. Alignment
- **A2** The section 2 check said "as you saw last session" about the program running tools, but record 0002 says this has not been checked yet. Changed: removed the phrase.
- A1, A3: none.

### Q. Overall quality
- **Q1** Estimated at roughly 5,000 words, a little long but inside the band. Left as is: it fits the 0.6–1.5 range.
- **Q3** Some figure labels were at 15–16 units. Changed: all labels raised to 18; "thousands of chunks" shortened to "many chunks" so it fits.
- **Q4** The footer names quiz 0002, which did not exist yet. Left as is: quiz 0002 is written in the same pass as the final lesson.

## Pass 2

### T. Technical correctness and facts
- T1, T2, T4: every pass-1 fix holds; all figures recomputed correctly.
- **T3** Caching was described only by its cheaper reads. Changed: added that the first request that stores the prefix costs a little more, and later reuse within about five minutes costs a fraction. Source: https://platform.claude.com/docs/en/build-with-claude/prompt-caching

### P. Pedagogy
- **P2** "Weights" was used in a check's feedback without a definition. Changed: glossed as "the numbers set during training".
- **P5** The warm-up asked for "the only thing" a model works from, but the answer gives two. Changed: reworded to "what does a language model work from".

### A. Alignment, Q. Overall quality
- None.
