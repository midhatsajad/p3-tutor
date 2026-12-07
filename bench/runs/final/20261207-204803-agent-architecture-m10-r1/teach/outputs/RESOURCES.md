# Agent architecture Resources

## Knowledge

- [Effective context engineering for AI agents (Anthropic engineering essay, 2025)](https://anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Primary source for O3: context as a finite resource, context rot, compaction, note-taking, just-in-time retrieval. Use for: deciding what goes into an agent's context.
- [Context windows (Claude Developer Platform docs)](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  What counts toward the window, how history accumulates over turns. Use for: window limits.
- [Conversation state (OpenAI API docs)](https://developers.openai.com/api/docs/guides/conversation-state)
  States that each text generation request is independent and stateless; history is resent or stored by a service, and chained input tokens are still billed. Use for: what is kept between calls, and cost.

## Wisdom (Communities)

- None chosen yet.

## Gaps

- A community where Riley can test design choices.
- A source on retrieval over long documents (chunking and search).
