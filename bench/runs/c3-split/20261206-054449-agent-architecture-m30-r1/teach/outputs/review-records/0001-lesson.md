# Review record: lesson 0001, context and memory in an agent (O3)

Passes run: 2. Pass 1 verdict: revise. Pass 2 verdict: revise (fixed without a third review).

## Pass 1

**T. Facts**
- T2 (a "30,000-token" question against 30,000 words in the practice): fixed; the question now says 40,000 tokens, matching 60 pages × 500 words ÷ 0.75.
- T3 (preload/retrieve rule stated as fact): fixed; labelled as the lesson's own rule of thumb in section 3 and the summary. The article advises hybrids and "the simplest thing that works".
- T4 (attention reasoning cited to the Context windows docs): fixed; now cited to the Anthropic engineering article, https://anthropic.com/engineering/effective-context-engineering-for-ai-agents.

**P. Pedagogy**
- P2 (undefined terms): fixed; system prompt, tool definitions, attention and kerf are defined where they first appear.
- P4 (practice not faded): fixed; the sort task, note task and finish-the-plan task each have a Set up step with the rule and numbers in place.
- P5 (worked example showed one of five items): fixed; the worked example now also does the laser manual and the training status.

**A.** No findings.

**Q.**
- Q1 (about 5% to 8% over length): accepted; inside the bench range of 2,700 to 6,750 words.
- Q4 (footer names quiz 0002 before it existed): fixed by writing quizzes/0002.json and keys/0002.json with the lesson.

## Pass 2

- T3 (the 60× saving ignores the retrieval call): fixed; the solution and the worked example now say that the saving is a ceiling, because each retrieval adds a call that re-sends the context (Context windows docs).
- P4 (Hint 2 pointed at an item already worked; the note hint said "two" conclusions): fixed; Hint 2 now points at the calendar and conversation, and the note hint says one conclusion.
- A3 (booking saved in the note while the calendar is the source of truth): fixed with a clause saying the calendar stays the source of truth and the note records only that a booking was made.
- Q1 (about 5,000 words, 10% to 15% over budget): left; the length is inside the bench range. The old A and B lines in the finish-the-plan solution were meant to go but the removal did not run, so that text remains.
- Q3 (the request slices in Figure 1 are barely visible): optional, left; the caption explains them.
