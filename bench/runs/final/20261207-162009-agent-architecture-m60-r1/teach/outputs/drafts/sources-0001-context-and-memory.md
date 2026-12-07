# Sources: lesson 0001, context-and-memory (objective O3)

All pages were read on 2026-12-07 through WebFetch, which converts or summarizes pages with a small model.
Quoted fragments are as the fetch returned them.
Search-result summaries are not cited.

Source keys used below:

- [CE] Anthropic Engineering, "Effective context engineering for AI agents" (Sep 29, 2025): https://anthropic.com/engineering/effective-context-engineering-for-ai-agents
- [CW] Claude Platform Docs, "Context windows": https://platform.claude.com/docs/en/build-with-claude/context-windows
- [MSG] Claude Platform Docs, "Using the Messages API": https://platform.claude.com/docs/en/build-with-claude/working-with-messages
- [GL] Claude Platform Docs, "Glossary": https://platform.claude.com/docs/en/about-claude/glossary
- [TOOL] Claude Platform Docs, "How tool use works": https://platform.claude.com/docs/en/agents-and-tools/tool-use/how-tool-use-works
- [MEM] Claude Platform Docs, "Memory tool": https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool
- [EDIT] Claude Platform Docs, "Context editing": https://platform.claude.com/docs/en/build-with-claude/context-editing
- [COMP] Claude Platform Docs, "Compaction overview": https://platform.claude.com/docs/en/build-with-claude/compaction
- [PRICE] Claude Platform Docs, "Pricing": https://platform.claude.com/docs/en/about-claude/pricing
- [LC] LangChain Docs, "Memory overview": https://docs.langchain.com/oss/python/concepts/memory
- [CR] Anthropic, "Contextual Retrieval" (Sep 19, 2024): https://anthropic.com/news/contextual-retrieval
- [CHROMA] Chroma Technical Report, "Context Rot" (Jul 14, 2025): https://www.trychroma.com/research/context-rot
- [LIM] Liu et al., "Lost in the Middle" (abstract only): https://arxiv.org/abs/2307.03172

## Claims

### Opening and warm-up

**C1. Context is the set of tokens given to the model for a call; memory kept outside it must be brought back in to be used.**
Sources: [CE], [MEM].
[CE]: "Context refers to the set of tokens included when sampling from a large-language model (LLM)." [MEM] says memory files persist outside the context window and are read back on demand.
Status: supported.

**C2. When it answers, a model can draw on what it learned in training and what is in its context window.**
Source: [GL].
The window is described as working memory, distinct from the training data.
Status: supported.

**C3. In the agent loop the model asks for an action, the program runs it, the result goes back, and this repeats until the model stops asking.**
Source: [TOOL].
For client tools the application loops while the stop reason is tool use. The loop can also end for other reasons, such as a token limit or a refusal.
Status: supported.

### Section 1: a model call keeps nothing

**C4. By default the API keeps no conversation between calls, so the program sends the full history with each request.**
Source: [MSG].
"By default, the Messages API is stateless, so you send the full conversation history with each request." The same page describes an opt-in beta, message threads, in which the API keeps the conversation for a short time. See Conditions.
Status: supported (as a default, for this API).

**C5. The program continues a conversation by appending the model's reply and then the next user message to a `messages` list.**
Source: [MSG].
Shown with a Python example; the reply's content is appended unchanged as an `assistant` message.
Status: supported.

**C6. Each call's input holds all earlier history plus the new item, and the output becomes part of later input.**
Source: [CW].
Input is all previous history plus the current message; the response becomes input for the next turn.
Status: supported.

**C7. The model does not run tools: it emits a request, the program runs it and sends the result back.**
Source: [TOOL].
"The model never runs anything on its own." The page adds that for server tools the provider's servers run the code.
Status: supported (state it for the program's own tools).

**C8. One user request that needs tools takes more than one model call.**
Source: [TOOL].
Every client tool call is a round trip with a new request. The model can ask for several tools in one response, so calls do not equal tools plus one in every case.
Status: supported.

**C9. A follow-up such as "and on Saturday?" works because the earlier messages are sent again with it.**
Sources: [MSG], [CW].
Follows directly from C4 and C6.
Status: supported.

### Section 2: tokens, window, cost

**C10. A token is the unit of text a model reads and writes, and may be a word, part of a word or a character.**
Source: [GL].
Tokens are the smallest units and can be words, subwords, characters or bytes. Counts differ between models and languages.
Status: supported.

**C11. The context window is the limit on the text one call can work with, including the reply.**
Sources: [CW], [GL].
[CW]: "all the text a language model can reference when generating a response, including the response itself." [GL] words it as the text the model can look back on.
Status: supported.

**C12. Instructions, tool definitions, messages, tool results and the reply all count toward the window.**
Source: [CW].
Lists the system prompt, every message including tool results, images and documents, tool definitions, and the generated output including thinking.
Status: supported.

**C13. Input tokens, including tool definitions and tool results, are billed, and resent history is billed again on later requests.**
Sources: [PRICE], [CW].
[PRICE] bills all input tokens sent, including tools and tool results. [CW] says kept blocks in later requests are "billed as input tokens, like the rest of the conversation history."
Status: supported.

**C14. Output tokens are billed too, at a higher price per token than input.**
Source: [PRICE].
Every current model in the table has an output price of five times its base input price. This matters because the plan's calculations ignore output.
Status: supported.

**C15. Prompt caching can make real bills lower, but cached tokens still count toward the window.**
Sources: [PRICE], [CW].
Cache reads are priced at a fraction of base input. Cache writes cost more than base input, so caching is not free in every case.
Status: supported.

**C16. A call over the window limit cannot simply carry on as is.**
Source: [CW].
Input alone over the window returns a 400 error. If input plus the requested output exceeds it, newer models accept the request and may stop mid-reply at the limit. The page notes that some chat interfaces drop the oldest content instead.
Status: supported.

**C17. The window is not the model's long-term memory.**
Sources: [GL], [LC].
[GL] calls the window a working memory; [LC] places long-term memory in a separate store used across conversations.
Status: supported.

**C18. Input cost equals input tokens times the price per million, divided by 1,000,000.**
Source: [PRICE].
The pricing page's worked example computes cost this way.
Status: supported. The $3 price is not the current price of every model; see Conditions.

### Section 3: context as a limited budget

**C19. Context is a finite resource with diminishing returns.**
Source: [CE].
"Context, therefore, must be treated as a finite resource with diminishing marginal returns."
Status: supported.

**C20. As the number of tokens in context grows, the model's ability to recall information from it accurately declines ("context rot").**
Sources: [CE], [CW], [CHROMA].
[CE] and [CW] state it. [CHROMA], testing 18 models, found "performance grows increasingly unreliable as input length grows." Chroma does not explain the mechanism and used deliberately simple tasks.
Status: supported.

**C21. Material that fits in the window can still be used poorly, depending on where it sits and what surrounds it.**
Sources: [LIM], [LC].
[LIM] found accuracy highest when the relevant text was at the start or end and much lower in the middle. [LC] says most models still perform poorly over long contexts. [LIM] is from 2023 and tested older models.
Status: supported.

**C22. The aim is the smallest set of high-value tokens that does the job.**
Source: [CE].
"finding the smallest possible set of high-signal tokens that maximize the likelihood of some desired outcome." Smallest does not mean short: needed information stays.
Status: supported.

**C23. Stale or off-topic material can distract the model, and long contexts cost more and respond more slowly.**
Source: [LC].
The page says both.
Status: supported.

### Section 4: clearing tool results and compaction

**C24. An agent running in a loop keeps producing material, so the program has to choose what stays.**
Source: [CE].
"An agent running in a loop generates more and more data that could be relevant for the next turn of inference."
Status: supported.

**C25. Tool result clearing removes old tool results that are no longer needed, and is a light, relatively safe form of compaction.**
Source: [CE].
"One of the safest lightest touch forms of compaction is tool result clearing".
Status: supported.

**C26. In one provider's implementation, the oldest results are replaced by a placeholder, the tool calls stay visible by default, and the program's own history is unchanged.**
Source: [EDIT].
Clearing is applied server-side before the model sees the prompt; recent tool uses are kept. This is a beta feature.
Status: supported (provider specific; the plan leaves vendor features out).

**C27. Compaction summarizes a conversation nearing the limit and continues from the summary in a fresh window.**
Sources: [CE], [COMP].
[COMP] describes replacing older turns with a summary, and notes recent turns can be kept word for word. It also gives quality, not only the limit, as a reason to compact.
Status: supported.

**C28. A summary can lose details that turn out to matter later.**
Sources: [CE], [EDIT].
[CE]: "overly aggressive compaction can result in the loss of subtle but critical context". [EDIT] lists tasks needing precise recall of early details as a less ideal use of its SDK compaction.
Status: supported.

**C29. A good summary keeps things like decisions and unresolved problems and drops redundant tool output.**
Sources: [CE], [EDIT].
[CE] describes this for a coding tool. [EDIT]'s default summary prompt also keeps user preferences, failed approaches and promises made.
Status: supported (examples, not a guarantee).

### Section 5: between sessions

**C30. Short-term memory covers one conversation (thread).**
Source: [LC].
"Short-term memory lets your application remember previous interactions within a single thread or conversation." The page says a thread's state can be saved to a database and resumed, so short-term does not mean "only in RAM" or "only in the window".
Status: supported.

**C31. Long-term memory keeps information across conversations or sessions, in a store the application manages.**
Sources: [LC], [MEM].
[LC] stores it as JSON documents in a store. [MEM]: "Memory lives entirely in your application."
Status: supported.

**C32. Saved information is used in a later session only if it is read back and given to the model.**
Sources: [MEM], [MSG].
A later conversation continues from the same memory when the memory tool is enabled and the handler serves the same store; reads come back as tool results. The program may also load it itself at session start (inference from C4).
Status: supported.

**C33. Saving a memory does not retrain the model.**
Sources: [MEM], [GL].
Neither says this in these words. [MEM] says memory lives in the application; [GL] defines fine-tuning as further training, a separate process.
Status: partly supported.

### Section 6: notes as memory

**C34. In structured note-taking, the agent regularly writes notes to storage outside the window and pulls them back later.**
Source: [CE].
Examples include a to-do list and a NOTES.md file.
Status: supported.

**C35. The model only requests a memory write or read; the program performs it and controls the storage.**
Source: [MEM].
"Claude requests file operations, and your application runs them."
Status: supported.

**C36. Notes can carry information through compaction or a context reset during a long task.**
Source: [MEM].
Memory preserves information that must survive summarization, but only what was actually written down.
Status: supported.

**C37. Stored information can go out of date, so it needs updating or removing.**
Sources: [LC], [MEM].
[LC] speaks of techniques to "remove or forget stale information" and of updating a profile; [MEM] suggests keeping files up to date and expiring unused ones. The [LC] remark may concern conversation history more than long-term stores.
Status: partly supported.

**C38. Facts with an official record (training status, bookings) should be read from that record, not trusted from a note.**
Sources: [TOOL], [CE].
[TOOL] says current data such as database contents needs a tool to fetch it; [CE] describes loading data at runtime. Neither compares a note with a system of record. Present as a design recommendation with its reason.
Status: partly supported.

### Section 7: retrieval as memory

**C39. Retrieval keeps documents outside the window, fetches the relevant parts and adds them to the model's input.**
Sources: [CR], [GL].
[CR]: "RAG is a method that retrieves relevant information from a knowledge base and appends it to the user's prompt."
Status: supported.

**C40. Documents are usually split into chunks of no more than a few hundred tokens.**
Source: [CR].
Stated as usual practice in that article's pipeline.
Status: supported. The plan's 3,000-token "manual section" is much larger; see Conditions.

**C41. The model itself need not do the retrieving; it can do so by asking for a search tool.**
Source: [GL].
Retrieval happens at runtime, by the program or through tool use with a retrieval function.
Status: supported.

**C42. Just-in-time retrieval keeps lightweight references and loads data at runtime with tools, instead of loading it all up front.**
Source: [CE].
References include file paths, stored queries and links.
Status: supported.

**C43. Fetching at runtime is slower than using data retrieved in advance, and a mix of both is often sensible.**
Source: [CE].
"runtime exploration is slower than retrieving pre-computed data." The article says the most effective agents might use a hybrid.
Status: supported.

**C44. A small enough knowledge base can be put into the prompt whole, without retrieval.**
Source: [CR].
The article's cutoff is under 200,000 tokens (about 500 pages), paired with prompt caching.
Status: supported. This cuts against a simple "long manual means retrieve" message; see Conditions.

**C45. Retrieval can miss the relevant section.**
Sources: [CR], [GL].
[CR] measured a 5.7% top-20 retrieval failure rate for its baseline, on its own test data. [GL] says effectiveness depends on the quality and relevance of what is retrieved.
Status: supported.

**C46. The answer should cite the manual page so the student can check it.**
Source: [GL].
The page says retrieval can be particularly useful for tasks that require explicit citation of sources. It does not say citing is required or that citations are always correct.
Status: partly supported.

**C47. With retrieval the model sees only the retrieved parts, not the whole manual.**
Sources: [CR], [GL].
Only the retrieved chunks are appended to the input.
Status: supported.

**C48. A short rules sheet needed by nearly every question should be included rather than retrieved.**
Sources: [CR], [CE].
[CR] supports including small material whole; [CE] supports a hybrid with some data loaded up front. Neither states a "needed by nearly every question" rule.
Status: partly supported.

### Section 8: the assistant's memory design

**C49. The three sorting questions (needed on nearly every call, must survive the session, can change) lead to the placement of each item.**
Sources: [CE], [LC].
The sources support the placements' ingredients (up-front versus just-in-time, short versus long term, stale data), not this three-question test. Present it as the lesson's own aid.
Status: partly supported.

### Section 9 and go further

**C50. Community link: the LangChain Forum is active and has current threads on agent memory and retrieval.**
Sources: LangChain Forum latest topics, https://forum.langchain.com/latest ; about page, https://forum.langchain.com/about
The latest list showed posts dated Dec 7, 2026, including recent memory and retrieval threads; the about page showed 712 posts and 235 active users in 30 days.
Status: supported. Use this instead of the Letta forum. It is a forum run around one framework, so say so. Individual posts are community opinion.

**C51. The Letta forum named in the plan and in RESOURCES.md has been deprecated.**
Source: "Deprecating the forum", https://forum.letta.com/t/deprecating-the-forum/205 (Jun 29, 2026).
"we are deprecating the Letta forum to limit our maintenance surface." It points users to Letta's Discord for technical support. The old welcome page still loads and shows no notice.
Status: sources differ (RESOURCES.md lists it as a place for questions; use the announcement). The Discord server was not read or checked.

## Failed or unsupported

### Links that did not load

None. Every URL cited above loaded.

### Link that loaded but should not be used

- https://forum.letta.com/t/welcome-to-the-letta-community-forum/23 : the forum is deprecated (C51). Replace it in the lesson's Go further. RESOURCES.md was not edited.

### Not fully read

- [EDIT] is long: the first 100,000 characters were read as a summary and the rest from offset 85,000.
- [LIM]: abstract only.
- [CE] was returned as a summary with short quotes, not the full text.

### Plan claims without support, or contradicted

- "Saved memory does not retrain the model": no page says it directly (C33).
- "A saved note is less reliable than the official record; read training status and bookings from the record": reasoning only, no direct source (C38).
- "The answer should cite the page": only loosely supported (C46).
- "A short sheet needed by nearly every question should be included": partly (C48).
- The three sorting questions and the four placement categories: the lesson's own framework (C49).
- "A model call keeps nothing", stated absolutely: true by default, but one provider now has a beta that stores the conversation briefly (C4). Hedge with "by default" or "in the setup this lesson uses".
- Practice B's framing that a long manual calls for retrieval: [CR] says material under 200,000 tokens can simply be included, and one 90,000-token manual is under that. Justify retrieval here by cost per call, focus (C20) and eight manuals together, not by one manual failing to fit.
- "Eight manuals do not fit": true only for the made-up 200,000 window. 720,000 tokens would fit in the 1M windows [CW] lists for many current models.
- The toolbox talk analogy ("briefed on 3 hazards remembers better than one read the whole manual"): no source was sought or read. Present it as a picture, not as a research finding. The same applies to the other analogies.
- No source read says that putting safety rules in context makes the model always follow them. Do not claim it.

## Conditions

| Number or rule | Condition it depends on | Present as |
|---|---|---|
| $3 per million input tokens | Matches Claude Sonnet 4.6 on [PRICE] as read 2026-12-07; Sonnet 5.5 and Sonnet 5 are $2, Opus 5.5 is $4, Haiku 4.5 is $1. Prices change and differ by model. | illustration |
| Output cost ignored | [PRICE] lists output at five times input, so real request costs are higher than the lesson's figures. Say so beside every total. | illustration |
| Worked totals: 8,600 tokens (about $0.026); 8,150 (about $0.024); 183,550 (about $0.55); about 21 times | Arithmetic checked and correct under the plan's made-up sizes and price, with no caching and output excluded. The 21 times compares a two-call whole-manual run with a three-call retrieval run; any search cost is also left out. | illustration |
| Instructions and tools = 1,500 tokens | Made up. Real requests with tools also carry a provider-added tool-use system prompt (286 tokens on Sonnet 5.5 with automatic tool choice, per [PRICE]); treat it as inside the 1,500. | illustration |
| 600 tokens per page; 150-page manual = 90,000 tokens | Made up. [CR]'s "200,000 tokens is about 500 pages" implies about 400 per page; [GL] and [PRICE] say Claude 4.7 and later produce about 30% more tokens than earlier models for the same text. Use the plan's figure as a round number only. | illustration |
| Window of 200,000 tokens | [CW]: many current Claude models have 1M; other Claude models have 200k. Specific to one provider and date. | illustration |
| 3,000-token manual section | Made up. Larger than the "few hundred tokens" typical chunk in [CR]; call it a section made of several chunks, or say sizes vary. | illustration |
| Chunks of a few hundred tokens | [CR]'s 2024 description of a typical pipeline; chunk size is a design choice (left out of this lesson). | illustration |
| Include the whole knowledge base under 200,000 tokens (about 500 pages) | [CR], Sep 2024, assumes prompt caching and was written for the models of that time. A guideline, not a limit. It differs in emphasis from [CE] and [CW], which say more context can reduce accuracy; the lesson should treat "small enough to include" as depending on cost, window and tested answer quality. | illustration, if mentioned |
| 5.7% retrieval failure rate | [CR]'s own datasets, top-20 chunks, baseline method. Not a general rate. | omit, or illustration |
| Stateless by default | Claude Messages API. Message threads (beta) keep a conversation: plan for expiry 5 minutes after the last stored response, deleted within 1 hour of last use ([MSG]). Not a session memory. | rule with "by default" |
| Everything resent is billed again | Holds without prompt caching; caching lowers the price of reused input but cached tokens still count toward the window. | rule with condition |
| Over-limit behaviour | Provider and model specific ([CW]). The plan keeps this general. | rule, general wording |
| Context rot | Observed trend across tested models; size of the effect varies by model and task. Do not give a threshold: no source read gives one that applies generally. | tendency, not a law |
| Tool result clearing defaults (trigger 100,000 input tokens, keep 3) | One provider's beta feature ([EDIT]). | omit |
| Compaction features | [COMP]: beta, provider specific. | omit specifics |
| Any token counts in section 4's before-and-after history | Made up. | illustration |
| Forum activity figures | Snapshot of 2026-12-07. | omit from lesson |
