# Sources for lesson 0001: context and memory in an agent (O3)

All four pages were fetched on 2026-12-06 and read in this session. The primary source loaded, so the planner's recalled claims were checked against the page itself.

Short names: ECE = "Effective context engineering for AI agents" (https://anthropic.com/engineering/effective-context-engineering-for-ai-agents, dated Sep 29, 2025 on the page). CW = "Context windows" (https://platform.claude.com/docs/en/build-with-claude/context-windows). MT = "Memory tool" (https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool). CR = "Introducing Contextual Retrieval" (https://anthropic.com/research/contextual-retrieval).

## Claims

### Section 1: the context window and tokens

1. The context window is all the text a model can reference when generating a response, including the response itself.
   - Source: Context windows (CW), https://platform.claude.com/docs/en/build-with-claude/context-windows
   - The page defines it as "all the text a language model can reference when generating a response, including the response itself", and calls it a "working memory", as distinct from the training data.
   - Status: supported.

2. The window holds the instructions (system prompt), tool descriptions, the conversation and every tool result; the model's output counts too.
   - Source: CW.
   - The page says everything in the request counts: the system prompt, every message including tool results, images and documents, and the tool definitions. The generated output counts as well.
   - Status: supported.

3. The window grows each step, and each call re-sends the whole history (the model keeps nothing between calls).
   - Source: CW.
   - Each turn's input phase "contains all previous conversation history plus the current user message". The output becomes part of the next turn's input, and previous turns are "preserved completely".
   - The page does not say "the model remembers nothing". That is an inference from the stateless request design. The lesson can state it as how the API works, with the CW diagram as the evidence.
   - Status: partly supported.

4. Tool descriptions also take up the window.
   - Source: CW (tool definitions count toward the window). ECE separately says bloated tool sets are a common failure mode.
   - Status: supported.

5. A token is the unit in which the window is counted.
   - Source: CW and ECE use "token" (ECE defines context as "the set of tokens included when sampling from a large-language model").
   - Neither page defines a token as a piece of a word. The lesson's plain definition ("a chunk of text, roughly a word or part of one") is not supported by a page I read. Either drop the rough size or hedge it, or add a source.
   - Status: partly supported.

6. Window sizes are in the hundreds of thousands to about a million tokens, depending on the model.
   - Source: CW.
   - 1M tokens for the listed newer models, including Sonnet 5.5, and 200k for other Claude models.
   - Status: supported. Use as an illustration only, because model lists change.

7. Billing: tokens are billed. Input tokens are billed as input and output tokens as output, and the kept history is billed as input on later requests.
   - Source: CW.
   - The page states this for thinking blocks that stay in the history, which "are billed as input tokens, like the rest of the conversation history". It also says long-context requests are billed at standard pricing, except on Haiku 5.5 above 100,000 tokens.
   - The page gives no per-token price. The lesson's price must be labelled as an invented illustration, with a pointer to the pricing page. I did not fetch the pricing page.
   - Status: partly supported (the mechanism is supported, the price is not).

8. Tokens can be counted before a request is sent.
   - Source: CW (the token counting API).
   - This is the plan's "left out" item 8. It is only noted here.
   - Status: supported.

### Section 2: finite and noisy (context rot, curation)

9. As the number of tokens grows, the model's accuracy and recall degrade. This is called context rot.
   - Source: ECE.
   - It cites needle-in-a-haystack benchmarks. "The model's ability to accurately recall information from that context decreases" as tokens grow.
   - Source: CW says the same: "As token count grows, accuracy and recall degrade, a phenomenon known as context rot".
   - Status: supported.

10. The degradation is gradual, not a cliff. Models stay capable at long contexts but lose precision.
    - Source: ECE.
    - Status: supported.

11. Context must be treated as a finite resource with diminishing returns. The aim is the smallest set of high-signal tokens that makes the desired outcome likely.
    - Source: ECE.
    - It says "Context, therefore, must be treated as a finite resource with diminishing marginal returns." The goal is "the smallest possible set of high-signal tokens".
    - Status: supported.

12. The reason given is an "attention budget": every token attends to every other (n squared pairwise relationships), and every new token depletes the budget.
    - Source: ECE.
    - This is optional depth. It is a mechanism, and the lesson can skip it. Training data skews to shorter sequences, which the article also gives as a reason.
    - Status: supported.

13. A bigger window is not automatically better. "More context isn't automatically better", and curating matters as much as capacity.
    - Source: CW.
    - Status: supported.

14. Extra tokens cost money at every step, so pasting all 40 manuals into every request costs more and answers worse.
    - Source: CW for billing and rot.
    - No source says "40 manuals" or "2,000 pages". That is the plan's own case.
    - Cross-check from CR: 200,000 tokens is about 500 pages. So about 2,000 pages is roughly 800,000 tokens (inference, an illustration). That would fit a 1M window on some models but not a 200k one.
    - Status: partly supported.

### Section 3: what persists between steps and between sessions

15. Between steps, whatever is "kept" is the program sending the history back in each call.
    - Source: CW (see claim 3). MT shows the same loop: Claude requests an operation, the application runs it and returns a tool_result, then "sends the conversation back so Claude can continue".
    - Status: supported.

16. The program, not the model, runs the tools (the closing of the gap from record 0002).
    - Source: MT.
    - It says the tool is client-side: "Claude requests file operations, and your application runs them".
    - Status: supported.

17. Between sessions, nothing persists unless the application saves it outside the window.
    - Source: MT.
    - The tool exists so Claude can "store and retrieve information across conversations" via files that "persist between sessions". The auto-added instruction says "Your context window might be reset at any moment, so you risk losing any progress that is not recorded". ECE says notes are "persisted to memory outside of the context window".
    - The plain statement that the model keeps nothing between sessions is an inference from these pages. It is not stated word for word.
    - Status: partly supported.

### Section 4: notes as memory, and compaction

18. Structured note-taking (agentic memory) means the agent regularly writes notes persisted to memory outside the context window, and reads them back later.
    - Source: ECE.
    - It says "a technique where the agent regularly writes notes persisted to memory outside of the context window", with Claude Code to-do lists and NOTES.md files as examples. The notes are pulled back into context at later times.
    - Status: supported.

19. Worked example from the article: an agent playing Pokemon kept a tally across thousands of steps, for example training Pikachu "for the last 1,234 steps" toward a 10-level target. The lesson may use it as a real example.
    - Source: ECE.
    - Status: supported.

20. A note is just text in a file or database that the application stores. The model does not change, so this is not training.
    - Source: MT.
    - "Memory lives entirely in your application." The application maps /memories onto real storage, such as "a per-user directory or keys in a database". The "not training" point is an inference. The pages describe files read back into the window and say nothing about model weights.
    - Status: partly supported.

21. For a per-student record loaded only for that student, the memory tool maps /memories onto "a per-user directory or keys in a database".
    - Source: MT.
    - The training-status schema `{student, machine, trained_on, date}` is the plan's own design, not from a source. Present it as an example.
    - Status: partly supported.

22. Compaction means summarising a conversation that is near the context limit and restarting with the summary. Some detail can be lost.
    - Source: ECE.
    - In Claude Code the model keeps architectural decisions, unresolved bugs and implementation details, drops redundant tool outputs, and continues with the summary plus the five most recently accessed files. It advises tuning for recall first, then precision.
    - Source: CW describes server-side compaction as automatically summarising earlier parts of the conversation so it can continue past the limit.
    - "May lose detail" is implied by the article's recall-first advice. The page does not state it directly, so hedge it.
    - Status: supported (the loss of detail is partly supported).

23. Compaction and notes differ. Compaction is for extensive back-and-forth within a session. Note-taking is for iterative work with clear milestones. They can be combined.
    - Source: ECE (the "choosing among them" section). MT, "Using with compaction": "compaction keeps the active context small... memory preserves the information that must survive summarization".
    - The plan's "weekly summary versus archived dated report" analogy is the plan's own analogy, not a source claim.
    - Status: supported.

24. Notes survive across sessions; compaction does not by itself.
    - Source: MT, multisession pattern. Each new session "opens by reading those memory files", and before ending, a session updates the progress log.
    - That compaction alone does not survive a session is an inference from this contrast. The pages do not say it outright.
    - Status: partly supported.

### Section 5: retrieval, just in time

25. A just-in-time approach keeps lightweight identifiers (file paths, stored queries, links) in context and loads the data at runtime with tools, instead of loading everything up front.
    - Source: ECE.
    - Status: supported.

26. Metadata such as folder structure, names and timestamps helps the agent decide what to load. Progressive disclosure lets it find context step by step.
    - Source: ECE.
    - Status: supported.

27. A light index (machine, manual, section) in context, with a fetch tool such as `read_manual_page` for the one page needed, is the right shape.
    - Source: ECE supports the pattern (identifiers in context, fetch on demand).
    - The names `read_manual_page` and "machine, manual, section" are the plan's own design.
    - Status: partly supported.

28. The program fetches the page and adds it to the window. The model does not search the manual itself.
    - Source: MT (tool use is client-side) and the loop description in claim 15.
    - Status: supported.

29. Trade-off: runtime exploration is slower than pre-computed retrieval and needs good guidance, or the agent wastes context.
    - Source: ECE.
    - Status: supported.

30. Plain chunks can lose their context, and Contextual Retrieval fixes this by adding a short, chunk-specific explanation (about 50 to 100 tokens per chunk) before embedding and indexing.
    - Source: CR.
    - Example on the page: a chunk saying "The company's revenue grew by 3% over the previous quarter" does not name the company or the period.
    - Status: supported.

31. Contextual Retrieval reported results: the top-20 retrieval failure rate fell from 5.7% to 3.7% (35%) with contextual embeddings, to 2.9% (49%) with BM25 added, and to 1.9% (67%) with reranking.
    - Source: CR.
    - These are the article's own test results on its datasets. The plan only wants one sentence, so the lesson does not need the numbers. If it quotes them, mark them as illustration.
    - Status: supported.

32. A knowledge base smaller than about 200,000 tokens (about 500 pages) can be put whole in the prompt without retrieval.
    - Source: CR.
    - This matters for the lesson's decision. The 40 manuals (about 2,000 pages in the plan's case) are well above that figure. The threshold is the article's guidance, not a law.
    - Status: supported.

### Hybrid and other items (margin notes, or left out)

33. Hybrid: some data is retrieved up front for speed, and the agent explores further as needed. Claude Code loads CLAUDE.md files up front and uses glob and grep for just-in-time retrieval.
    - Source: ECE. The article says "do the simplest thing that works" will likely remain the best guidance.
    - The plan allows this in a margin note.
    - Status: supported.

34. Tool result clearing is a lightweight form of compaction.
    - Source: ECE. CW lists it under context editing.
    - Status: supported.

35. The memory tool is client-side, uses a /memories directory, and exposes the commands view, create, str_replace, insert, delete and rename. Path validation is the application's job.
    - Source: MT.
    - Margin-note or Go further material only.
    - Status: supported.

36. Sub-agents with clean context windows return a summary of about 1,000-2,000 tokens (left out of the lesson).
    - Source: ECE. Noted for completeness only.
    - Status: supported.

37. The primary source frames context engineering as curating and maintaining the best set of tokens during inference, as the progression from prompt engineering. It also calls it iterative.
    - Source: ECE.
    - Status: supported.

## Failed or unsupported

Links that did not load: none. All four pages loaded in this session.

Plan claims with no or partial support:

- "A token is ..." in plain words (such as "roughly a word or a part of a word"). No page I read defines it. Use a short plain definition of the lesson's own, or fetch a tokenizer or glossary page before drafting.
- Any price per million tokens. None of the four pages gives one. The plan already says to call it illustrative and point to the pricing page. I did not fetch the pricing page.
- "The model remembers nothing between calls" and "nothing survives between sessions unless saved". These are well grounded in the pages' descriptions, but no page states them in these words. Present them as how the API works (CW's input phase), not as a quotation.
- "Compaction may lose detail". It is implied by ECE's recall-versus-precision tuning, not stated outright.
- "Memory is not training; the model does not change". Inferred, not stated on any page.
- The 40 manuals, the 2,000 pages, the `read_manual_page` tool, the training-status record fields and the booking-case numbers (3,000 and 1,500 tokens, four steps). These are the plan's own illustrations. No source supports them as facts, so label them as made up for the lesson.
- The plan's recall of the primary source held up. Everything it attributes to ECE (context rot, finite resource, compaction, note-taking, just-in-time retrieval, hybrid, sub-agents) is on the page. One nuance: the article's compaction detail concerns Claude Code, not agents in general.
- RESOURCES.md says the Context windows page covers "how it grows turn by turn, limits and token counting". Confirmed.
- Community pointer: RESOURCES.md has none (Wisdom: "None added yet"). I did not search for one, so the lesson should say so honestly.

## Conditions

- Window sizes (200k and 1M tokens): hold for the Claude models the Context windows page lists today (checked 2026-12-06); the list changes with each release. Present as illustration, not a fixed number.
- "Smaller than 200,000 tokens (about 500 pages) needs no retrieval": the Contextual Retrieval article's guidance, with prompt caching assumed to make it cheaper. Illustration. The pages-to-tokens ratio depends on the text.
- Cost arithmetic in Practice A (3,000 tokens growing by 1,500 over four steps, so 21,000 input tokens in total): this is plain arithmetic that follows from the whole history being re-sent each step. The price per million tokens is invented and must be labelled "illustration", with a pointer to the pricing page. Real calls may also use prompt caching, which changes the price but not the window size (CW: caching "changes what you pay for those tokens, not whether they count"). Output tokens are billed separately and are left out of the calculation.
- Context rot: the article describes a gradient, not a threshold. No token count is given where recall drops, so the lesson must not quote one.
- Compaction details (five most recent files, what is kept): specific to Claude Code as described in the Sep 2025 article. Do not present as a general rule.
- Memory tool: a client-side tool, so memory lives wherever the application puts it. Behaviour above applies to the docs as shown on 2026-12-06. API detail is left out of the lesson body.
- Contextual Retrieval figures (5.7%, 3.7%, 2.9%, 1.9%; 35%, 49%, 67%): the article's results, depending on its datasets, embedding models and top-20 setting. If quoted at all, use as illustration.
- Rule of thumb in Practice B ("needed next session -> note; needed every step -> window; needed sometimes and large -> fetch"): the plan's own simplification, consistent with ECE's choices among compaction, notes and just-in-time retrieval. Present as a rule of thumb and illustration, not an official rule.
- "Do the simplest thing that works" (ECE): the article's own recommendation, and a fair frame for the small-budget case.
