# Sources: lesson 0001, context-and-memory (objective O3)

All pages were fetched on 2026-12-07.
Claude Platform Docs pages came back as full page text, so their quoted fragments were checked against that text.
The Anthropic article, LangChain, OpenAI, IBM and Stringer pages came back as a fetch tool's summary: their quoted fragments are as that tool reported them, so paraphrase rather than quote them in the lesson unless re-checked.

Short names used below:

- **Article**: "Effective context engineering for AI agents" (Anthropic, Sep 29, 2025), https://anthropic.com/engineering/effective-context-engineering-for-ai-agents
- **Window docs**: "Context windows", https://platform.claude.com/docs/en/build-with-claude/context-windows
- **Messages docs**: "Using the Messages API", https://platform.claude.com/docs/en/build-with-claude/working-with-messages
- **Glossary**: https://platform.claude.com/docs/en/about-claude/glossary
- **Pricing**: https://platform.claude.com/docs/en/about-claude/pricing
- **Memory tool**: https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool
- **LangChain**: "Memory overview", https://docs.langchain.com/oss/python/concepts/memory
- **OpenAI**: "Conversation state", https://developers.openai.com/api/docs/guides/conversation-state
- **IBM RAG**: "Retrieval augmented generation", https://www.ibm.com/think/topics/retrieval-augmented-generation
- **IBM compare**: "RAG vs. fine-tuning", https://www.ibm.com/think/topics/rag-vs-fine-tuning
- **Stringer**: "Agent Memory: A Field Guide to Agents That Remember" (individual's guide, not official), https://rogerstringer.com/guides/agent-memory-field-guide
- **Claude Code memory**: "How Claude remembers your project", https://code.claude.com/docs/en/memory (only the opening section was read)

## Claims

### Sections 1 and 2: opening and warm-up

**C1. A model can answer with a rule that changed after its training only reliably if the new rule is in the text it is given.**
Source: Glossary (RAG entry); Window docs.
Says: retrieved data passed into the context window lets the model use information beyond its training data; the window is distinct from the training corpus. Fragment: "access and use information beyond its training data".
Status: supported. "Reliably" matters: without the text it may still guess.

### Section 3: the context window

**C2. A token is a small chunk of text (a word, part of a word or a character) that the model processes.**
Source: Glossary (Tokens); Pricing (FAQ).
Says: tokens are the smallest units and can be words, subwords, characters or bytes. Fragment: "Tokens are pieces of text that models process."
Status: supported.

**C3. The context window is the text the model can reference when producing a response, and it works like working memory, separate from training data.**
Source: Window docs; Glossary.
Says: the window is all the text the model can reference, including the response itself. Fragment: "all the text a language model can reference when generating a response".
Status: supported. "All the model sees on a call" must not become "all the model knows": training knowledge is still there.

**C4. The window has a maximum size, measured in tokens.**
Source: Window docs; OpenAI.
Says: sizes depend on the model (200k or 1M tokens for current Claude models); OpenAI defines it as the maximum tokens usable in a single request. Fragment (OpenAI): "the maximum number of tokens that can be used in a single request".
Status: supported.

**C5. Instructions, tool descriptions, the conversation messages and tool results all take up room in the window.**
Source: Window docs; Article.
Says: the system prompt, every message (with tool results, images, documents) and tool definitions count; so does the output being generated. The Article likewise lists system instructions, tools, external data and message history. Fragment: "Everything in the request counts toward the context window".
Status: supported. The window also holds the reply being written, so "the window = the input" is a simplification.

**C6. The model does not keep the conversation between calls; the program sends the history again each time.**
Source: Messages docs; OpenAI.
Says: the API is stateless by default, so the caller sends the full history. OpenAI calls each text generation request independent and stateless. Fragment: "By default, the Messages API is stateless, so you send the full conversation history with each request."
Status: supported. Exceptions where the provider's server holds the history are in Conditions.

**C7. The history grows as the conversation goes on, because earlier messages and results are carried into later calls.**
Source: Window docs; Article.
Says: turns accumulate and previous turns are preserved; an agent in a loop keeps generating data that may matter later. Fragment: "previous turns are preserved completely".
Status: supported. Holds only while nothing trims, clears or summarizes it.

**C8. A manual page that stays in the history is sent, and paid for as input, again on each later call.**
Source: Pricing (tool use pricing); Window docs; OpenAI.
Says: requests are priced on all input tokens sent, including tool definitions and tool results; OpenAI says previous input tokens in a chain are billed again. Fragment (Pricing): "The total number of input tokens sent to the model (including in the `tools` parameter)."
Status: supported. Prompt caching lowers the price of repeated tokens (left out of the lesson), so do not say "at full price".

**C9. The model works from a fetched page because the page is in the current call's input.**
Source: Messages docs; Window docs.
Says: the input of each turn contains all previous history plus the current message. Fragment (Window docs): "Contains all previous conversation history plus the current user message".
Status: supported. This backs the keyed answer to practice 2. The "browse the file on its own" distractor is wrong only because, in the question, no new tool call is made.

**C10. More in the window is not automatically better.**
Source: Window docs; Article.
Says: accuracy and recall degrade as token count grows; the Article treats context as finite with diminishing returns. Fragment: "more context isn't automatically better".
Status: supported.

### Section 4: memory outside the window

**C11. Memory in an agent means keeping information from earlier interactions so it can be used later.**
Source: LangChain.
Says: memory is a system that remembers information about previous interactions; it splits into short-term (one thread) and long-term (across sessions). Fragment: "a system that remembers information about previous interactions".
Status: sources differ. LangChain counts the conversation history itself as (short-term) memory, saved to a database by a checkpointer. The plan uses "memory beyond the window" for stored text only. The lesson should say "memory beyond the window" or "between sessions" when it means the store, and keep "between steps" for the history. This matches the plan's two-row table.

**C12. Memory beyond the window is stored outside the model, and reaches the model only when it is put into the window.**
Source: Article; Memory tool; LangChain.
Says: notes are written outside the window and pulled back in later; memory tool storage lives in the application; LangChain keeps long-term memories as JSON documents in a store. Fragment (Memory tool): "Memory lives entirely in your application."
Status: supported. "Text" is a simplification (stores can hold other data). "Saved is not seen" follows from this and C3.

**C13. The program runs the saving and loading; the model may be the one asking for it.**
Source: Memory tool.
Says: in this tool the model requests file operations and the application executes them on storage it controls. Fragment: "Claude requests file operations, and your application runs them."
Status: supported (for this tool). A program can also load notes itself without the model asking (Claude Code memory: files are loaded into every session).

**C14. Notes: the agent writes short pieces of information outside the window and they are brought back in later.**
Source: Article; Memory tool.
Says: structured note-taking, also called agentic memory, is regular writing of notes that are pulled back into the window later. Fragment: "These notes get pulled back into the context window at later times."
Status: supported. The Article frames this mainly around long-running tasks and context resets; the makerspace "next visit" use rests on the Memory tool and LangChain (across conversations).

**C15. Retrieval: relevant information is fetched from an external source when a question needs it and passed into the window.**
Source: Glossary (RAG); Article.
Says: data is retrieved at runtime and passed to the model with the query; either the program or the model through a tool can do the retrieving. Fragment: "an external knowledge base or a set of documents that is passed into the context window".
Status: supported.

**C16. An agent can keep only pointers (file paths, stored queries, links) and load the content with tools when needed, instead of carrying everything.**
Source: Article.
Says: this is just-in-time retrieval; the Article compares it to people using file systems and bookmarks instead of memorizing whole collections. Fragment: "use these references to dynamically load data into context at runtime using tools".
Status: supported. The Article also notes it is slower than using pre-computed data, and describes hybrid loading, so do not present it as always best.

**C17. Notes and retrieval are two ways to get outside information back into the window.**
Source: Article; Memory tool.
Says: the Article describes note-taking and just-in-time retrieval as separate techniques; the Memory tool page says memory itself supports just-in-time retrieval. Fragment (Memory tool): "Memory supports just-in-time context retrieval."
Status: partly supported. No source says these are "the two forms" of memory. They overlap: a saved note is also retrieved. Present them as two useful patterns, distinguished by what is fetched (something the assistant wrote down versus part of an existing source).

**C18. A new session starts without the earlier conversation unless the program loads something saved.**
Source: Claude Code memory; Messages docs; Memory tool; LangChain.
Says: each Claude Code session starts with an empty window and files carry knowledge across; the API only has what the request sends. Fragment: "Each Claude Code session begins with a fresh context window."
Status: supported. This backs practice 3. Some chat products add saved memory automatically, which is still the program loading something.

**C19. Retrieval does not train the model; it changes what is in the input, whereas fine-tuning changes the model's parameters.**
Source: IBM RAG; IBM compare; Glossary (Fine-tuning, RAG).
Says: RAG adds external knowledge without retraining; fine-tuning updates weights; the Glossary calls fine-tuning further training. Fragment (IBM RAG): "adjusting its external knowledge sources as opposed to fine-tuning or retraining".
Status: supported.

**C20. The model does not learn from the conversation: its training is not updated by what it reads during a chat.**
Source: Messages docs; OpenAI; Window docs.
Says: requests are stateless and the window is distinct from the training data. Fragment (OpenAI): "each text generation request is independent and stateless".
Status: partly supported. No page read states outright that weights never change from use. Word it as "reading something in a chat does not retrain the model you are calling; the next call has it only if it is sent again". Do not claim anything about whether providers use chat data to train future models.

**C21. A saved note can go out of date, so know where the authoritative record is and check it when it matters.**
Source: Stringer.
Says: stale memories still read as authoritative; treat a retrieved memory as a hint when it can be checked, and avoid copying what is recorded elsewhere. Fragment: "A blank slate asks. A stale memory asserts."
Status: partly supported. One non-official source. No official page read gives this advice. Present it as design advice.

### Section 5: worked example and decision

**C22. Information needed for this answer must be in the window on this call.**
Source: Window docs; Glossary (RAG).
Says: the window is what the model can reference while responding; retrieved data is passed into it. Fragment: "all the text a language model can reference when generating a response".
Status: supported (for information not already learned in training).

**C23. Information needed on a later visit (training completion, evening-slot preference) can be saved and loaded into the window then.**
Source: Memory tool; LangChain.
Says: files persist between sessions and are read back; long-term memory is retained across conversations and can include user preferences. Fragment (LangChain): "retain information across different conversations or sessions".
Status: supported. The training example is invented; the makerspace's own training record, if there is one, should be the authority (see C21).

**C24. A large source such as a long manual is better retrieved a relevant part at a time than loaded whole.**
Source: Article; Memory tool.
Says: aim for the smallest set of high-signal tokens; reading on demand keeps the active context focused. Fragment (Article): "the smallest possible set of high-signal tokens".
Status: supported as a rule of thumb. It is not a hard limit: see Conditions on the 160,000-token example.

**C25. Information that changes often, such as calendar availability, should be looked up fresh from its source rather than saved as a note.**
Source: Stringer; IBM RAG; Article.
Says: copying a source of truth into memory creates a copy that drifts; retrieval connects the model to current external data, which must itself be kept updated. Fragment (Stringer): "writing those into memory just duplicates a source of truth that will drift".
Status: partly supported. No page states the rule in these words or about calendars. It is a reasonable inference; present it as the lesson's rule of thumb.

**C26. Fetching from a calendar with a tool counts as retrieval.**
Source: Glossary (RAG); Article.
Says: the model can retrieve with tool use and a retrieval function; tools load data into context at runtime. Fragment (Glossary): "can with tool use and a retrieval function".
Status: supported. RAG is often used to mean document search, so keep the plan's sentence that "retrieved" here means fetched with the calendar tool.

## Failed or unsupported

### Links that did not load

- https://www.cloudflare.com/learning/ai/retrieval-augmented-generation-rag (HTTP 403). Not cited.

All three links in `RESOURCES.md` loaded.

### Pages that loaded but did not support the point sought

- IBM compare does not say outright that RAG leaves weights unchanged. It is cited only for the contrast with fine-tuning.

### Plan claims without full support

- No source for any of the illustrative numbers (1,000, 50, 800, 200, 200 pages). They are made up and must stay labeled so. The arithmetic checks: 1,050; 2,050; 160,000.
- C17: "two forms" of memory (notes and retrieval) is the lesson's own grouping.
- C20: "the model does not learn from the conversation" is inferred, not stated by a page read.
- C21: stale notes and naming the authoritative record rest on one non-official source.
- C25: "changing information should be looked up fresh" is an inference.
- The "saved between sessions / in context now / retrieved when needed" sorting and the three questions in the approach are the lesson's own device. No source offers them.
- The analogies (geotechnical folder, shift log, borehole archive) are teaching devices, not sourced facts. The folder analogy should not imply the engineer has no prior expertise (training knowledge remains).

## Conditions

- **Window sizes (200k or 1M tokens; Claude Window docs, as read 2026-12-07):** depends on model and provider and changes often. The plan only needs "has a maximum"; leave figures out, or use as an illustration.
- **Token size (about 3.5 English characters; Glossary):** applies to Claude models before 4.7. Newer ones produce about 30 percent more tokens for the same text, and counts vary by language. Do not state a conversion; if one is used, illustration.
- **Statelessness / history resent (C6):** "by default", for direct API calls. Claude message threads (beta) let the server hold the conversation briefly (plan for expiry 5 minutes after the last stored response), and OpenAI's `previous_response_id` chains turns server-side while still billing them. Say "the program (or the service it calls) supplies the history again".
- **History preserved in full (C7):** chat interfaces may drop old turns first-in, first-out; compaction and clearing change it; some models strip earlier thinking blocks. Lesson can say "unless something trims it".
- **Repeated tokens are paid for again (C8):** billed as input per request; prompt caching charges a lower rate for cached tokens. No price figures in the lesson, as planned.
- **Hidden overhead:** with tools, the Claude API adds its own tool-use system prompt (a few hundred tokens, varying by model; Pricing). The plan's sum is an illustration and not a real count.
- **1,000 + 50 = 1,050; + 800 + 200 = 2,050:** made up; ignores the model's own messages and the tool request blocks, which would also be in the history. Illustration.
- **200 pages x 800 tokens = 160,000 against 800:** made up; illustration. 160,000 tokens would fit in a 200k or 1M window, so the lesson must not say the manual "does not fit". The point is room used and cost on every call, plus more not being automatically better. Real page sizes vary widely, especially with images or diagrams.
- **"More is not automatically better" (C10):** general finding in both sources; no threshold given. Do not add one.
- **Retrieve a part rather than load all (C24):** rule of thumb for large sources where a small part matters, and it depends on the search finding the right page (Glossary: effectiveness depends on retrieval quality). A small, always-needed text can simply be loaded up front.
- **Retrieval costs time (C16):** run-time exploration is slower than pre-computed data (Article).
- **Look up changing data fresh (C25):** rule of thumb for data with a live authoritative source, such as a booking calendar. The result is current only as of the lookup, and an older result left in the history can itself be stale.
- **Memory vocabulary (C11):** "short-term" and "long-term" are LangChain's terms; the plan leaves them out.
- **Memory tool behavior (C13):** specific to Anthropic's memory tool; other designs differ. Name no product in the lesson unless citing it.
