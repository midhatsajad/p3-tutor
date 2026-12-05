# Agent Architecture Resources

## Knowledge

- [Article: "Effective context engineering for AI agents" (Anthropic Engineering)](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Practitioner guide to context as a finite resource: context rot, system prompts and tools, just-in-time retrieval, compaction, structured note-taking, sub-agents. Use for: anything about what goes into the context and what is kept between steps and sessions (O3). Primary source for lesson 0001.
- [Docs: "Context windows" (Claude Platform Docs)](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  Exact definition of the context window, what counts toward it (system prompt, messages, tool results, tool definitions, output), how it grows turn by turn, and errors at the limit. Use for: precise facts about the window.
- [Docs: "Pricing" (Claude Platform Docs)](https://platform.claude.com/docs/en/about-claude/pricing)
  Per-million-token prices for input and output, batch and caching discounts. Use for: cost-per-request estimates for the sponsor budget.
- [Article: "LLM Powered Autonomous Agents" by Lilian Weng (2023)](https://lilianweng.github.io/posts/2023-06-23-agent)
  Classic overview of agents as planning, memory and tool use; its memory section maps short-term memory to the context window and long-term memory to a vector store with approximate nearest-neighbour search. Use for: the memory taxonomy and how retrieval works under the hood.

## Wisdom (Communities)

- Local: Riley's senior design team and its design reviews
  Use for: defending context, memory and retrieval decisions and testing cost estimates against teammates' questions.

## Gaps

- A beginner-friendly, high-trust walkthrough of building retrieval (chunking, embeddings, search) from Python, for when Riley first builds the manual search.
- An online community for agent builders with strong moderation has not been chosen yet.
