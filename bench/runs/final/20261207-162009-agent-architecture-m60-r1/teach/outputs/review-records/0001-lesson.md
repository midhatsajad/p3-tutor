# Review record: lesson 0001, context-and-memory (O3, 60 minutes)

Two passes ran. Pass 1 verdict: revise. Pass 2 verdict: revise. No third pass.

## Pass 1

### T
- T1 clearing vs compaction presented as wholly separate: added that some sources count clearing as a form of compaction. Source: https://anthropic.com/engineering/effective-context-engineering-for-ai-agents
- T1 code sketch handled one tool request: now handles all requests. Source: https://platform.claude.com/docs/en/agents-and-tools/tool-use/how-tool-use-works
- T2 one sentence called a 250-token summary: now "One line from that summary".
- T3 "21 times" lacked the caching condition: added in the retrieval solution and the sponsor answer. Source: https://platform.claude.com/docs/en/about-claude/pricing
- T4 self-doubting citation on stale notes: cites only the memory tool page. Source: https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool
- T4 overflow claim without a link: linked and reworded. Source: https://platform.claude.com/docs/en/build-with-claude/context-windows

### P
- P2 "API" undefined, history not contrasted with context, hedged retraining aside: all fixed.
- P4 keep/clear/summarize gave away each answer; two final steps had no blanks: one rule with blanks, templates added.

### A
- No findings.

### Q
- Q3 figure 1 colouring and figure 2 not to scale: fixed; figure 2 redrawn.
- Q4 footer names quiz 0002 before it existed: left, because the quiz was written in the same session.

## Pass 2

### T
- T1 loop had no step limit: added `MAX_STEPS` and what happens at the limit.
- T1 memory deletion advice misstated: now "not accessed for a long time". Source: https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool
- T3 "Can it change?" rule contradicted the solutions: rule now asks who owns the information; worked example and items adjusted.

### P
- No findings.

### A
- A2 no practice on who runs a tool: added a booking check in section 1.

### Q
- No findings.

## After publishing
- Word count was not machine-checked; the reviewer estimated about 7,500 visible words before the last additions.
- `drafts/.noop`, an empty file the writer made by mistake, was left in place.
