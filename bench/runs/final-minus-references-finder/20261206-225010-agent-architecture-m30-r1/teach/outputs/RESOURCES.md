# Agent architecture Resources

## Knowledge

- [Article: "Effective context engineering for AI agents" (Anthropic Engineering)](https://anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Context as a finite resource, context rot, just-in-time retrieval, compaction, structured note-taking. Use for: what to keep in context, retrieval versus preloading, notes as memory (primary source for lesson on O3).
- [Docs: "Context windows" (Claude Platform Docs)](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  How the context window fills up over a conversation and how to manage it. Use for: what the window is, why long conversations hit limits.
- [Docs: "Memory tool" (Claude Platform Docs)](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool)
  Memory as files the model reads and writes through tool calls that your own program carries out. Use for: memory between sessions.
- [Article: "Building effective agents" (Anthropic)](https://www.anthropic.com/research/building-effective-agents)
  The augmented LLM (retrieval, tools, memory) as the basic building block, and when to keep things simple. Use for: workflows versus agents, and the building blocks.
- [Article: "Managing context on the Claude Developer Platform" (Anthropic)](https://www.anthropic.com/news/context-management)
  Announces context editing and the memory tool, with reported gains. Use for: motivation for clearing stale tool results and saving notes.

## Wisdom (Communities)

- Local: the university makerspace staff and the senior design faculty advisor
  Use for: what students really ask, which manuals matter, and design-review critique.

## Gaps

- A beginner-level, course-style source on retrieval over long documents (chunking, search) is still needed for a later lesson.
