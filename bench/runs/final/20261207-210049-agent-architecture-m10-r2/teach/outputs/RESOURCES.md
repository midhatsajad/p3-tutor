# Agent architecture Resources

## Knowledge

- [Article: "Effective context engineering for AI agents" (Anthropic Engineering, 2025)](https://anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  What goes in an agent's context, context rot, compaction, note-taking and just-in-time retrieval. Primary source for objective O3.
- [Docs: "Context windows" (Claude Platform Docs)](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  What counts toward the window, how history is resent each turn, what happens on overflow. Use for: limits and token accounting.
- [Docs: "Memory overview" (LangChain / LangGraph)](https://docs.langchain.com/oss/python/concepts/memory)
  Short-term (one conversation) versus long-term (across sessions) memory in an agent framework. Seen in search results. Use for: the vocabulary of memory kinds.
- [Docs: Glossary (Claude Platform Docs)](https://platform.claude.com/docs/en/about-claude/glossary)
  Plain definitions of tokens and retrieval. Use for: terms.
- [Docs: Working with the Messages API](https://platform.claude.com/docs/en/build-with-claude/working-with-messages)
  Statelessness and resending history. Use for: the first coding lesson.
- [Docs: Conversation state (OpenAI)](https://developers.openai.com/api/docs/guides/conversation-state)
  History held by the service and how it is billed. Use for: what carries between calls.
- [Docs: Memory tool (Claude Platform Docs)](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool)
  Notes stored outside the model and used across sessions. Use for: designing saved notes.
- [Docs: How Claude remembers your project (Claude Code)](https://code.claude.com/docs/en/memory)
  An example of memory loaded into fresh sessions.
- [Docs: Pricing (Claude Platform Docs)](https://platform.claude.com/docs/en/about-claude/pricing)
  Input and output token prices. Use for: cost estimates.
- [Article: RAG vs fine-tuning (IBM)](https://www.ibm.com/think/topics/rag-vs-fine-tuning)
  Retrieval changes the input; fine-tuning changes the model.
- [Guide: Agent memory field guide (Roger Stringer)](https://rogerstringer.com/guides/agent-memory-field-guide)
  One practitioner's advice on stale notes; not an official source.

## Gaps

- No community chosen yet for testing agent design judgment.
