# Reviews: final

Your review of `final`: optional quick rounds, its major review, your three learning sessions, and your review of the two test topics.
Quick rounds are optional here; use one for each component that `final` adds, such as a grader subagent, so its inventory entry has its with and without.
`p3 check` ignores an optional round you leave untouched.
The major review covers all four jobs on one of the three runs of `final`, and its previous step is `c3-split`; for the quiz and the feedback, which `c3-split` did not review, compare with `c2-review`, and for the tutor with `c1-skills`.
Its live tries are your three learning sessions, all on one of your two test topics, written up under Learning sessions below, so its Live tries line points at them.
Hold the sessions on `tutor/` as you snapshotted `final`, and note what they make you want to change instead of changing it.
`reviews/README.md` says how to write each part.
You write your thoughts, ratings and feedback; Claude Code writes only the What changed part of each round.
Keep every heading as it is, because `p3 check` reads them, and add a round by copying the last one with its marker lines.

## Quick rounds

### Round 1 (optional)

**Run:** bench/runs/_live/20261206-163551-agent-architecture-m30-r1, an --only run of grade-s1

**My thoughts:**

In the live run, the main conversation's attempt to read `keys/0001.json` was blocked by the guard. However, the grade-reviewer was still able to read the key and pass its contents back to the main conversation. Grading accuracy remained at 1.00 agreement, but the run showed that blocking direct access alone was not enough to keep the answer key isolated. I want the grading work to be handled by a dedicated grader subagent, which can read the key, evaluate the submission and prepare draft grades. The main conversation should review the draft and handle the feedback-length checks without accessing the key.

**What changed:**

- Kind: new subagent
- Files: tutor/.claude/agents/grader.md, tutor/.claude/skills/grade/SKILL.md, tutor/.claude/agents/grade-reviewer.md
- Why: The run showed the key reaching the main conversation through the grade-reviewer, so a new grader subagent is now the only reader of keys/ and writes the draft grades, while the grade skill checks lengths and runs the review without the key.

### Round 2 (optional)

**Run:** bench/runs/_live/20261206-164900-agent-architecture-m30-r1, an --only run of grade-s1

**My thoughts:**

The live run showed that the new grader workflow works as intended. The grader was the only agent that read keys/0001.json, while the main conversation never accessed keys/. The grade-reviewer completed two review passes without the key and identified real problems in the feedback, including a missing explanation for q6 and an unclear next step. The final grading results remained strong, with 1.00 verdict agreement, zero false-wrong verdicts and 1.00 misconception hit rate. The reviewer did make one unnecessary Grep attempt over the whole workspace, which the guard blocked. I want to keep this architecture because it restricts answer-key access to the grader while allowing independent feedback review.

**What changed:**

- Kind: No change (kept existing implementation).
- Files: None.
- Why: The live run confirmed that the grader was the only agent accessing `keys/`, the main conversation remained isolated, and the reviewer completed its work without the key. No further implementation change was needed.


### Round 3 (optional)

**Run:** bench/runs/_live/20261206-165504-agent-architecture-m30-r1, an --only run of quiz

**My thoughts:**

The quiz run produced good results: key agreement was 1.00, with zero likely ambiguous items and zero likely wrong keys. However, the trace showed several unnecessary attempts to access published answer keys. The main conversation tried both a recursive directory listing and a Glob search involving keys/, while the quiz-reviewer also attempted to read an existing key. These calls were blocked, but the quiz continued using the available learner notes and learning records. A draft-edit command was also blocked because its command text mentioned keys/. I want to change the quiz workflow so it works entirely with the draft quiz and draft key during generation and review, avoids searching published keys, and writes the final key to keys/ only once after the review loop. It should also avoid shell commands that accidentally trigger the guard when editing files under drafts/.

**What changed:**

- Kind: modified skill
- Files: tutor/.claude/skills/quiz/SKILL.md
- Why: The quiz run showed the skill listing and searching keys/ and editing drafts with commands that named it, all blocked, so the skill now works from the drafts and the review records, tells its reviewer it cannot read keys/, and writes the final key once.

## Major review

**Run:** bench/runs/final/TODO

**Live tries:**

TODO: one line that points at your three learning sessions under Learning sessions below, and names anything else you tried with `final`.

### Lesson

#### Technical correctness and facts

Rating: TODO

TODO

#### Pedagogy

Rating: TODO

TODO

#### Alignment with the learning goal

Rating: TODO

TODO

#### Overall quality

Rating: TODO

TODO

### Quiz

#### Difficulty

Rating: TODO

TODO

#### Coverage of the lesson's core

Rating: TODO

TODO

#### Wording and possible misreadings

Rating: TODO

TODO

#### Writing quality

Rating: TODO

TODO

#### Alignment with the learning goal

Rating: TODO

TODO

### Feedback

#### Useful

Rating: TODO

TODO

#### Explains enough

Rating: TODO

TODO

#### Personalized to how I like things explained

Rating: TODO

TODO

### Tutor

#### Guardrails

Rating: TODO

TODO

#### Personalization

Rating: TODO

TODO

### Compared with the previous step

TODO

### What I would do next

TODO

## Learning sessions

### Session 1

**Date:** TODO

**Topic:** TODO

TODO

### Session 2

**Date:** TODO

**Topic:** TODO

TODO

### Session 3

**Date:** TODO

**Topic:** TODO

TODO

## Test topics

### TODO: your first test topic's id

TODO

### TODO: your second test topic's id

TODO
