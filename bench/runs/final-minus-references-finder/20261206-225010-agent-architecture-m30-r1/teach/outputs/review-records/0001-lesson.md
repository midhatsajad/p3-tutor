# Review record: lesson 0001, context and memory (O3, 30 minutes)

Passes run: 2. Pass 1 verdict: revise. Pass 2 verdict: done.

## Pass 1

### T. Technical correctness
- T1 (compaction advice): the draft said to tune first so nothing is lost, then trim. Changed to the source's wording: warns that overly aggressive compaction can lose subtle but critical context, and advises capturing everything relevant first, then cutting the surplus (source: https://anthropic.com/engineering/effective-context-engineering-for-ai-agents).
- T1 (s2 "context only grows"): changed to "by default ... unless the program trims it (next section)".
- T1 (memory ownership): added a paragraph naming the program-loaded and model-driven designs, and that the memory tool is the model-driven kind (source: https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool).
- T3: added that 150,000 tokens may fit in today's windows, so the objection to preloading is cost and context rot; labelled the clearing rule as the tutor's own design rule; removed "appears across models".

### P. Pedagogy
- P1: added a one-sentence map of the three layers (context, retrieval, notes).
- P2: removed the unglossed names "chunking" and "embeddings".
- P4: split the s3 sort task so item 3 is a set-up step before the open items.
- P5: added the tempting wrong answer to the s1, s3 and s5 solutions.

### A. Alignment
- A3: added a cost formula (tokens x price per million / 1,000,000) with no real prices.

### Q. Quality
- Q1 (length, about 10 to 18% over): removed two misconception boxes (tokens, save-everything), folding their points into text; the rest was left, as it is inside the accepted range and cutting more would cut practice.
- Q3: Figure 2 caption now says not to scale. No notes figure was added; left, because the layer is covered by the section 5 text and the capstone table.

## Pass 2
No findings. One optional note (T3): say in s1 that real windows are far larger than the toy window. Done: added "Real windows are far larger;" to the s1 applied case.
