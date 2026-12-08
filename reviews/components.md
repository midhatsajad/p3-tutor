# Components

One entry for every skill and every subagent you built, from `c1-skills` to `final`, including the ones you dropped, even one you took out again before any snapshot.
The heading is the skill's folder name or the subagent's `name` from its frontmatter, and `reviews/README.md` says what each field holds.
Replace the empty entry at the bottom with your first component, and copy it for each one after that.
Claude Code may fill in Kind, Step added, and With and without; Purpose, Review and Kept in final are yours.

<!--
An example of a finished entry:

### quiz-reviewer

- Kind: subagent
- Step added: c2-review
- Purpose: My c1 review found two quiz items that could be read two ways (q2 and q4) and one whose correct option repeated the stem; a reviewer with a fresh context reads the draft the way a learner will, which the quiz skill writing its own items cannot do, so it is a subagent and not a step in the skill.
- With and without: reviews/c2-review.md, Round 1 (without) and Round 2 (with)
- Review: Without it, q2 asked which design "is better" with no criterion; with it, every stem names its criterion and the reviewer's record shows two items flagged and fixed in one pass, for about 0.6M more tokens per quiz, which I think a quiz is worth, because a misread item teaches the wrong thing.
- Kept in final: yes
-->

### teach

- Kind: skill
- Step added: c1-skills
- Purpose: TODO
- With and without: reviews/c1-skills.md, Round 1 (without) and Round 2 (with)
- Review: TODO
- Kept in final: Yes

### tutor

- Kind: skill
- Step added: c1-skills
- Purpose: TODO
- With and without: reviews/c1-skills.md, Round 4 (without) and Round 5 (with)
- Review: TODO
- Kept in final: Yes

### quiz

- Kind: skill
- Step added: c1-skills
- Purpose: TODO
- With and without: reviews/c1-skills.md, Round 6 (without) and Round 7 (with)
- Review: TODO
- Kept in final: Yes

### grade

- Kind: skill
- Step added: c1-skills
- Purpose: TODO
- With and without: reviews/c1-skills.md, Round 7 (without) and Round 8 (with)
- Review: TODO
- Kept in final: Yes

### quiz-reviewer

- Kind: subagent
- Step added: c2-review
- Purpose: TODO
- With and without: reviews/c2-review.md, Round 1 (without) and Round 2 (with)
- Review: TODO
- Kept in final: Yes

### grade-reviewer

- Kind: subagent
- Step added: c2-review
- Purpose: TODO
- With and without: reviews/c2-review.md, Round 2 (without, its run's grade-s1) and Round 5 (with)
- Review: TODO
- Kept in final: Yes

### lesson-reviewer

- Kind: subagent
- Step added: c2-review
- Purpose: TODO
- With and without: reviews/c2-review.md, Round 1's run, the c1-skills full run (without) and the c2-review full run (with)
- Review: TODO
- Kept in final: Yes

### lesson-planner

- Kind: subagent
- Step added: c3-split
- Purpose: TODO
- With and without: reviews/c3-split.md, Round 1 (without, its run is the quick run on the c2-review tutor) and Round 2 (with)
- Review: TODO
- Kept in final: Yes

### lesson-writer

- Kind: subagent
- Step added: c3-split
- Purpose: TODO
- With and without: reviews/c3-split.md, Round 2 (without, its run has the planner but no writer) and Round 3 (with)
- Review: TODO
- Kept in final: Yes

### references-finder

- Kind: subagent
- Step added: c3-split
- Purpose: TODO
- With and without: reviews/c3-split.md, Round 3 (without, its run has the planner and writer but no references finder) and the c3-split full run (with)
- Review: TODO
- Kept in final: Yes

### grader

- Kind: subagent
- Step added: final
- Purpose: TODO
- With and without: reviews/final.md, Round 1 (without) and Round 2 (with)
- Review: TODO
- Kept in final: Yes


### study-plan

- Kind: skill
- Step added: final-study-plan
- Purpose: Turns the learner's existing quiz results, submissions, grades, learning records, and notes into a prioritized follow-up study plan. It is a separate skill rather than part of teach, quiz, grade, or tutor because it uses evidence accumulated across learning activities to identify what the learner should review and practice next.
- With and without: Live check — ran `/study-plan` inside `tutor/` using the existing GSI and rock-mass-properties learning records.
- Review: The skill produced a three-session revision plan with recall, explanation, and application exercises. It identified disturbance factor D as having no evidence yet, rather than inventing prior performance, and linked the next step to quiz 0001 and subsequent grading. The plan gives a useful progression from reviewing concepts to applying them, although I would check the full plan's file references and topic coverage before judging its accuracy.
- Kept in final: no — added in final-study-plan as the fifth skill for the 598E component requirement; deliberately excluded from the frozen final configuration so it does not alter benchmark runs.

