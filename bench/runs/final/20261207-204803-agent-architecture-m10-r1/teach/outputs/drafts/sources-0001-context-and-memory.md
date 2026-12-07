# Sources: lesson 0001, context-and-memory (objective O3)

All pages below were fetched on 2026-12-07.
Quotes marked "(fetch summary)" and the paraphrases of those pages came through a summarizing fetch tool; the Claude docs pages for context windows, glossary, memory tool, Messages API, tool use and pricing came back as full page text.

Source keys, used in the entries:

- [CE] Effective context engineering for AI agents (Anthropic, primary source): https://anthropic.com/engineering/effective-context-engineering-for-ai-agents
- [CW] Context windows (Claude docs): https://platform.claude.com/docs/en/build-with-claude/context-windows
- [GL] Glossary (Claude docs): https://platform.claude.com/docs/en/about-claude/glossary
- [MSG] Using the Messages API (Claude docs): https://platform.claude.com/docs/en/build-with-claude/working-with-messages
- [CS] Conversation state (OpenAI docs): https://developers.openai.com/api/docs/guides/conversation-state
- [MT] Memory tool (Claude docs): https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool
- [TU] How tool use works (Claude docs): https://platform.claude.com/docs/en/agents-and-tools/tool-use/how-tool-use-works
- [CR] Contextual Retrieval (Anthropic, 2024-09-19): https://www.anthropic.com/engineering/contextual-retrieval
- [LM] Liu et al., Lost in the Middle (arXiv 2307.03172, abstract): https://arxiv.org/abs/2307.03172
- [PR] Pricing (Claude docs): https://platform.claude.com/docs/en/about-claude/pricing
- [GPT] Memory in ChatGPT (OpenAI help): https://help.openai.com/en/articles/8590148-memory-in-chatgpt
- [TRAIN] Is my data used for model training? (Claude privacy center): https://privacy.claude.com/en/articles/10023580-is-my-data-used-for-model-training
- [OW] LLM06:2025 Excessive Agency (OWASP): https://genai.owasp.org/llmrisk/llm062025-excessive-agency/

## Claims

### Section 0: warm-up (P0)

C1. A model's answer can draw on what it learned in training and on the text it is given.
- Source: [GL], context window and RAG entries.
- Page says: the context window is a "working memory" distinct from the training corpus; RAG lets a model use information beyond its training data.
- Status: supported.

C2. The agent loop ends with a final answer or a limit.
- Source: [TU].
- Page says: the loop repeats while the model asks for tools and exits on any other stop reason (final answer, output-token cap, stop sequence, refusal); the server-side loop also has an iteration cap.
- Status: partly supported. A refusal or other stop can end it too, so do not say "only two kinds". "A limit" set by your own program is a design choice this page does not describe for client tools.

### Section 1: what the model sees at each step

C3. A token is a chunk of text (a word, part of a word, or smaller).
- Source: [GL], Tokens; [PR], FAQ.
- Pages say: tokens "can correspond to words, subwords, characters, or even bytes"; the count for the same text depends on the model's tokenizer, language and content type.
- Status: supported.

C4. Window size and cost are counted in tokens.
- Source: [CW]; [PR].
- Pages say: window sizes are given in tokens (for example 1M or 200k); prices are per million input and output tokens.
- Status: supported.

C5. The context window is the limit on tokens the model can work with in one call, covering both input and the reply.
- Source: [CW]; [CS].
- [CW]: "all the text a language model can reference when generating a response, including the response itself." [CS]: the maximum tokens usable in a single request, counting input, output and reasoning tokens.
- Status: supported. ([GL] words it more loosely as text the model can look back on; use [CW].)

C6. Apart from training, the context window is what the model works from in a call.
- Source: [CW]; [CE].
- Pages say: the window is all the text the model can reference and is different from the training data; [CE] defines context as the set of tokens included when sampling from the model.
- Status: supported.

C7. The window holds instructions, tool descriptions, the conversation so far, tool requests and tool results.
- Source: [CW]; [PR], tool use pricing.
- [CW]: system prompt, every message (including tool results and documents), tool definitions and the generated output all count. [PR]: tool request and tool result blocks add input tokens.
- Status: supported. The list is not exhaustive (images, documents, thinking, a provider-added tool-use system prompt).

C8. The program fills the context again at every step of the loop.
- Source: [TU]; [MSG].
- [TU]: after running a tool the application sends a new request containing the original messages, the model's response and the tool result. [CE] adds that a looping agent keeps generating data that must be curated.
- Status: supported for tools your own program runs. Server-run tools loop inside the provider.

C9. The model keeps nothing from the last call; the program keeps the history and sends it again.
- Source: [MSG]; [CS].
- [MSG]: "By default, the Messages API is stateless, so you send the full conversation history with each request." [CS]: each text generation request is independent and stateless.
- Status: supported. A provider service can hold the history instead (C13).

C10. Input grows with each step because earlier text is carried forward.
- Source: [CW].
- Page says: each turn's input contains all previous history plus the current message, and each reply becomes input to the next turn.
- Status: supported. True when nothing is trimmed, cleared or compacted. Some models drop earlier thinking blocks.

C11. Earlier text counts as input, and is billed, again on each call.
- Source: [CS]; [CW]; [PR].
- [CS]: with chained responses, "all previous input tokens for responses in the chain are billed as input tokens in the API." [CW]: kept earlier blocks are billed as input like the rest of the history.
- Status: supported. With prompt caching, repeated text can be billed far below the base price (see Conditions). Say "counts as input again", not "costs full price again".

C12. The window is finite, and an input that is too long is rejected.
- Source: [CW]; [CE].
- [CW]: input alone over the window returns a "prompt is too long" error. [CE]: context is a finite resource with diminishing returns.
- Status: supported. The error behaviour is Claude API specific; chat apps may instead drop the oldest turns ([CW] footnote).

C13. A service can store the history for you, but it still counts as input and is billed.
- Source: [CS].
- Page says: OpenAI can manage conversation state; previous input tokens in a response chain are still billed.
- Status: supported (for OpenAI's service).

C14. Fitting is not the same as helping: more text can make the model less reliable at picking out the right detail.
- Source: [CE]; [CW]; [LM].
- [CE]: as context grows, recall of information in it gets worse. [CW]: "more context isn't automatically better." [LM]: in two retrieval-style tasks, performance dropped substantially depending on where the relevant information sat, worst in the middle.
- Status: supported. Say "can". [LM] tested 2023 models; do not attach its results to current ones.

C15. More text in a call costs more.
- Source: [PR].
- Page says: price is per input token, so more tokens cost more at a given rate.
- Status: supported.

C16. (Misconception 1) Chatting does not by itself teach the model; what it can use from this chat is what is in the context.
- Source: [CW]; [MSG]; [TRAIN]; [GPT].
- [CW] and [MSG] separate training data from working memory and show calls are stateless. But [TRAIN] and [GPT] say consumer chats may be used to train or improve models, depending on settings. [TRAIN]: "You choose to allow us to use your chats and coding sessions to improve Claude."
- Status: partly supported. No page read states outright that a model's weights do not change during a conversation. Word it as: "The model does not update itself as you chat. A provider may use chats to train a later model, depending on settings, but that is not memory your program can rely on." Do not say "your chats are never used to learn". The last clause of that wording is the lesson's inference.

C17. (Misconception, background) Chat apps can seem to remember because the product stores information and draws on it in later chats.
- Source: [GPT].
- Page says: with Memory on, ChatGPT can draw on past chats, saved memories, custom instructions and files, choosing what is relevant.
- Status: supported (ChatGPT specifically; do not name products if avoidable, `MISSION.md` excludes comparisons).

### Section 2: memory outside the window

C18. Between sessions, nothing carries over unless the program or a service saved it and loads it again.
- Source: [MT]; [MSG]; [CS].
- [MT]: memory "lives entirely in your application"; a later conversation continues only when the same tool is sent and the handler serves the same store. [CS]: state must be supplied explicitly or managed by the provider.
- Status: supported. Applies to calling a model through an API. (This also answers misconception 3 and P1's right option, "given the program saved nothing and no service stored it".)

C19. Notes are information written to storage outside the context window and read back later.
- Source: [CE], structured note-taking; [MT].
- [CE]: "the agent regularly writes notes persisted to memory outside of the context window" (fetch summary). [MT]: files persist between sessions without everything staying in context.
- Status: supported.

C20. The model asks to write or read a note through a tool; the program does the storing.
- Source: [MT]; [TU].
- [MT]: "Claude requests file operations, and your application runs them." [TU]: the model emits a structured request and code runs it.
- Status: supported for client-run tools. A program can also write notes itself without the model asking; that is ordinary program design.

C21. Retrieval means searching a source and putting only the relevant part into the context when a question needs it.
- Source: [GL], RAG; [CR]; [CE], just-in-time retrieval.
- [GL]: relevant information is first retrieved from a knowledge base, then passed to the model with the query; the model need not do the retrieving itself but can through a tool. [CR]: the most relevant chunks are appended to the input.
- Status: supported.

C22. Retrieval and notes only put text into the context of the calls that include it; they do not change the model.
- Source: [GL]; [MT].
- Pages say: RAG passes documents into the context window; memory files are stored by the application and returned as tool results.
- Status: partly supported. The mechanism is stated; "teaches nothing permanently" is an inference from it. Note that retrieved text stays in the history for later calls of the same conversation unless removed.

C23. Notes are what was written down from earlier work; retrieval is how something is looked up, from manuals or from notes too.
- Source: [MT]; [GL]; [CE].
- [MT]: an agent records what it learns in memory files and reads them back on demand, which it calls just-in-time context retrieval.
- Status: partly supported. Retrieval from notes is supported; the two-way contrast is the lesson's own framing, not a standard definition. "Memory is information stored outside the model that the program puts back" is likewise a working definition for this lesson (consistent with [CE] and [MT]); some writing also calls the context window itself "working memory" ([CW], [GL]), so avoid implying the window is never called memory.

C24. Needed on nearly every call and small: keep in context.
- Source: [CE].
- Page says: some data can be loaded up front (its example is a project instruction file) while the rest is fetched when needed; aim for "the smallest set of high-signal tokens" (fetch summary).
- Status: partly supported. No page gives this rule in these words; present it as a design rule of thumb.

C25. Learned in one visit and needed later: save as a note.
- Source: [MT]; [CE].
- Pages say: store what is learned outside the window and read it back in later sessions.
- Status: supported as a rule of thumb.

C26. Large and only partly relevant: retrieve.
- Source: [CE]; [CR].
- [CE]: load data at runtime instead of preloading it. But [CR]: below 200,000 tokens of knowledge base, you can simply include all of it in the prompt, with prompt caching, and skip retrieval.
- Status: sources differ (on what counts as "large"). Use "retrieve" for the lesson's cost-sensitive case, but say pasting the whole document is a legitimate alternative, including for a manual of tens of thousands of tokens, especially with caching discounts. The plan's "for a very short document pasting it in can be the simpler choice" understates what [CR] allows.

C27. Retrieval depends on the search finding the right pages, and it has costs of its own.
- Source: [GL], RAG; [CE].
- [GL]: effectiveness depends on the quality and relevance of what is retrieved. [CE]: runtime exploration is slower than using pre-computed data (fetch summary).
- Status: supported.

C28. Something that changes often and has a system of record (the calendar) should be looked up fresh with a tool, not copied into notes.
- Source: [TU], when to use tools; [CE].
- [TU]: tools fit "Fresh or external data". [CE]: loading at runtime through tools; up-front loading suits less changeable content.
- Status: partly supported. Using a tool for current data is supported; "do not copy it into notes" is the lesson's reasoning (a copy goes stale).

C29. Information not needed again should be dropped.
- Source: [CE].
- Page says: include the smallest set of high-signal tokens; compaction discards redundant tool output.
- Status: partly supported. "Dropped" should mean not saved as a note; small talk stays in the current conversation's history unless the program trims it.

C30. (Misconception 4) A bigger window does not solve memory: it still holds no past sessions unless they are loaded, costs more when filled, and can bury the detail.
- Source: [MSG]; [PR]; [CW]; [LM].
- Pages say: calls are stateless, input is billed per token, and recall can degrade as context grows.
- Status: supported. "Costs more on every call" holds for the extra text actually sent, not for window size as such.

C31. W1 method: input cost is tokens times price per million divided by 1,000,000, summed over calls.
- Source: [PR], worked example; [TU].
- [PR] shows 50,000 x $4 / 1,000,000 = $0.20. [TU] shows the second call resending the first request plus the model's tool request and the result.
- Status: supported. Arithmetic checked: 41,050 tokens = $0.0821; 1,050 + 2,100 = 3,150 tokens = $0.0063; ratio 13.03.

### Section 3: your call

C32. A rule that must never be broken should also be enforced by the booking program, not left to the model.
- Source: [OW], item 7 (complete mediation).
- Page says: "Implement authorization in downstream systems rather than relying on an LLM to decide if an action is allowed or not."
- Status: supported.

C33. A student's claim of training is not proof; check the official record if there is one.
- Source: [OW].
- Page says: authorization belongs in the downstream system, with each request checked against policy.
- Status: partly supported. The page does not discuss users' claims or notes; this is an application of the principle.

### Section 4 and forward sentences

C34. Compaction summarizes a long history to free room.
- Source: [CE]; [CW].
- [CE]: summarize a conversation nearing the limit and start a new window with the summary. [CW]: it summarizes earlier parts so the conversation can continue.
- Status: supported.

C35. Finding the right page involves splitting documents into chunks and searching them (next lesson).
- Source: [CR].
- Page says: standard RAG splits documents into chunks, usually no more than a few hundred tokens, and searches them with embeddings and keyword (BM25) indexes.
- Status: supported. [CR] can also fill part of the "retrieval over long documents" gap in `RESOURCES.md`.

## Failed or unsupported

Links that did not load: none.

Searched but not fetched, so not to be cited: the ACL Anthology copy of Lost in the Middle; Anthropic's consumer-terms announcement; the 2026 OWASP edition (LLM03:2026 Excessive Agency, https://genai.owasp.org/llm2026/llm032026-excessive-agency/, seen only in search results). The 2025 OWASP page cited here may therefore not be the latest edition.

Plan claims without direct support:

- "The model's weights do not change as it chats" (misconception 1, explain-it-back): no page read states this outright; and the broad version "it never learns from our conversations" is qualified by [TRAIN] and [GPT]. See C16 for wording.
- The five-way decision rule as one rule (plan, idea 2): no source states it. Parts are supported (C24 to C29). Present it as this lesson's rule of thumb, not as an established standard.
- "A saved copy of bookings goes stale" and "do not copy into notes": reasoning, not a sourced claim (C28).
- "Do not trust a chat note as proof of training": application of [OW], not stated there (C33).

Plan claim a source cuts against:

- "Large and only partly relevant: retrieve", as applied to a single manual: [CR] says knowledge bases under 200,000 tokens can go whole into the prompt (C26). The W1 manual (40,000 tokens) is well under that.

Not factual claims, not sourced: the tunnel analogies, the makerspace case details, and the 80-page manual length.

## Conditions

- Token size: depends on model, language and content. [GL] says Claude 4.7 and later models produce about 30 percent more tokens for the same text than earlier ones, which averaged about 3.5 English characters per token. Not needed in the lesson; give no fixed words-per-token ratio.
- Context window sizes: [CW] on 2026-12-07 lists 1M tokens for many current Claude models and 200k for others. Model- and date-specific; leave out, or illustration.
- Window includes the reply: [CW] and [CS] agree. Reasoning or thinking tokens also count where used.
- Stateless calls: default behaviour of the Claude Messages API and OpenAI text generation. Provider-side storage exists: [CS] says responses are saved 30 days by default and conversation objects longer; [MSG] describes beta message threads that expire after minutes to an hour. Do not give these durations in the lesson.
- Re-billing of history: base-rate statement. With prompt caching, [PR] lists cache reads at 0.025x to 0.1x the base input price, depending on model (cache writes cost more than base). [CW]: caching changes the price, not whether tokens count toward the window. The plan leaves caching out; the 13x ratio would be much smaller with caching, so keep "no caching assumed" beside W1. Illustration.
- 200,000 tokens (about 500 pages) as the paste-it-all threshold: [CR], Anthropic's advice dated September 2024, assuming prompt caching. Rule of thumb, not a limit; leave out or attribute and date it.
- Long-context degradation: [CE] and [CW] state it generally; [CE] says it varies by model. [LM] is 2023 models on two tasks. No threshold; give none.
- W1 token counts (1,000; 50; 40,000; 50; 1,000): made up. Illustration. They assume the search finds the right two pages first time, exactly two calls, input only, no caching, no cost for running the search, and no output or thinking tokens. The $0.0821 versus $0.0063 comparison and "about 13 times": illustration. Follow-up turns would resend the retrieved pages (and, in the paste path, the manual), so these are single-question figures.
- W1 price of $2 per million input tokens: made up per the plan. Illustration. It happens to equal the list base input price of some current models on [PR] (2026-12-07), where listed prices range from $0.10 to $15; do not name a model beside it.
- Tool use overhead: [PR] shows a provider-added tool-use system prompt of a few hundred tokens on Claude models. Assume it is inside W1's 1,000. Not needed in the lesson.
- 80-page manual: case detail, not a measured fact. Illustration. At W1's 40,000 tokens it implies 500 tokens a page, consistent with the two pages at 1,000. Illustration.
- Decision rule (C24 to C29): rule of thumb; "small", "large" and "often" have no sourced thresholds, and the right choice depends on price, caching and how good the search is.
- Training use of chats: depends on provider, account type and settings; pages read cover consumer accounts and differ for business or API use ([GPT] says business workspaces are not used for training by default). Do not generalize.
- Memory tool behaviour: [MT] describes one provider's tool. Use as an example of the pattern, without naming it in the lesson unless needed.
- Reading times, word budgets: planning figures, not lesson claims.
