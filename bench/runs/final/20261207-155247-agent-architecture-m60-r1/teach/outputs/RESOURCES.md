# Agent architecture Resources

## Knowledge

- [Anthropic Engineering: "Effective context engineering for AI agents"](https://anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Published 2025-09-29. Context as a finite resource, compaction, tool-result clearing, note-taking, just-in-time retrieval. Use for: objective O3 (primary source).
- [Claude Platform docs: "Context windows"](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  Official documentation of what counts toward the window, history growth, overflow and caching. Use for: how one provider's window behaves in practice.
- [Anthropic: "Contextual Retrieval"](https://anthropic.com/research/contextual-retrieval)
  Published 2024-09-19. Chunking, embeddings, keyword (BM25) search, and when a small knowledge base can go in the prompt whole. Use for: retrieval over long manuals. Its window sizes are dated.
- [OpenAI docs: "Conversation state"](https://developers.openai.com/api/docs/guides/conversation-state)
  Use for: a second provider's account of history and billing.
- [Claude docs: Messages API](https://platform.claude.com/docs/en/build-with-claude/working-with-messages)
  Use for: stateless requests and the message list.
- [Claude docs: how tool use works](https://platform.claude.com/docs/en/agents-and-tools/tool-use/how-tool-use-works)
  Use for: who runs a tool and how results return.
- [Claude docs: context editing](https://platform.claude.com/docs/en/build-with-claude/context-editing)
  Use for: clearing old tool results.
- [Claude docs: compaction](https://platform.claude.com/docs/en/build-with-claude/compaction)
  Use for: what compaction is.
- [Claude docs: compaction on demand](https://platform.claude.com/docs/en/build-with-claude/compaction-on-demand)
  Use for: choosing when to compact, and what is lost.
- [Claude docs: memory tool](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool)
  Use for: file-based agent memory and data responsibilities.
- [Claude docs: pricing](https://platform.claude.com/docs/en/about-claude/pricing)
  Use for: input and output cost; check current prices.
- [Claude docs: glossary](https://platform.claude.com/docs/en/about-claude/glossary)
  Use for: tokens, fine-tuning, retrieval.
- [OpenAI help: what are tokens](https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them)
  Use for: rough token-to-word rules of thumb.
- [Chroma research: context rot](https://trychroma.com/research/context-rot)
  Controlled tests of long inputs and distracting passages. A vendor's study. Use for: why more context is not better.

## Wisdom (Communities)

- [Letta community forum](https://forum.letta.com/categories)
  Only its category list has been checked. A vendor-run forum for builders of agents with memory, with an agent design category. Use for: critique of a memory design.
