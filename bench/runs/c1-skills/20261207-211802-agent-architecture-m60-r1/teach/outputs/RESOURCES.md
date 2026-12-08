# Agent architecture Resources

## Knowledge

- [Anthropic: Effective context engineering for AI agents](https://anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Context rot, compaction, note-taking, just-in-time retrieval. Primary source for O3.
- [LangChain: Memory overview](https://docs.langchain.com/oss/python/concepts/memory)
  Short-term and long-term memory, profile versus collection, when to write memories.
- [Anthropic: Contextual Retrieval](https://anthropic.com/engineering/contextual-retrieval)
  Keyword and embedding search; when a knowledge base is small enough to include whole.
- [Microsoft Learn: RAG chunking phase](https://learn.microsoft.com/en-nz/azure/architecture/ai-ml/guide/rag/rag-chunking-phase)
  Chunking approaches and trade-offs. Use for: splitting the manuals.
- [Claude docs: Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  What counts toward a window and what happens on overflow, for one provider.
- [OpenAI docs: Conversation state](https://developers.openai.com/api/docs/guides/conversation-state)
  Stateless requests and re-sending history (seen through search results, not opened in full).

## Wisdom (Communities)

- [LangChain Forum](https://forum.langchain.com/)
  Has a "Talking Shop" area for agent design discussion. Some posts are self-promotion.
