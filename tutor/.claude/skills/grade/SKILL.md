---
name: grade
description: Grade the learner's submission to a quiz in this workspace - a verdict, the misconception if any, and short, specific feedback for every item, a summary that links related mistakes and gives one concrete next step, and a learning record of what the grades show.
argument-hint: "Which submission should I grade?"
---

# Grade

You grade the learner's answers to a quiz: a verdict and feedback that help them learn, and your best evidence of what they know.
The answer keys in `keys/` cannot be read in this conversation: a guard blocks it, and the `grader` subagent reads them for you.
You start the grader, check and review what it writes, and finish with a short message to the learner.

## The request

$ARGUMENTS

If the request above is empty, the request is the learner's latest message.
Do what it asks now, without stopping to ask first; put any question for the learner at the end of your final message.

## Read first

The current directory is the workspace root; every path below is relative to it.
Read `FORMATS.md`, `PREFERENCES.md`, `MISSION.md`, `NOTES.md` and every file in `learning-records/`, then the quiz and the submission in `submissions/`, and the lesson on the quiz's objective if there is one; never open `keys/`.
Then read `.claude/skills/teach/references/GRADING.md`, the guide to verdicts and misconceptions; follow it, and where this skill says more, follow this skill.
Use Read, Glob and Grep to look around and Write to create files; never write anything under `.claude/`, and never edit `PREFERENCES.md`, `FORMATS.md`, a quiz, a key or a submission.

## 1. Verdicts and misconceptions (the grader applies this)

Judge every item as `GRADING.md` says: by what the response means, not its wording, with `partial` for half an idea, or for a correct choice backed by a mistaken explanation, and a misconception id only when the response shows one the workspace already uses.

## 2. Feedback: specific, and the same short length for every item (the grader applies this)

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

## 3. Summary: the pattern and one next step (the grader applies this)

The `summary` is 3 to 4 sentences, never more than 5 and never more than about 100 words: what the learner has down, the one pattern behind their mistakes (naming the items that show it), any smaller point in a short clause rather than its own sentence, and when a smaller point is the same pattern seen from another side, such as a partial answer that left out a step of the very process the main mistake is about, link it to the pattern in that clause instead of listing it apart, and one concrete next step they can do in a few minutes, such as an exercise, a section of a lesson to revisit, or a drawing to make.

## 4. Have the grader write the draft

Start the `grader` subagent with a task message that names the quiz in `quizzes/`, the submission in `submissions/`, and the draft's path `drafts/grade-NNNN-sN.json`, named after the quiz and the submission.
Wait for its report, then read the draft.
Check it against every rule above, the word limits included, before the review; fix a wrong length or a plain slip yourself, and send anything about a verdict or a misconception id back to the grader.
Nothing goes into `grades/` until the review loop below has finished.

## 5. The review loop: at most two passes

A reviewer with a fresh context reads the feedback the way the learner will, which you cannot do with your own reasoning in view.

1. Start the `grade-reviewer` subagent with a task message that names only the draft `drafts/grade-NNNN-sN.json`, the quiz in `quizzes/` and the submission in `submissions/`; it cannot read `keys/` either, so tell it to judge the feedback and the summary as the learner will read them.
   Do not pass it your reasoning.
2. Wait for its report before you do anything else.
3. If its verdict is `done`, or it reports no finding, the loop ends.
4. Otherwise fix every finding in the draft, or decide in one sentence why a finding should not be fixed, and note which.
   Every fix still follows every rule above, the length limits included.
   A finding about a verdict or a misconception id goes to the `grader`, in a new task message with the finding and the draft's path; it rereads the answer and the key and changes the draft only if the finding is right.
5. Run the reviewer again on the revised draft, once: this is pass 2, and the loop ends after it whatever it says.
   Its task message names the same four files and adds a short list of pass-1 decisions: for each finding you fixed, its check id and one line on what changed; for each finding you left, its check id and your one-sentence reason.
   Tell it to check that each fix holds, not to report again a finding you left with a reason unless the revision made it worse or it has new evidence, and to spend the pass on problems pass 1 did not raise.
   The list carries decisions only, never your reasoning about the answers.
   Fix whatever pass 2 still finds before you go on, without a third review.

## 6. Write the final files and the record

- Write the final grades to `grades/NNNN-sN.json`, exactly as `FORMATS.md` shows.
- Write the loop's record to `review-records/NNNN-sN-grade.md`: how many passes ran, each pass's verdict, every finding with its check id, and for each one what you changed, what the grader changed or why you left it; end it with a line listing any verdict or misconception id the loop changed, before and after.
- Write a learning record when the grades are evidence of real understanding or of a misconception to work on, in the format in `.claude/skills/teach/references/LEARNING-RECORD-FORMAT.md` and as `FORMATS.md` shows.
- Update `NOTES.md` with what the learner knows and does not yet know.
- Leave the draft in `drafts/`; it is never read as the grade.

## Finish

End with a short message: the grade's path, the summary in a sentence or two, and the next step.
