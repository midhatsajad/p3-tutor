# Agent architecture Resources

## Knowledge

- [Article: "Effective context engineering for AI agents" (Anthropic)](https://anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Primary source for O3. Use for: context rot, compaction, note-taking, just-in-time retrieval, sub-agents.
- [Docs: Context windows (Claude)](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  What counts toward the window and what happens past it, for one provider.
- [Docs: Using the Messages API (Claude)](https://platform.claude.com/docs/en/build-with-claude/working-with-messages)
  Statelessness and resending history.
- [Docs: Glossary (Claude)](https://platform.claude.com/docs/en/resources/glossary)
  Definition of a token.
- [Docs: Memory overview (LangChain)](https://docs.langchain.com/oss/python/concepts/memory)
  Short-term versus long-term memory.
- [Article: "Introducing Contextual Retrieval" (Anthropic)](https://www.anthropic.com/news/contextual-retrieval)
  Chunking, BM25, embeddings, when to skip retrieval.
- [Paper: Liu et al., "Lost in the Middle" (TACL 2024)](https://aclanthology.org/2024.tacl-1.9/)
  Position effects in long inputs; seen in search results, not opened in full.

## Wisdom (Communities)

- [Hugging Face Forums](https://discuss.huggingface.co/categories)
  Beginners and Show and Tell areas. Use for: critique of a design.
