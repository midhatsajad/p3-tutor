# Agent Architecture Resources

## Knowledge

- [Article: "Effective context engineering for AI agents" (Anthropic Applied AI team, 2025)](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  The best single source on context and memory in agents: context rot, the attention budget, just-in-time retrieval, compaction, structured note-taking and sub-agents. Use for: O3, and later for multi-agent trade-offs.
- [Docs: Context windows (Claude Platform)](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  What counts toward the window, how it grows each turn, what happens at the limit, window sizes, compaction and context editing. Use for: exact facts about the context window.
- [Docs: Working with messages (Claude Platform)](https://platform.claude.com/docs/en/build-with-claude/working-with-messages)
  The Messages API is stateless by default: the program sends the full history each request. Use for: what is kept between steps, and when Riley first calls a model from Python.
- [Docs: Prompt caching (Claude Platform)](https://platform.claude.com/docs/en/build-with-claude/prompt-caching)
  How repeated prompt prefixes are cached and priced. Use for: cost estimates for the sponsor's budget.
- [Docs: Memory tool (Claude Platform)](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool)
  A client-side, file-based memory across sessions. Use for: designing what the assistant saves between visits.
- [Article: "Contextual Retrieval" (Anthropic)](https://www.anthropic.com/research/contextual-retrieval)
  How retrieval over documents (chunking, embeddings, keyword search) works and fails, with measured improvements; when to skip retrieval for small knowledge bases. Use for: searching the machine manuals.
- [Paper: Liu et al., "Lost in the Middle: How Language Models Use Long Contexts" (TACL 2024)](https://aclanthology.org/2024.tacl-1.9/)
  Peer-reviewed evidence that models use information in the middle of long inputs less reliably. Use for: arguing against pasting whole manuals.

## Wisdom (Communities)

- Riley's senior design team and its design reviews
  Use for: defending the assistant's context and memory design, and having teammates hunt for information placed in the wrong layer.
- [Hacker News discussion of the context-engineering article](https://news.ycombinator.com/item?id=45418251)
  Practitioners arguing about context trade-offs. Use for: seeing real-world disagreements; read critically.

## Gaps

- A beginner-friendly, high-trust walkthrough of building a retrieval pipeline in Python (for when Riley first calls a model from code).
