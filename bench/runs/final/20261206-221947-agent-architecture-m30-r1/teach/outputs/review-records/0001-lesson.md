# Review record: lesson 0001, context and memory in an agent (O3, 30 minutes)

Passes run: 2. Pass 1 verdict: revise. Pass 2 verdict: revise (fixes applied without a third review).

## Pass 1

- **T1 (prompt caching).** Costs are at base price, and caching can discount a repeated prefix. Changed: added a base-price caveat and a prompt-caching sentence in section 1, "(at the base price)" in section 2, and softened "about half the cost". Source: Claude docs, Pricing.
- **T1 (note as source of truth).** Changed: the note is a hint; for a safety permission the staff tool stays the authority; trade-off named in section 5. Source: Claude docs, Memory tool (safeguards).
- **T3 (1.3 tokens per word).** Changed: added "likely an underestimate on the newest models". Source: Claude docs, Glossary.
- **T4 (context rot attribution).** Left: it does not change what the learner believes.
- **P2.** Changed: glossed system prompt and tool definitions; added the clearing versus compaction contrast.
- **P4.** Changed: forward note that retrieval comes in section 4. Left: only one hint in the section 2 task, because it is a decision task.
- **P5.** Changed: reworded option 1 feedback to "less likely than answering from the page".
- **A2.** Changed: Recall 2 now says it is not yet graded.
- **Q1 (length, about 5,200 words).** Left: inside the 2,700 to 6,750 window, and a cut would come from practice.
- **Q4 (quiz number).** Changed: quiz 0002 written with the lesson. Left: no community named, none is vetted.

## Pass 2

- **T1 (stateless citation).** Changed: the sentence now says the docs show each request carrying the full earlier turns.
- **T2 (per-call versus per-trace cost).** Changed: section 1 solution compares one call to one call; the section 4 trace now gives the three-call total (about 2,800) and about ten times less.
- **T3 (safety text summarised).** Changed: Part D now keeps the safety sentence verbatim.
- **P3, P4 (blank format in section 2).** Left: minor.
- **Q3 (Figure 3 label).** Changed: label now reads "model reads lines, picks p14".
- **Q4.** Quiz 0002 and key now exist.
