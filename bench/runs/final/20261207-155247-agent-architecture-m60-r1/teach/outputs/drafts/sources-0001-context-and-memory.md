# Sources: lesson 0001, context-and-memory (objective O3)

All pages read 2026-12-07.
WebFetch returned some pages (the primary source, Contextual Retrieval, OpenAI, context editing, Chroma, arXiv) as a reader model's summary with short quotes, not as full text.
Quoted fragments from those pages are as that reader reported them.

## Claims

Short names used below:

- **CE** = [Effective context engineering for AI agents](https://anthropic.com/engineering/effective-context-engineering-for-ai-agents) (primary source)
- **CW** = [Claude Platform docs: Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)
- **MSG** = [Claude Platform docs: Using the Messages API](https://platform.claude.com/docs/en/build-with-claude/working-with-messages)
- **TOOL** = [Claude Platform docs: How tool use works](https://platform.claude.com/docs/en/agents-and-tools/tool-use/how-tool-use-works)
- **GL** = [Claude Platform docs: Glossary](https://platform.claude.com/docs/en/about-claude/glossary)
- **PR** = [Claude Platform docs: Pricing](https://platform.claude.com/docs/en/about-claude/pricing)
- **MEM** = [Claude Platform docs: Memory tool](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool)
- **EDIT** = [Claude Platform docs: Context editing](https://platform.claude.com/docs/en/build-with-claude/context-editing)
- **COMP** = [Claude Platform docs: Compaction overview](https://platform.claude.com/docs/en/build-with-claude/compaction)
- **COMPD** = [Claude Platform docs: Compaction on demand](https://platform.claude.com/docs/en/build-with-claude/compaction-on-demand)
- **CR** = [Anthropic: Contextual Retrieval](https://www.anthropic.com/engineering/contextual-retrieval) (also loaded at https://anthropic.com/research/contextual-retrieval, the URL in RESOURCES.md)
- **OAI** = [OpenAI docs: Conversation state](https://developers.openai.com/api/docs/guides/conversation-state)
- **OAIT** = [OpenAI Help: What are tokens and how to count them](https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them)
- **CHR** = [Chroma: Context Rot](https://trychroma.com/research/context-rot)
- **LIM** = [Liu et al.: Lost in the Middle](https://arxiv.org/abs/2307.03172) (abstract only)

### Sections 0 and 1: opening and warm-up

**C1. A model's knowledge in a call comes from its training and from what is in its context.**
Source: CW; GL (RAG).
Says: the window is the model's working memory, distinct from the training corpus; retrieval lets a model use information beyond training data. Quote: "This is different from the large corpus of data the language model was trained on".
Status: supported.

**C2. The model only requests a tool; the program (or, for some tools, the provider's servers) runs it, and the result goes back into the conversation.**
Source: TOOL.
Says: the model emits a structured request, your code or the provider's servers run it, and the result is sent in the next request. Quote: "The model never runs anything on its own."
Status: supported.

### Section 2: context window and tokens

**C3. A token is a small unit of text (a word, part of a word, or a character) that the model processes.**
Source: GL; OAIT.
Says: tokens can be words, subwords, characters or bytes.
Status: supported.

**C4. Rough English token sizes: about 4 characters or three-quarters of a word per token, varying by model and language.**
Source: OAIT; GL.
Says: OAIT gives about 4 characters, 100 tokens for about 75 words. GL gives about 3.5 characters for older Claude models, and about 30 percent more tokens for the same text on newer ones. Quote (GL): "the number of characters a token represents depends on the model and the language."
Status: sources differ.

**C5. The context window is all the text the model can reference when generating a response, including the response itself.**
Source: CW; CE; GL.
Says: CW as stated; CE defines context as the tokens included when sampling from the model. Quote (CW): "all the text a language model can reference when generating a response, including the response itself."
Status: supported.

**C6. Instructions (system prompt), tool definitions, all messages, tool requests, tool results, documents and the generated reply all count toward the window.**
Source: CW; PR (tool use pricing).
Says: everything in the request counts, plus the output; tool names, descriptions, schemas, tool requests and results are tokens. Quote (CW): "Everything in the request counts toward the context window".
Status: supported.

**C7. The window has a limited size, measured in tokens, that depends on the model.**
Source: CW; OAI.
Says: CW lists up to 1M tokens for some Claude models and 200k for others; OAI describes a per-request maximum covering input and output.
Status: supported.

**C8. A document stored on the server but not put into the request is not in the window.**
Source: CW; TOOL.
Says: only what the request carries (and the output) counts; a model gets outside data only through what is sent, for example a tool result. This follows from the two pages rather than being stated as a sentence.
Status: supported.

### Section 3: kept between steps

**C9. By default each model call is independent and stateless, so the program sends the conversation history again with each request.**
Source: MSG; OAI.
Says: both state it. Quote (MSG): "By default, the Messages API is stateless, so you send the full conversation history with each request."
Status: supported.

**C10. In a tool loop, each step is a new request containing the earlier messages, the model's tool request and the tool result.**
Source: TOOL.
Says: step 4 of the loop sends the original messages, the assistant response and the tool result; repeat while the model asks for tools.
Status: supported.
Note: this applies to tools the program runs. Provider-run tools can loop inside one request, so write "for the tools your program runs".

**C11. The history can be held as a list of role-and-content entries that the program appends to.**
Source: MSG.
Says: examples show `messages` as a list of dicts with `role` and `content`; the response is appended as an `assistant` message and tool results go in a `user` message (TOOL).
Status: supported.

**C12. Some services can store the history for you, but the model still receives it and earlier tokens still cost input.**
Source: OAI; MSG.
Says: OAI offers stored conversations and response chaining; MSG mentions beta message threads that are short-lived. Quote (OAI): "all previous input tokens for responses in the chain are billed as input tokens in the API."
Status: supported (billing statement is OpenAI's, for `previous_response_id`).

**C13. If the history outgrows the window, it does not fix itself: what happens depends on the service (an error, a stopped or truncated reply, or trimming that someone built).**
Source: CW; OAI.
Says: CW: input over the window returns a 400 error; chat interfaces can drop oldest turns first. OAI: output past the limit may be truncated.
Status: sources differ (by product). Say "an error or a cut-off reply, unless something trims it".

**C14. If the program drops the calendar result before the next call, the model cannot see it and cannot reliably report Friday's availability from it.**
Source: MSG; TOOL.
Says: follows from statelessness: the model gets the result only if the request carries it.
Status: supported (an inference from C9 and C10). A model might still guess, so do not say it "will say it does not know".

### Section 4: growth and cost

**C15. History accumulates as the conversation or loop goes on.**
Source: CW; CE.
Says: each message and response accumulates and earlier turns are preserved. Quote (CE): "An agent running in a loop generates more and more data".
Status: supported.

**C16. Input tokens are billed on every call, so content that stays in the history is paid for again each time it is sent.**
Source: PR; OAI; CW.
Says: price depends on total input tokens sent, including tools; earlier input in a chain is billed again.
Status: supported.

**C17. Output tokens are billed too, usually at a higher price per token than input.**
Source: PR.
Says: output price is 5 times the base input price for the listed models (for example Sonnet 5.5: 2 and 10 dollars per million).
Status: supported (one provider).

**C18. Cost of input = tokens x price per million / 1,000,000.**
Source: PR (worked example).
Says: the page computes 50,000 x 4 / 1,000,000 = 0.20 dollars.
Status: supported.

**C19. Prompt caching changes the price of repeated input, not whether it occupies the window.**
Source: CW; PR.
Says: cache reads are priced at a fraction of base input. Quote (CW): "prompt caching changes what you pay for those tokens, not whether they count."
Status: supported.

**C20. Worked figures: inputs 1,600; 1,900; 5,900; 6,100; total 15,500; 0.0465 dollars. Whole manual: 61,900; 62,100; total 127,500; 0.3825 dollars; 382.50 against 46.50 per 1,000 requests.**
Source: the plan's invented figures; formula from PR.
Says: arithmetic rechecked and correct. The 3 dollar price equals the listed base input price of Claude Sonnet 4.6, but other models differ.
Status: supported (as an illustration only).

### Section 5: more is not better

**C21. Context is a finite resource; a model has a limited attention budget and each token draws on it.**
Source: CE.
Says: as stated. Quote: "Context, therefore, must be treated as a finite resource with diminishing marginal returns."
Status: supported.

**C22. Context rot: as the number of tokens in the window grows, the model's ability to recall information from it accurately declines.**
Source: CE; CW; CHR.
Says: all three; CHR tested 18 models and found performance less reliable as input grew. Quote (CE): "the model's ability to accurately recall information from that context decreases".
Status: supported.

**C23. Irrelevant or similar-but-wrong text can make the model miss or confuse what matters.**
Source: CHR; CE.
Says: CHR: distractors (related text that does not answer the question) lower performance, more so in long inputs. CE warns of context pollution. Quote (CHR): "Even a single distractor reduces performance relative to the baseline."
Status: supported (CHR's controlled tests; "can", not "will").

**C24. Stale text, such as an old settings table beside a revised one, can mislead the model.**
Source: CHR (nearest evidence).
Says: no page read tests outdated versus current versions. An old table is like a distractor, which is an analogy. CE does not say outdated information in context harms the model; its only "stale" is about search indexes.
Status: partly supported. Do not attribute to CE; word as a risk: "the model may use the wrong one".

**C25. Where information sits in a long input can affect whether the model uses it.**
Source: LIM.
Says: performance is often best when the relevant text is at the start or end, worse in the middle. Quote: "significantly degrades when models must access relevant information in the middle of long contexts".
Status: supported (optional; 2023 models).

**C26. A bigger window does not remove the problem; aim for the smallest set of high-value tokens that does the job.**
Source: CE; CW.
Says: CE: windows of all sizes face context pollution. Quote (CE): "find the smallest set of high-signal tokens that maximize the likelihood of your desired outcome". CW: more context is not automatically better.
Status: supported.

### Section 6: clearing old results and compaction

**C27. Compaction replaces older history with a summary; the conversation continues from the summary.**
Source: CE; COMP; COMPD.
Says: CE: summarize a conversation near the window limit and start a new window with it. Quote (COMP): "Compaction replaces the older turns of a conversation with a summary".
Status: supported.
Note: CE describes it as triggered near the limit; COMPD lets the application choose when. Recent turns can be kept word for word.

**C28. A good summary keeps decisions and unresolved problems and drops redundant tool output.**
Source: CE.
Says: the example keeps architectural decisions, unresolved bugs and implementation details, and discards redundant tool outputs or messages.
Status: supported (CE's example is a coding agent).

**C29. A summary can lose detail that matters later.**
Source: CE; COMPD.
Says: COMPD says images and documents in summarized messages are gone, and a custom prompt is for when the default summary drops something. Quote (CE): "overly aggressive compaction can result in the loss of subtle but critical context".
Status: supported.

**C30. Making the summary is itself a model call that costs tokens.**
Source: COMPD.
Says: the summarization call is billed and rate-limited like any other request.
Status: supported (one provider's feature; true of any summary written by a model).

**C31. Clearing old tool results removes their content once it is no longer needed, and is a light, relatively safe form of compaction.**
Source: CE; EDIT.
Says: EDIT replaces each cleared result with a placeholder and, by default, keeps the tool call visible. Quote (CE): "One of the safest lightest touch forms of compaction is tool result clearing".
Status: supported.
Note: CE and the docs differ in naming. CE calls clearing a form of compaction; the plan (and COMP) separate "clear by rule" from "summarize". Suggested wording: "two ways to shrink history; the source counts clearing as the lightest form of compaction".

**C32. A cleared result is no longer visible to the model; if needed again, it has to be fetched again or have been saved elsewhere.**
Source: EDIT.
Says: the model sees only the placeholder; the client keeps the full history; the memory tool can save important results first.
Status: supported. Re-running a tool works only if the data can still be fetched.

**C33. Sub-agents with their own context windows are a third technique for long tasks, returning condensed summaries.**
Source: CE.
Says: as stated.
Status: supported.

### Section 7: between sessions

**C34. Between sessions, information reaches the model only if it was saved outside the window and is put back in (or fetched) later.**
Source: MEM; MSG.
Says: memory files persist in storage the application controls, and a later conversation continues from them only if the handler serves the same store. Quote (MEM): "Memory lives entirely in your application."
Status: supported.
Note: say "the program or service". Some chat products have built-in memory features, which are also saved storage; no page on them was read.

**C35. History (what was said), a saved record (what the program chose to keep) and the system of record (the current truth, such as the calendar or training database) are different things.**
Source: TOOL; MEM.
Says: TOOL says current data in a database needs a tool to fetch it; MEM describes saved files. Neither uses this three-way distinction or the term "system of record".
Status: partly supported. Present it as a design distinction for this lesson.

**C36. Facts that change and are owned by another system should be looked up live, because a saved copy can go stale.**
Source: TOOL; MEM; CE.
Says: fresh or external data needs a tool (TOOL); MEM advises keeping memory up to date; CE favors loading data at run time. Quote (TOOL): "Anything outside the training data or specific to your system needs a tool to fetch it."
Status: partly supported. The stale-copy reason is design reasoning, not a quoted rule.

**C37. Saved data needs rules about sensitive content and retention, and the application is responsible for them.**
Source: MEM (security considerations).
Says: the application should filter sensitive data and consider deleting old memory files.
Status: supported (says nothing about student-record law or university policy).

### Section 8: notes as memory

**C38. In structured note-taking, the agent regularly writes notes stored outside the window and reads them back later.**
Source: CE.
Says: as stated; also called agentic memory. Quote: "the agent regularly writes notes persisted to memory outside of the context window".
Status: supported.

**C39. The model asks to write or read a note through a tool; the program does the storing and returns the result.**
Source: MEM; TOOL.
Says: the model requests file operations and the application runs them on storage it controls. Quote (MEM): "Claude requests file operations, and your application runs them."
Status: supported (memory tool is one vendor's example; do not name it, per the plan).

**C40. Notes let an agent carry progress and open items across context resets and sessions without keeping everything in the window.**
Source: CE; MEM.
Says: both; CE's example reads notes after a reset and continues.
Status: supported.

**C41. A good note is short, relevant, organized and kept up to date.**
Source: MEM (prompting guidance); CE (high-signal tokens).
Says: MEM suggests keeping memory coherent, up to date and organized, and limiting what is written to relevant topics.
Status: partly supported. "Do not copy facts that change" and the three-candidate-note criteria are the lesson's own.

**C42. Saving notes or adding documents does not train the model; training means further adjusting the model on data.**
Source: GL (fine-tuning); MEM; GL (RAG).
Says: fine-tuning is further training on additional data; memory and retrieved documents live outside the model and are passed into the context. Quote (GL): "Fine-tuning is the process of further training a pretrained language model using additional data."
Status: supported (inference across the pages). It says nothing about a provider's policy on using submitted data for training, so write "saving a note does not by itself retrain the model".

### Section 9: retrieval as memory

**C43. Retrieval keeps material outside the window and adds only the relevant parts to the model's input when a question comes in.**
Source: GL (RAG); CR.
Says: relevant information is retrieved from an external knowledge base and passed with the query.
Status: supported.

**C44. Documents are usually split into chunks (small pieces, often no more than a few hundred tokens), and the best-matching ones are added to the prompt.**
Source: CR.
Says: as stated, then the top-ranked chunks go into the prompt. Quote: "usually no more than a few hundred tokens".
Status: supported (one source for the size; "typical", not a rule).

**C45. Keyword search matches exact terms and suits things like error codes.**
Source: CR.
Says: the BM25 method finds the exact string for a query such as "Error code TS-999", which meaning-based search may miss.
Status: supported.

**C46. Meaning-based search matches text with similar meaning even in different words, but can miss exact terms.**
Source: CR.
Says: embedding models capture semantic relationships but can overlook exact matches. Quote: "embedding models excel at capturing semantic relationships".
Status: supported. The "cut edge is charred" example is the plan's own and was not tested by any source.

**C47. The two kinds of search can be combined.**
Source: CR.
Says: combining them reduced retrieval failures in its tests.
Status: supported (optional; helps avoid presenting the section 9 choice as either/or).

**C48. Just-in-time retrieval: the agent keeps lightweight references and loads data with tools when needed.**
Source: CE; MEM.
Says: references are file paths, stored queries, web links. Quote (CE): "maintain lightweight identifiers (file paths, stored queries, web links, etc.)".
Status: supported. "Titles and page numbers" is the lesson's adaptation of these examples.

**C49. Just-in-time lookup is slower than fetching prepared data and needs good guidance; some agents mix upfront and just-in-time loading.**
Source: CE.
Says: as stated. Quote: "runtime exploration is slower than retrieving pre-computed data".
Status: supported.

**C50. A small knowledge base can be put into the prompt whole instead of using retrieval.**
Source: CR; CW; PR.
Says: CR gives under 200,000 tokens (about 500 pages), helped by prompt caching (2024-09-19). CW now lists larger windows but warns of context rot; PR bills every input token. Quote (CR): "If your knowledge base is smaller than 200,000 tokens (about 500 pages of material)".
Status: sources differ (on how freely to do it). Use "a short manual may simply go in whole" and weigh cost and focus; do not present 200,000 as a current threshold.

**C51. Retrieval can miss the right passage, so the model sees only what was retrieved, not the whole manual.**
Source: CR.
Says: in its tests the baseline failed to retrieve relevant material in the top 20 chunks 5.7 percent of the time; improved methods reduced this but not to zero.
Status: supported.

**C52. If the retrieved chunks do not answer the question, the assistant should search again or say it was not found.**
Source: GL (RAG).
Says: output quality depends on what is retrieved. No page read states this behavior rule.
Status: partly supported. Present as the design rule the team chooses, and note that a model does not follow it automatically.

### Section 10: choosing where each piece lives

**C53. Material needed on every call can be loaded up front; large or occasional material can be fetched when needed; the choice depends on the task.**
Source: CE.
Says: describes upfront, just-in-time and hybrid strategies.
Status: partly supported. The five places (always in context, session history, saved, retrieved, live lookup) and the printed decision rules are the plan's synthesis, not the source's taxonomy.

**C54. Compaction suits long back-and-forth; note-taking suits work with clear milestones; multiple agents suit complex parallel research.**
Source: CE.
Says: as stated.
Status: supported (optional).

### Sections 11 and 12: summary and go further

**C55. "Context engineering" is the practice of curating which tokens go into the model's context.**
Source: CE.
Says: as stated.
Status: supported.

**C56. The Letta forum has an Agent Design category for building agents with memory.**
Source: [Letta community forum categories](https://forum.letta.com/categories).
Says: Agent Design is for tips on "building stateful agents with Letta"; 7 topics shown; announcements come from the Letta developer team.
Status: supported. It is specific to one product and looked small; no recent-activity dates were shown and no threads were read.

## Failed or unsupported

### Links

No link failed to load.
Limits on what was read: LIM abstract only; the Letta page listed categories only; the last 2,113 characters of EDIT were not read; the threshold-compaction page was not read; the publication date of CE (2025-09-29, from RESOURCES.md) was not confirmed by the fetch.

### Plan claims without support, or contradicted

- Idea 4 and the misconceptions table: CE does not support that **stale** text makes the model miss things (C24). Its context rot is about the amount of text. Hedge, and cite CHR for similar-but-wrong text.
- Idea 6: the term **system of record** and the three-way distinction have no source (C35). Present as the lesson's own framing.
- Section 9 practice, step 4: **"answer only from what is in the window, otherwise search again or say not found"** has no source (C52). Present as a design choice.
- Section 10: the **five places and the six printed rules** have no source as a scheme (C53). Present as a working rule of thumb for this assistant.
- Section 8 practice: the **criteria for a poor note** are only partly supported (C41).
- The misconception **"a saved note is as good as the live record"** rests on design reasoning only (C36).
- **Token sizes of pages, manuals, tool descriptions and records** in the plan are invented. No source supports them as typical.
- The analogies, the makerspace cases, laser and printer settings (including "80 C") and the "charred edge" search example are invented. Do not state any setting as correct for a real machine.

## Conditions

| Number or rule | Condition it depends on | Lesson treatment |
|---|---|---|
| About 4 characters or 0.75 word per token | OpenAI's rule of thumb for English; Anthropic gives about 3.5 characters for older Claude models and about 30 percent more tokens on Claude 4.7 and later. Use "very roughly three-quarters of a word, varies by model", because it is the simplest and the lesson compares no providers | illustration |
| Rough token-size table (section 2) | Invented. For a cross-check only: CR's 200,000 tokens for about 500 pages implies about 400 tokens a page, so 60,000 tokens is roughly 150 pages and 4,000 roughly 10; varies with layout and tokenizer | illustration |
| Window sizes (1M, 200k) | Claude models listed on CW on 2026-12-07; the plan leaves them out | leave out |
| Overflow behavior | Claude API: 400 error for oversize input; newer models may stop mid-reply. OpenAI: possible truncation. Product-specific | one general sentence |
| Input price 3 dollars per million tokens | Invented for the exercise. PR on 2026-12-07 lists base input from 0.10 to 10 dollars across current and older Claude models (Sonnet 5.5: 2; Sonnet 4.6: 3) | illustration |
| 600, 900, 100, 300, 4,000, 200, 60,000 tokens; four calls | Invented | illustration |
| 0.0465, 0.3825, 46.50, 382.50 dollars | Input only, no caching, no output tokens, no extra tool-use system prompt (PR lists a few hundred tokens per call), history resent in full, manual never cleared. Say these are left out so the totals are a lower bound before any caching discount | illustration |
| "Whole manual costs more" | Holds without caching; caching can lower the price of the repeats considerably (C19) | one sentence pointing to the cost lesson |
| Output price about 5 times input | Claude price list, 2026-12-07; other providers differ. Say only "output is billed too" | leave the ratio out |
| Cleared or compacted history | EDIT and COMP features are provider-specific and several are in beta; defaults (100,000-token trigger, keep 3 tool results) are not needed | describe the method only |
| Context rot | Direction of effect shown across tested models (CHR July 2025, CE 2025); size varies by model and task; no threshold exists | "can", no number |
| Position effect (LIM) | 2023 models, question answering and key-value retrieval | optional, hedged |
| Chunks of a few hundred tokens | CR's description of typical practice, 2024 | illustration |
| 200,000 tokens / 500 pages whole-in-prompt | CR, 2024-09-19, with prompt caching; dated | do not present as a current threshold |
| 5.7 percent retrieval failure | CR's datasets, embedding-only baseline, top 20 chunks; not a rate for the makerspace manuals | leave out, or illustration |
| Keyword for codes, meaning for descriptions | A starting rule of thumb from how the methods work (CR); combining them is common | rule of thumb |
| "The program keeps the history" | Default stateless API; stored-conversation services exist (C12) | say "by default" |
| "The program runs the tool" | Client-run tools; some tools run on the provider's servers (C2, C10) | say "your program runs your tools" |
