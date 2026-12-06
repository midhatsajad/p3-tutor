# Sources for lesson 0001: context-and-memory-in-an-agent (objective O3)

All pages below were fetched in this session on 2026-12-06. Primary source: "Effective context engineering for AI agents" (Anthropic Engineering, dated 29 Sep 2025 in the fetched summary). Note: WebFetch returns a model-made summary of each page, so the quoted fragments are as the summary reported them; the writer should confirm each quote against the live page before quoting.

Short names used below:
- ART = https://anthropic.com/engineering/effective-context-engineering-for-ai-agents
- CW = https://platform.claude.com/docs/en/build-with-claude/context-windows (Docs: Context windows)
- MEM = https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool (Docs: Memory tool)
- CM = https://claude.com/blog/context-management (Managing context on the Claude Developer Platform; the RESOURCES.md URL https://www.anthropic.com/news/context-management redirects here with a 308)
- OAI = https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them (What are tokens and how to count them)
- MS = https://learn.microsoft.com/dotnet/ai/conceptual/understanding-tokens (Understanding tokens, .NET, Microsoft Learn, updated 2026-03-26)

## Claims

### Section 0 and 2: the loop and what is kept between steps

1. Each model call receives the whole conversation so far (history plus the new message), and the output becomes part of the next input.
   - Source: CW, "How the context window works".
   - The page says each turn has an input phase with "all previous conversation history plus the current user message", and the output "becomes part of the input for the next turn". Tool results count as part of the messages.
   - Status: supported.

2. The model itself keeps nothing between calls; the program re-sends the context each time.
   - Source: CW (same section); MEM, "Implement the memory handler".
   - CW shows previous turns being carried forward in the request, which implies the sender must re-send them. MEM shows the application running the tool-use loop and "sends the conversation back so Claude can continue". Neither page uses the word "stateless", so the lesson should state this as what the docs describe (the request carries the history), not quote a "stateless" line.
   - Status: partly supported.

3. The context grows at each step of an agent loop, and everything in the request counts toward the window: system prompt, every message including tool results, and tool definitions; the output counts too.
   - Source: CW.
   - The page lists the system prompt, messages (including tool results, images, documents), tool definitions, and the generated output as all counting.
   - Status: supported.

4. Clearing old tool results is one way to shrink the context.
   - Sources: ART ("Tool result clearing" described as one of the lightest forms of compaction); CW ("Tool result clearing: Clear old tool results in agentic workflows"); CM (context editing "automatically clears stale tool calls and results" as the window nears its limit).
   - Status: supported.

5. Compaction means summarizing the conversation when it nears the limit and continuing in a new window with the summary.
   - Sources: ART (compaction is "summarizing its contents, and reinitiating a new context window with the summary"); CW ("automatically summarizes earlier parts of the conversation on the server").
   - ART adds that Claude Code's compaction keeps architectural decisions, unresolved bugs and implementation details, and discards redundant tool output.
   - Status: supported.

6. A tool-using model asks for an action and the application runs it and returns the result.
   - Source: MEM ("Claude requests file operations, and your application runs them"; "the standard tool-use loop").
   - ART defines an agent as "LLMs autonomously using tools in a loop".
   - Status: supported.

### Section 1: tokens, the window and context rot

7. A token is a chunk of text, and about 1 token is roughly three-quarters of a word (100 tokens is about 75 words) for English.
   - Source: OAI says 1 token is about 4 characters, about three-quarters of a word, and 100 tokens about 75 words, and that these are estimates and other languages differ. MS says text is broken into tokens, "words, character sets, or combinations of words and punctuation".
   - Status: supported. The ratio is an English estimate from OpenAI's tokenizer; Claude's tokenizer may differ (see Conditions).

8. The context window is the most text the model can handle in one call, and it covers input plus output.
   - Sources: CW (the window is "all the text a language model can reference when generating a response, including the response itself"; it "holds the conversation history plus the new output"); MS (a combined maximum that covers both input and output tokens).
   - Status: supported.

9. Providers charge by tokens, for input and output, and the price can differ for the two.
   - Source: MS, "Token-based pricing and rate limiting" (cost depends on input and output tokens; "Pricing might differ between input and output").
   - Status: supported.

10. Cost of a request = tokens x price per million tokens / 1,000,000 (arithmetic, with made-up prices).
    - No page needed for the arithmetic. I did not fetch a price page. Prices in the lesson must be marked as made-up illustrations, as the plan says.
    - Status: supported by MS for the principle (per-token pricing); the numbers are the writer's own.

11. Context rot: as the token count grows, accuracy and recall fall, so "fits in the window" is not "works well".
    - Sources: ART ("the model's ability to accurately recall information from that context decreases"; degradation is a gradient, not a hard cliff; context is a finite resource with an "attention budget"); CW ("more context isn't automatically better. As token count grows, accuracy and recall degrade, a phenomenon known as context rot").
    - Status: supported.

12. Short reason for context rot (one sentence only, per the plan): every token attends to every other token, giving n-squared pairwise relationships, and models have less training experience with very long sequences.
    - Source: ART, as summarized.
    - Status: supported. The plan says to keep this to one sentence.

13. Window sizes are limited and depend on the model (200k or up to 1M tokens in the Claude docs today).
    - Source: CW, "Context window sizes by model": some models have 1M tokens, "Other Claude models have a 200k-token context window".
    - Status: supported (but only as an illustration, see Conditions).

14. A bigger window does not solve memory: it is still finite, still billed by token, and curating what is in it matters as much as how much space there is.
    - Source: CW ("This makes curating what's in context just as important as how much space is available").
    - The "gone at session end" part is covered under claim 19.
    - Status: partly supported (the finite and rot parts are directly supported; "costs per token" is by MS, claim 9).

15. Context engineering aims for "the smallest possible set of high-signal tokens".
    - Source: ART.
    - Status: supported.

### Section 3: retrieval, preload versus just-in-time

16. Just-in-time retrieval keeps lightweight references (file paths, stored queries, links) in context and loads the data with tools at runtime.
    - Source: ART.
    - Status: supported.

17. The traditional approach retrieves relevant data before inference (embedding-based) and puts it in the prompt.
    - Source: ART.
    - Status: supported.

18. Trade-off: runtime exploration is slower than retrieving up front and needs good guidance, or the agent wastes context. Just-in-time keeps the context focused.
    - Sources: ART (the trade-off is that runtime exploration is slower and needs good guidance); MEM ("Rather than loading all relevant information up front... This keeps the active context focused on the current task").
    - Status: supported.

19. The plan's other side of the trade-off (preloading is "fast and simple but costly and noisy") is a reasonable reading, not a quoted claim.
    - ART supports "up front for speed" (hybrid section) and context rot supports "noisy" (claim 11), but no page says "preloading is costly and noisy" in these words. The lesson can present it as a consequence of claims 3, 9 and 11, not as a quotation.
    - Status: partly supported.

20. Metadata such as folder names, file names and timestamps helps an agent decide what is relevant (the "index" idea).
    - Source: ART.
    - Status: supported.

21. Hybrid: retrieve some data up front for speed and explore the rest; Claude Code loads CLAUDE.md files up front and uses glob and grep just in time.
    - Source: ART.
    - Status: supported.

22. The model asks for retrieval and the program runs the tool; the result is added to the context.
    - Sources: MEM (client-side tool, application runs each request and returns the result in a tool_result block); ART (tools at runtime).
    - Status: supported. MEM describes the memory tool; the same loop applies to any tool, as MEM links to "the standard tool-use loop".

### Section 4: notes as memory between sessions

23. Structured note-taking: the agent writes notes outside the context window and reads them back later.
    - Source: ART (persistent notes outside the context window, reloaded later; examples are a to-do list and a NOTES.md file).
    - Status: supported.

24. The memory tool stores files that persist across conversations, in a directory the application controls.
    - Source: MEM ("store and retrieve information across conversations in a directory of memory files"; "Memory lives entirely in your application").
    - Status: supported.

25. The program, not the model, performs the saving: Claude requests the file operation, and the application runs it against storage it controls.
    - Source: MEM ("Claude only requests memory operations. Your application runs each request"); CM (runs client-side through tool calls).
    - Status: supported.

26. At the start of a task the model checks the memory and reads relevant files; only what is read comes into the context.
    - Source: MEM ("Claude automatically checks its memory directory before starting a task"; the example reads only the relevant files); the "ASSUME INTERRUPTION" system-prompt text says the context window may be reset and progress not recorded in memory is lost.
    - Status: supported.

27. The model keeps nothing between sessions; what is not saved outside the window is lost.
    - Source: MEM (the injected prompt: "Your context window might be reset at any moment, so you risk losing any progress that is not recorded in your memory directory"); CW.
    - Status: supported.

28. Worth saving: progress, decisions, status and milestones; the memory pattern for multi-session work uses a progress log and a checklist, and the last step of a session updates the log.
    - Sources: MEM ("record status / progress / thoughts"; multisession pattern); ART (the Pokemon example tracks progress; compaction keeps decisions and unresolved issues).
    - Status: supported.

29. Not worth saving: raw tool output and chit-chat.
    - Source: ART says compaction discards redundant tool output; MEM says you can guide the model to "Only write down information relevant to <topic>", and that file sizes should be capped. No page says "do not save raw tool output in notes" outright.
    - Status: partly supported. Present as a design rule consistent with the sources, not as a quote.

30. Notes stored by the application should be controlled for size and expiry, and may need filtering of sensitive data (one caution line on student data).
    - Source: MEM, "Security considerations" (sensitive information; file storage size; memory expiration; the application is responsible).
    - Status: supported.

31. Notes are not the model learning: the memory tool is files read back in as text; the model's weights do not change.
    - Source: MEM describes files in a directory read through tool calls; no page says "the weights do not change". See Failed or unsupported.
    - Status: partly supported (the mechanism is shown, the weights sentence is the writer's inference).

32. Context editing and the memory tool work together: editing removes stale content so work can continue; memory preserves what must survive.
    - Sources: CM; MEM ("compaction keeps the active context small... memory preserves the information that must survive summarization").
    - Status: supported.

### Section 5 and 6: decision, forward pointers, Go further

33. Compaction suits extended back-and-forth, note-taking suits iterative work with clear milestones, and sub-agents suit parallel research.
    - Source: ART.
    - Status: supported (one line only, per the plan).

34. Sub-agents work in clean context windows and return condensed summaries, often 1,000-2,000 tokens.
    - Source: ART.
    - Status: supported (forward pointer only).

35. "Do the simplest thing that works" is the article's default recommendation.
    - Source: ART.
    - Status: supported.

36. Prompt caching changes what you pay for tokens, not whether they count toward the window (forward pointer, no term).
    - Source: CW ("changes what you pay for those tokens, not whether they count").
    - Status: supported.

37. The Anthropic memory tool and context editing exist as products (Go further only): memory tool is client-side, with six commands (view, create, str_replace, insert, delete, rename); context editing clears old tool results.
    - Sources: MEM; CM; CW.
    - Status: supported.

38. The Context windows docs, the Memory tool docs and the context management article all link back to the primary article as the broader pattern.
    - Source: CW (Tip box), MEM (intro).
    - Status: supported.

## Failed or unsupported

Links that did not load as expected:
- https://www.anthropic.com/news/context-management (the RESOURCES.md URL): returned a 308 redirect to https://claude.com/blog/context-management. I fetched the redirect target and cited that. The RESOURCES.md entry should be updated by its owner, not by this task.
- https://js.langchain.com/docs/concepts/tokens: redirected to a generic LangChain overview page, so it was not used. The token rule of thumb is cited from OAI instead.

Plan claims with no or thin support:
- "The model's weights do not change; notes are not retraining" (claim 31): no page read says this in words. The lesson can say it as the mechanism (text files read back into context) and tie it to record 0001; do not attribute the weights sentence to a source.
- "Preloading is costly and noisy" (claim 19): inference from token pricing and context rot; no source states it directly.
- "Do not save raw tool output or chit-chat" (claim 29): a design rule, not stated outright in any page.
- "The model keeps nothing between calls" (claim 2): the docs show history being carried in each request but do not use a "stateless" statement. Also, quiz 0001 is ungraded, so the lesson should teach it, as the plan says.
- The tunnel-face, shift-supervisor, geotechnical-report and handover-log analogies: these are the lesson's own and need no source, but must be labelled as analogies.
- The 60-page manual, 200-page CNC manual, 80-page laser cutter manual and the page-to-token conversions: made-up case sizes. A page-to-token figure is not in any source read (OAI gives words per token only). The writer should state an assumed words-per-page (for example 500) and mark it as an assumption.
- All prices: no price page fetched; the plan already says they are illustrative.
- Community guidance: RESOURCES.md has no vetted community, so none is cited.

## Conditions

- 1 token is about 0.75 English words or about 4 characters (OAI). Holds for English text and OpenAI's tokenizer; it is an estimate, other languages and code differ, and other model families (including Claude) tokenize differently. Present as an illustration.
- Context window sizes: up to 1M tokens on some Claude models, 200k on the others (CW, as of the page fetched 2026-12-06). Model-specific and changing. Present as an illustration; the lesson should not name models, to stay within "no comparing products".
- Context rot is a gradient, not a cliff (ART). The article gives no threshold, so the lesson must not state a number (no "after X tokens").
- Cost formula: cost = tokens x (price per 1,000,000 tokens) / 1,000,000, with separate input and output prices (MS: "Pricing might differ between input and output"). All prices in the lesson are made-up round numbers; illustration.
- The cost of re-sending: each call re-sends the context, so the input tokens billed across a loop add up (follows from claims 1 and 9). Prompt caching can change the price of the repeated part (CW), but is out of scope; one forward sentence at most.
- Sub-agent summaries of "often 1,000-2,000 tokens" (ART): a typical figure from the article, for forward pointer only; illustration.
- Context editing and memory tool benchmark numbers (39% and 29% improvement, 84% token reduction; CM, 29 Sep 2025): internal Anthropic evaluations, with Claude Sonnet 4.5, in public beta at the time. Recommended not to use in the lesson, because they are vendor-internal and tied to a model and a date. If used, label as the vendor's own test.
- Memory tool specifics (the /memories directory, six commands, client-side handler; MEM, as of 2026-12-06): Anthropic API specifics. Mention in "Go further" only, as the plan says. The memory tool was in public beta at the 29 Sep 2025 launch (ART) and is shown as stable in the current docs: the two sources differ on status; use the docs (more recent).
- The article is dated 29 Sep 2025 and the docs pages are current as of 2026-12-06; where they differ (for example the memory tool's beta/stable status, model names), use the docs.
- "Retrieval is a tool that returns the right page": simplification for this lesson. ART describes just-in-time retrieval with file paths and search tools (glob, grep); the lesson's "get page" tool is a made-up example. Illustration.
- Per-student note example ("completed laser cutter safety training on 3 Oct; booked Friday 14:00; asked about kerf"): the lesson's own invented example; illustration.
