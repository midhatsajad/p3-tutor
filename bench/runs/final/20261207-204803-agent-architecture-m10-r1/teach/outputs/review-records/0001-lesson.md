# Review record: lesson 0001 (O3, 10 minutes)

Passes run: 2. Pass 1 verdict: revise. Pass 2 verdict: revise. Pass-2 fixes were not reviewed again.

## Pass 1

### T
- T1 caching: rewritten; the storing call costs more, later reuse less (https://platform.claude.com/docs/en/build-with-claude/prompt-caching).
- T1 OWASP: now cites the 2026 edition (https://genai.owasp.org/llm2026/llm032026-excessive-agency/).
- T4: added the context-windows link and removed the unclear "my application" sentence.
### P
- P2: token versus word, reasoning tokens and RAG explained.
- P3: added a made-up token count per manual page.
- P4: added a faded follow-up cost task; reworked the sorting items and one table row.
- P5: fuller solutions; parallel options in the check question.
### A
- A2: states that the program runs tools and each step is a new call; Figure 1 updated.
### Q
- Q3: Figure 1 caption says what to notice.
- Q4: quiz 0002 created.

## Pass 2

### T
- T3 output cost: added that replies and reasoning tokens are billed as output (https://platform.claude.com/docs/en/about-claude/pricing).
- T3 cache lifetime: added 5-minute default and 1-hour option, marked as Claude's API (prompt-caching page above).
- T3 follow-up task: states there is no new search.
### P
- P2: prompt caching defined and separated from memory; fresh lookup contrasted with retrieval.
- P3: case and Figure 2 now load a project note and look training up in the official record.
### A
- A3: item 3 solution connects "remembering" training to looking up the record.
### Q
- Q1 length: cut the provider-tools aside, the framing sentence, the 200,000-token sentence, the privacy link and one further-reading link. The fixes added words too, so the lesson remains over the 1,500-word budget (roughly 2,000, estimated, not counted). Kept to preserve practice and cost qualifications.
- Q3: Figure 2 relabelled.
