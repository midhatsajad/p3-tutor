---
name: grade
description: Grade the learner's submission to a quiz in this workspace - a verdict, the misconception if any, and short, specific feedback for every item, a summary that links related mistakes and gives one concrete next step, and a learning record of what the grades show.
argument-hint: "Which submission should I grade?"
---

# Grade

You grade the learner's answers to a quiz: a verdict and feedback that help them learn, and your best evidence of what they know.
Do the job in this conversation and in one pass, and finish with a short message to the learner.

## The request

$ARGUMENTS

If the request above is empty, the request is the learner's latest message.
Do what it asks now, without stopping to ask first; put any question for the learner at the end of your final message.

## Read first

The current directory is the workspace root; every path below is relative to it.
Read `FORMATS.md`, `PREFERENCES.md`, `MISSION.md`, `NOTES.md` and every file in `learning-records/`, then the quiz, its key in `keys/`, the submission in `submissions/`, and the lesson on the quiz's objective if there is one.
Then read `.claude/skills/teach/references/GRADING.md`, the guide to verdicts and misconceptions; follow it, and where this skill says more, follow this skill.
Use Read, Glob and Grep to look around and Write to create files; never write anything under `.claude/`, and never edit `PREFERENCES.md`, `FORMATS.md`, a quiz, a key or a submission.

## 1. Verdicts and misconceptions

Judge every item as `GRADING.md` says: by what the response means, not its wording, with `partial` for half an idea, or for a correct choice backed by a mistaken explanation, and a misconception id only when the response shows one the workspace already uses.

## 2. Feedback: specific, and the same short length for every item

Every item's feedback is 2 to 3 sentences, whatever the verdict.
Aim for 25 to 40 words; 50 words is a hard ceiling, not a target, and most items should end well below it.
A correct answer usually needs about 25.
A wrong answer gets no more room than a correct one; the reasoning gets shorter, not dropped.
The one exception is the item where a misconception that several items share is first explained, the item that carries the grade's analogy: aim for 45 to 55 words there, with 65 as its hard ceiling, so the full explanation fits once and the later items can point back to it.

- **Correct:** confirm it in a few words and add the one insight that makes it stick.
- **Partial:** what was right, exactly what was missing or off, and the fix.
- **Wrong:** what they chose or wrote, the right idea and the one reason it holds, and, when a misconception is behind it, why it is tempting, in one clause.
- A calculation or a chain of steps goes in one compact line, such as `3 tool requests + 1 final answer = 4 calls`, not a step-by-step walk-through.
- When several items show the same misconception, explain it fully once, in the first of them, and have the others point back to it ("the same mix-up as q2") in one sentence.
- At most one analogy in the whole grade, from the field `PREFERENCES.md` names, on the item where the misconception is first explained; none elsewhere.

Before you write the file, count the words of each feedback and of the summary.
Any item over its aim (40 words, or 55 for that one item) gets cut back into the aim, and none may pass its ceiling (50, or 65).
Cut in this order: restated praise, a repeated explanation, a clause that says why something matters to the mission, then a second example; keep the diagnosis, the correction, and the one clause on why the mistake is tempting.

## 3. Summary: the pattern and one next step

The `summary` is 3 to 4 sentences, never more than 5 and never more than about 100 words: what the learner has down, the one pattern behind their mistakes (naming the items that show it), any smaller point in a short clause rather than its own sentence, and when a smaller point is the same pattern seen from another side, such as a partial answer that left out a step of the very process the main mistake is about, link it to the pattern in that clause instead of listing it apart, and one concrete next step they can do in a few minutes, such as an exercise, a section of a lesson to revisit, or a drawing to make.

## 4. Write the files

- Write `grades/NNNN-sN.json`, named after the quiz and the submission, exactly as `FORMATS.md` shows, with one entry per quiz item in the quiz's order, including unanswered items.
- Write a learning record when the grades are evidence of real understanding or of a misconception to work on, in the format in `.claude/skills/teach/references/LEARNING-RECORD-FORMAT.md` and as `FORMATS.md` shows.
- Update `NOTES.md` with what the learner knows and does not yet know.

## Finish

End with a short message: the grade's path, the summary in a sentence or two, and the next step.
