# Agent Architecture Resources

## Knowledge

- [Anthropic Engineering: "Effective context engineering for AI agents"](https://anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Context as a finite resource, compaction, tool result clearing, note-taking, just-in-time retrieval. Primary source for O3.
- [Claude Platform Docs: "Context windows"](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  What counts toward the window, how it grows over turns, what happens past the limit. Numbers are specific to one provider's models.
- [Claude Platform Docs: "Using the Messages API"](https://platform.claude.com/docs/en/build-with-claude/working-with-messages)
  The API is stateless by default, so the program resends the history. Use for: what is kept between calls.
- [LangChain Docs: "Memory overview"](https://docs.langchain.com/oss/python/concepts/memory)
  Short-term (one conversation) versus long-term (across sessions) memory. Use for: vocabulary and design choices.
- [Anthropic: "Contextual Retrieval"](https://anthropic.com/news/contextual-retrieval)
  How retrieval over a large knowledge base works (chunks, embeddings, keyword search) and when it is not needed. Use for: finding the right manual page.

## Wisdom (Communities)

- [LangChain Forum](https://forum.langchain.com/latest)
  Active forum run around one agent framework, with threads on memory and retrieval. Use for: feedback on a memory design.
