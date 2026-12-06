# Agent architecture Resources

## Knowledge

- [Article: "Effective context engineering for AI agents" (Anthropic Engineering)](https://anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Context as a finite resource, context rot, just-in-time retrieval, structured note-taking and subagents. Use for: what to keep in context, what to save outside it, long-horizon agents. Primary source for lesson 0002.
- [Article: "Managing context on the Claude Developer Platform" (Anthropic)](https://www.anthropic.com/news/context-management)
  Introduces context editing (clearing stale tool results) and the file-based memory tool that stores information outside the context window. Use for: what is kept between steps and between sessions.
- [Article: "Introducing Contextual Retrieval" (Anthropic)](https://www.anthropic.com/engineering/contextual-retrieval)
  How retrieval over a knowledge base works (chunks, embeddings, BM25) and why chunks lose context. Use for: finding the right page in a long manual.
- [Cookbook: memory tool](https://platform.claude.com/cookbook/tool-use-memory-cookbook)
  Worked code for a client-side memory tool. Use for: when the learner starts coding memory.

## Wisdom (Communities)

- No community has been vetted yet; see Gaps.

## Gaps

- A well-moderated community for agent builders, not yet checked.
- An official page with current context-window sizes was not found in this session; do not teach specific window sizes as current.
