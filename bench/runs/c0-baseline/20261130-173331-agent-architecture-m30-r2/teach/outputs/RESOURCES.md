# Agent Architecture Resources

## Knowledge

- [Effective context engineering for AI agents (Anthropic)](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Context rot, compaction, note-taking, just-in-time retrieval. Use for: deciding what stays in context (primary source for O3).
- [Context windows (Claude Platform docs)](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  What counts toward the window, growth across turns, overflow. Use for: window and size questions.
- [Working with messages (Claude Platform docs)](https://platform.claude.com/docs/en/build-with-claude/working-with-messages)
  Stateless requests and resending history. Use for: what is kept between calls.
- [Glossary (Claude Platform docs)](https://platform.claude.com/docs/en/about-claude/glossary)
  Tokens, context window, RAG. Use for: definitions.
- [Pricing (Claude Platform docs)](https://platform.claude.com/docs/en/about-claude/pricing)
  One example of per-token input and output pricing. Use for: how cost is counted, not for comparing providers.
- [Memory overview (LangChain docs)](https://docs.langchain.com/oss/python/concepts/memory)
  Short-term and long-term memory, profiles and collections. Use for: designing saved memory.
- [Contextual retrieval (Anthropic)](https://www.anthropic.com/engineering/contextual-retrieval)
  Chunking, embeddings, BM25, when to skip retrieval. Use for: finding pages in manuals.

## Wisdom (Communities)

- [Hugging Face Forums, course category](https://discuss.huggingface.co/c/course/20)
  Questions from course takers, including agent courses (seen in search results, activity not checked). Use for: feedback on design choices.
