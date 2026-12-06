# Sources for lesson 0001: context-and-memory-in-an-agent (objective O3)

Pages read in this session (2026-12-06). Abbreviations: CE = "Effective context engineering for AI agents"; CW = Claude docs "Context windows"; MT = Claude docs "Memory tool"; CEd = Claude docs "Context editing"; PR = Claude docs "Pricing"; GL = Claude docs "Glossary"; CM = "Managing context on the Claude Developer Platform".

## Claims

### Section 1: context window, tokens, more is not better

1. A token is a small unit of text (a word, part of a word, a character or a byte), and text is encoded into tokens before the model processes it.
   - Source: Glossary, "Tokens" entry. https://platform.claude.com/docs/en/about-claude/glossary
   - Says tokens "can correspond to words, subwords, characters, or even bytes". It adds that text is encoded into a series of tokens for the model.
   - Status: supported.

2. A token is roughly 3.5 English characters on older Claude models. Claude 4.7 and later use a tokenizer that gives about 30 percent more tokens for the same text.
   - Source: Glossary, "Tokens". https://platform.claude.com/docs/en/about-claude/glossary . Also Pricing, FAQ "How is token usage calculated?". https://platform.claude.com/docs/en/about-claude/pricing
   - Both pages say the count depends on the model's tokenizer, the language and the content. Exact counts need the token-counting API.
   - Status: supported. The plan's "tokens = words x 1.3" is not stated by any source (see Failed or unsupported).

3. The context window is all the text the model can reference when generating a response, including the response itself. It works like "working memory" and is different from the training data.
   - Source: Context windows. https://platform.claude.com/docs/en/build-with-claude/context-windows . Same definition in the Glossary.
   - Says everything in the request counts toward the window: the system prompt, every message including tool results, and the tool definitions. The output counts too.
   - Status: supported.

4. The window has a hard limit. If the input alone exceeds it, the API returns an error.
   - Source: Context windows, "Context window overflow behavior". https://platform.claude.com/docs/en/build-with-claude/context-windows
   - Says that if the input alone exceeds the window, the API returns a 400 `invalid_request_error` ("prompt is too long") on every model.
   - Status: supported.

5. Cost is charged per token, in dollars per million tokens (MTok). Input and output tokens have separate prices.
   - Source: Pricing. https://platform.claude.com/docs/en/about-claude/pricing
   - Says "$5 / MTok is $5 for every million tokens". The model table lists separate input and output columns.
   - Status: supported.

6. Tool use is priced on the total input tokens sent to the model, which includes tool results. Tool results sent back are billed as input tokens.
   - Source: Pricing, "Tool use pricing". https://platform.claude.com/docs/en/about-claude/pricing
   - Says the price is based on "the total number of input tokens sent to the model". The list of extra tokens includes `tool_result` content blocks in requests.
   - Status: supported.

7. Long contexts cost more per call, because every input token is billed on every call.
   - Source: Pricing, "Tool use pricing" and "Long context pricing". https://platform.claude.com/docs/en/about-claude/pricing
   - A bigger prompt costs more in proportion. On Claude 4.6 and later (except Haiku 5.5) the per-token rate is flat. The page says "A 900k-token request is billed at the same per-token rate as a 9k-token request."
   - On Claude Haiku 5.5 the per-token rate is higher for prompts over 100,000 tokens.
   - Status: partly supported. Cost per call grows with tokens sent. There is no per-token surcharge for long prompts on most models, so the lesson should say "more tokens, so more cost" and not "a higher rate".

8. More context is not automatically better. Accuracy and recall degrade as token count grows ("context rot"), so curating what is in context matters as much as how much space there is.
   - Source: Context windows. https://platform.claude.com/docs/en/build-with-claude/context-windows . Primary source: CE. https://anthropic.com/engineering/effective-context-engineering-for-ai-agents
   - CW says "more context isn't automatically better" and names context rot. CE says context "must be treated as a finite resource with diminishing marginal returns". CE ties recall drops to growing token count and says the effect appears across all models.
   - Status: supported.

9. The model has an "attention budget" that each new token draws down. The effect is a performance gradient, not a hard cliff.
   - Source: CE. https://anthropic.com/engineering/effective-context-engineering-for-ai-agents
   - Quoted fragment: "performance gradient rather than a hard cliff". CE attributes the budget to n-squared pairwise relationships between tokens. The plan says to state the effect only and leave the mechanism out.
   - Status: supported.

10. The goal is the smallest set of high-signal tokens that gives the desired outcome.
    - Source: CE. https://anthropic.com/engineering/effective-context-engineering-for-ai-agents
    - Says to "find the smallest set of high-signal tokens that maximize the likelihood of your desired outcome" (paraphrased from the fetch summary of the article).
    - Status: supported.

### Section 2: kept between steps

11. The Messages API is stateless. The client resends the conversation in each request.
    - Source: Messages API reference. https://platform.claude.com/docs/en/api/messages . Also Context windows. https://platform.claude.com/docs/en/build-with-claude/context-windows
    - The Messages reference calls the API usable for "stateless multi-turn conversations". It does not spell out "resend everything".
    - CW says each turn's input phase "contains all previous conversation history plus the current user message", and that previous turns are preserved completely.
    - Status: supported. The two pages together support it. Only CW states the resending explicitly.

12. In an agent loop, each step's context holds the goal, the earlier tool calls and the tool results. It therefore grows with every step, and each later call costs more than the one before.
    - Source: Context windows ("Progressive token accumulation"). https://platform.claude.com/docs/en/build-with-claude/context-windows . Pricing, "Tool use pricing". https://platform.claude.com/docs/en/about-claude/pricing
    - CW says each user message and assistant response accumulates. Its tool-use walkthrough shows the turn-2 input including every block from turn 1 plus the `tool_result`. Pricing says tool results count as input tokens.
    - "Every step costs more than the last" is inference from these two pages. It holds as long as nothing is cleared.
    - Status: supported.

13. Compaction means summarizing a conversation that is nearing the window limit and starting a new window with the summary.
    - Source: CE. https://anthropic.com/engineering/effective-context-engineering-for-ai-agents . Also Context windows, "Manage context with compaction". https://platform.claude.com/docs/en/build-with-claude/context-windows
    - CE defines compaction as taking a conversation nearing the limit and summarizing it. Claude Code is its example, and it keeps architectural decisions and unresolved bugs. CW says compaction "automatically summarizes earlier parts of the conversation on the server" (in beta for Claude 4.6 and later).
    - Status: supported.

14. Tool result clearing removes old tool results from the history. It is one of the lightest-touch forms of compaction.
    - Source: CE. https://anthropic.com/engineering/effective-context-engineering-for-ai-agents . Also Context editing. https://platform.claude.com/docs/en/build-with-claude/context-editing
    - CE says "One of the safest lightest touch forms of compaction is tool result clearing" and that raw results deep in the history can usually be dropped.
    - CEd says the API replaces cleared results with placeholder text and keeps the most recent tool uses. The default keep is 3. The default trigger is 100,000 input tokens. The application keeps its full history, because clearing happens server-side.
    - The trigger and keep numbers are beta-feature defaults (beta header `context-management-2025-06-27`). Do not teach them as general rules.
    - Status: supported.

15. Context editing in the Claude platform clears stale tool calls and results as the agent nears the token limit.
    - Source: CM, "Managing context on the Claude Developer Platform", dated Sep 29, 2025. https://claude.com/blog/context-management (www.anthropic.com/news/context-management redirects here with a 308)
    - Says it removes "stale tool calls and results" from the context window as the agent approaches token limits.
    - Status: supported.

16. Rule of thumb: "keep what the next step still needs; clear what has been used up".
    - Source: none found as a stated rule. CE's wording (tool results deep in the history can usually be dropped) and CEd's keep-the-most-recent default point the same way.
    - Status: partly supported. Present it as the lesson's own teaching rule, not a quotation from the sources.

### Section 3: kept between sessions, notes as memory

17. When a session ends the context is gone. Anything to be remembered must be written outside the context window and read back later.
    - Source: CE, structured note-taking. https://anthropic.com/engineering/effective-context-engineering-for-ai-agents . Also the Memory tool page, "Prompting guidance". https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool
    - CE says "the agent regularly writes notes persisted to memory outside of the context window" and that "after context resets, the agent reads its own notes" (from the fetch summary). The examples are a to-do list and a NOTES.md file.
    - MT says the memory tool lets Claude store and retrieve information across conversations in a directory of memory files. It says "Your context window might be reset at any moment, so you risk losing any progress that is not recorded in your memory directory."
    - Status: supported.

18. In the memory tool, the memory is files that the application stores. Claude only requests file operations, and the developer's code runs them on storage the developer controls. The model's weights are not changed.
    - Source: Memory tool. https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool . Also CM. https://claude.com/blog/context-management
    - MT says the tool "operates client-side: Claude requests file operations, and your application runs them". CM says it runs client-side and the files persist across conversations.
    - The page does not say "training does not change". That follows from memory being files. It also follows from the Glossary, which separates context ("working memory") from the training corpus.
    - Status: supported.

19. When the memory tool is on, Claude first checks its memory directory before starting a task. It then reads the notes back in later conversations.
    - Source: Memory tool, "How it works". https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool
    - Says "Claude automatically checks its memory directory before starting a task". It stores what it learns under `/memories` and reads it back in later conversations.
    - Status: supported.

20. Notes are read back into context, so they cost tokens when read. Memory keeps the active context focused by loading information on demand.
    - Source: Memory tool, intro. https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool
    - Says memory "supports just-in-time context retrieval" and keeps "the active context focused on the current task". The page also lists a file-size cap, a cap on how many characters `view` returns, and memory expiration as application safeguards.
    - The inference that notes cost tokens when read follows from "everything in the request counts" (CW) and the tool_result billing (PR).
    - Status: supported (by inference from two pages).

21. What is worth saving: durable facts that the next session needs, not chat transcripts. A progress log works for multi-session work.
    - Source: Memory tool, "Multisession software development pattern". https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool . CE. https://anthropic.com/engineering/effective-context-engineering-for-ai-agents
    - MT describes a progress log, a feature checklist and an end-of-session update that records what was done and what remains. CE's compaction paragraph keeps "architectural decisions and unresolved bugs" and drops redundant output. MT suggests the developer can steer what is written ("Only write down information relevant to <topic>").
    - No source says "save durable facts, not chat transcripts" as a rule. The student training-status note is the lesson's own example.
    - Status: partly supported.

22. Memory plus context editing performed better than baseline in Anthropic's internal evaluation.
    - Source: CM. https://claude.com/blog/context-management
    - Reports 39 percent (memory tool plus context editing) and 29 percent (context editing alone) improvements over baseline, and an 84 percent token reduction in a 100-turn web-search evaluation. These come from Anthropic's internal agentic-search evaluation. The page is a product announcement dated Sep 29, 2025.
    - Status: supported. Optional; the plan does not need these numbers. Hedge them if used.

### Section 4: retrieval, just-in-time

23. Instead of loading all the data up front, an agent keeps lightweight identifiers (file paths, stored queries, web links) and loads content at runtime with tools. This is "just-in-time" retrieval.
    - Source: CE. https://anthropic.com/engineering/effective-context-engineering-for-ai-agents
    - Quoted fragment: "lightweight identifiers (file paths, stored queries, web links, etc.)". The "light index of machine, section, page" is the lesson's own application of this idea.
    - Status: supported.

24. Metadata (folder hierarchies, naming conventions, timestamps) gives an agent signals about what to fetch.
    - Source: CE. https://anthropic.com/engineering/effective-context-engineering-for-ai-agents
    - Quoted fragment: "Folder hierarchies, naming conventions, and timestamps all provide important signals" (from the fetch summary).
    - Status: supported.

25. Trade-off: runtime exploration is slower than retrieving pre-computed data. A hybrid strategy is possible.
    - Source: CE. https://anthropic.com/engineering/effective-context-engineering-for-ai-agents
    - Quoted fragment: "runtime exploration is slower than retrieving pre-computed data". CE suggests a hybrid for less dynamic content. It also advises "do the simplest thing that works".
    - Status: supported.

26. Retrieval means fetching text into the context window. The model does not already know the manual, and the retrieved text counts toward the window and the bill.
    - Source: Glossary, "RAG". https://platform.claude.com/docs/en/about-claude/glossary . Also Context windows. https://platform.claude.com/docs/en/build-with-claude/context-windows
    - The Glossary says retrieved data is "passed into the context window". It adds that the model does not necessarily retrieve it, but can with tool use and a retrieval function. It also says the result depends on the quality and relevance of what is retrieved.
    - Status: supported.

27. A wrong page returned gives a wrong but confident answer.
    - Source: Glossary, "RAG". https://platform.claude.com/docs/en/about-claude/glossary
    - Supports only the general point that "the effectiveness of RAG depends on the quality and relevance of the external knowledge base and the knowledge that is retrieved at runtime". Nothing says the answer will be confident.
    - Status: partly supported. Present the confidence as the lesson's reasoning, tied to Riley's earlier observation that chatbots state outdated facts with confidence.

### Section 5 and 6

28. Sub-agents with clean context windows are a further technique, and each returns a condensed summary, often 1,000 to 2,000 tokens.
    - Source: CE. https://anthropic.com/engineering/effective-context-engineering-for-ai-agents
    - The plan allows at most one forward-pointing sentence.
    - Status: supported.

29. Combining techniques: compaction keeps the active context small, and memory preserves information that must survive summarization.
    - Source: Memory tool, "Using with compaction". https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool
    - Status: supported.

## Failed or unsupported

Links that did not load or were not usable:
- https://www.anthropic.com/news/context-management returned a 308 redirect. I read the redirect target, https://claude.com/blog/context-management , instead. Cite that URL, or the original with a note that it redirects.
- The Messages API reference page was truncated (1.3M characters, only the first 100,000 read). I used it only for the "stateless multi-turn conversations" quote, which was in the part read.
- Not fetched, so not cited: the Contextual Retrieval article, the cookbook and the Claude Code compaction details. The plan leaves them out.
- The Glossary has no standalone entry that says the API is stateless. That claim rests on the Messages API reference and Context windows.

Plan claims with no source, or only partial support:
- "tokens = words x 1.3". No page gives a tokens-per-word figure. The Glossary gives about 3.5 English characters per token on older models, and about 30 percent more tokens on Claude 4.7 and later. Present 1.3 as a rough, labelled illustration. The two figures roughly agree, since 3.5 characters per token over about 5 characters per word is about 1.4 tokens per word.
- "The same question costs about 20 times more with the whole manual." This depends on invented numbers. No source supports it; label it as an illustration.
- A 40-page laser cutter manual in tokens. Invented; label it as an illustration.
- "Long contexts cost more per call". Supported only as "more input tokens, so proportionally more cost". No source says a long prompt has a higher rate, except Haiku 5.5 over 100,000 tokens.
- CE says nothing about cost or budget. The cost points rest on the Pricing page, not on the primary source.
- "Keep what the next step still needs; clear what has been used up" and "save = durable fact needed next visit". These are the lesson's rules of thumb. No source states them.
- The "will the next session need it, and is it a small fact about this student?" test. The lesson's own test.
- That a model with a bigger window still needs design (M-b). Supported by CW ("more context isn't automatically better") but not tested on specific products.
- That the model's training does not change (M-c). Implied by the memory tool being client-side files, but no page says it in those words.
- A whole conversation history is resent "by the program". The pages say the client or application resends it. It is not true of chat products such as claude.ai, which manage history themselves (CW footnote 1: chat interfaces can manage the window "first in, first out"). Limit the claim to calls made through the API.

## Conditions

- Context window sizes. CW says the window is up to 1M tokens depending on the model, and 200k for other models, as of the page read on 2026-12-06. The plan says not to teach window sizes as current. Say "limited"; use round invented numbers as an illustration.
- Prices. PR lists dollars per MTok that vary by model. Example: Sonnet 5.5 at $2 input and $10 output per MTok, as read on 2026-12-06. Prices change, so the lesson should use an invented price, labelled illustration, and not teach any listed price as current.
- Per-token rate versus prompt size. The rate is flat on Claude 4.6 and later models, except Haiku 5.5, where prompts over 100,000 tokens cost more. Cost still grows with the number of tokens sent.
- Token size. About 3.5 English characters per token (earlier models); about 30 percent more tokens on Claude 4.7 and later. Depends on model and language. "Words x 1.3" is an illustration only.
- Tool result clearing defaults (trigger 100,000 input tokens, keep 3 tool uses). From CEd, beta header `context-management-2025-06-27`, `clear_tool_uses_20250919`. Product-specific; do not teach as a general threshold. Illustration only if shown.
- Compaction. Server-side compaction is in beta for Claude 4.6 and later models (CW). CE's definition is general. The lesson should teach the idea, not the API.
- Context editing numbers (39 percent, 29 percent, 84 percent). Anthropic's internal evaluation of its own products, from a Sep 29, 2025 announcement. Hedge them if used; the lesson can leave them out.
- Context rot. CE says the effect appears across models and is a gradient, not a cliff. No threshold in tokens is given, so the lesson must not give one.
- Memory tool. Client-side: the application stores the files and runs the operations. Supported on the Claude 4 models and later, per MT. The lesson is conceptual; the plan leaves out the API and code.
- CE publication date: Sep 29, 2025 (per the fetch). The article states no cost figures.
- Sub-agent summary size, "often 1,000 to 2,000 tokens" (CE). Only if the forward-pointing sentence uses it; label it an illustration.
- Stateless API versus chat products. True for calls through the Messages API. Chat apps may manage history for the user (CW footnote).
- The plan's 40-page manual, the 20-times cost ratio, the 4-step booking trace and the training-status note are all invented examples. Label every number in them as an illustration.
- RESOURCES.md names this article as primary for "lesson 0002". This lesson is 0001. The plan already says to ignore that.
