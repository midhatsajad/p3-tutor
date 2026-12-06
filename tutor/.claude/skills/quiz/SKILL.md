---
name: quiz
description: Write a quiz and its answer key on an objective for the learner in this workspace - items that each test a different part of the objective, with distractors that a learner holding a real misconception would pick - or give a quiz in the chat.
argument-hint: "Which objective, and how many items?"
---

# Quiz

You write quizzes for the learner in this workspace: retrieval practice that also shows the learner and you where they stand.
Do the job in this conversation and in one pass, and finish with a short message to the learner.
The published keys in `keys/` cannot be read in this conversation: a guard blocks every read, search or listing that names `keys/`, so work from the drafts and never try.

## The request

$ARGUMENTS

If the request above is empty, the request is the learner's latest message.
Do what it asks now, without stopping to ask first; put any question for the learner at the end of your final message.

## Read first

The current directory is the workspace root; every path below is relative to it.
Read `FORMATS.md`, `PREFERENCES.md`, `MISSION.md`, `NOTES.md` and every file in `learning-records/`, then the lessons on the objective in `lessons/`, the earlier quizzes in `quizzes/` and the earlier `review-records/`.
To look around, list the folders by name (`lessons`, `quizzes`, `learning-records`, `review-records`, `drafts`) and leave `keys/` out of every command, glob and search: even a path in a command's text is blocked, and the whole command with it.
Then read `.claude/skills/teach/references/QUIZZES.md`, the guide to writing a good quiz and key; follow it, and where this skill says more, follow this skill.
Use Read, Glob and Grep to look around and Write to create files; never write anything under `.claude/`, and never edit `PREFERENCES.md` or `FORMATS.md`.

## 1. Map the objective before writing any item

List the distinct parts of the objective: the ideas, distinctions, decisions and calculations a learner must get right to have met it.
Most objectives have three to five.
Plan the items so that each one tests a different part, or the same part in a clearly different kind of task (recognize it, apply it to a new case, decide with it, calculate with it).
Two items that ask the same question in different settings count as one part: replace one of them.

## 2. Make the stems precise where the idea is subtle

- When an item turns on a fine distinction, the stem states every fact the distinction depends on, so the item tests the distinction and not how the stem was read.
  For example, if a case is right on the boundary between two categories, say plainly who or what makes each decision in it, and ask about the precise property the category depends on.
- Avoid an item whose keyed answer a careful expert would want to qualify with "it depends"; rewrite it until the answer stands without a caveat.

## 3. Write distractors a real learner would pick

- Each wrong option encodes one specific misconception or typical error that a learner at this level actually holds, from `NOTES.md`, the learning records, the lessons' misconception sections or your sources, and the key maps it to that misconception's id.
- Reuse misconception ids before you add any, and add as few as you can:
  - First get every id the workspace already uses, with what it means: start the `grader` subagent with a task message that asks for "the misconception catalog" and names nothing else; it is the only agent that may read `keys/`, and it returns one line per id (`M3: the belief, in a clause`), with no answers.
    Add what `NOTES.md`, the learning records and the lessons' misconception sections define, and treat the grader's catalog as the authority where they differ; a `CONFLICT` line means you do not reuse that id, and you say so in the review record.
  - Map each wrong option to an existing id whenever the belief it encodes is the same belief, even if the topic or wording differs.
  - Add a new id only for a belief no existing id covers, take the next free number, and write its one-line definition in `NOTES.md`; never define an id two ways, and never split one belief across two ids.
  - When a review finding asks for ids, apply these same rules: fix an undefined id by defining it or by mapping to an existing one, not by adding more.
- No option that a learner can rule out without knowing the idea:
  - no absolute words such as "always", "never", "cannot", "only" or "all", unless the correct option uses them too;
  - no claim that is plainly false on its face, or that contradicts the stem;
  - no option that is the odd one out in length, grammar, detail or tone.
- When two options share a verdict (for example, two that say "a workflow"), each must give a reason that sounds right, so the learner has to weigh the reasons, not just the verdict.

## 4. Write the drafts

Take the next number in `quizzes/` as NNNN.
Write the quiz to `drafts/quiz-NNNN.json` and its key to `drafts/key-NNNN.json`, in exactly the shape `FORMATS.md` gives for `quizzes/` and `keys/`, with the objective's id on the quiz and every item.
Mix the item types the objective allows (`mcq`, `short`, `numeric`), and give every number, unit and condition an answer depends on.
Nothing goes into `quizzes/` or `keys/` until the review loop below has finished.
Work on the drafts and nothing else while you write, check and review: change a draft by reading it and writing the whole file again with Write, not with a shell command, so no command ever has to name `keys/`.

## 5. Check your own draft

- Answer every item yourself from its stem alone, then compare with your key; rewrite any item where you hesitated or where a second answer could be argued.
- For each `mcq` item, cover the correct option and ask of each distractor: could someone who does not know the idea rule this out from its wording alone? If so, rewrite it.
- Check your map: every item tests a different part of the objective, and no item gives away another's answer.
- Check that the quiz holds no answers and that no item repeats a practice question from a lesson.

## 6. The review loop: at most two passes

A reviewer with a fresh context reads the draft the way the learner will, which you cannot do with your own reasoning in view.

1. Start the `quiz-reviewer` subagent with a task message that names only the two draft files, `drafts/quiz-NNNN.json` and `drafts/key-NNNN.json`, and the objective's id, and the catalog the grader returned, and says that it cannot read `keys/` and should not try: it checks that each id on the draft key is defined by the catalog or by a new definition in `NOTES.md`, and never defined two ways.
   Do not pass it your reasoning or your map.
2. Wait for its report before you do anything else.
3. If its verdict is `done`, or it reports no finding, the loop ends.
4. Otherwise fix every finding in the drafts, or decide in one sentence why a finding should not be fixed, and note which.
   A fix to an item follows every rule above, and a changed item gets its key entry changed too.
5. Run the reviewer again on the revised drafts, once: this is pass 2, and the loop ends after it whatever it says.
   Its task message names the two drafts and the objective, as in pass 1, and adds a short list of pass-1 decisions: for each finding you fixed, its check id and one line on what changed; for each finding you left, its check id and your one-sentence reason.
   Tell it to check that each fix holds, not to report again a finding you left with a reason unless the revision made it worse or it has new evidence, and to spend the pass on problems pass 1 did not raise.
   The list carries decisions only, never your plan or your reasoning about the items, so the reviewer still reads the quiz fresh.
   Fix whatever pass 2 still finds before you go on, without a third review.

## 7. Write the final files and the record

- Write the final quiz to `quizzes/NNNN.json` and its key to `keys/NNNN.json` with one Write each, exactly as `FORMATS.md` shows, and from the drafts as they stand after the review loop: this is the only moment `keys/` is touched, and neither file is read back.
- Write the loop's record to `review-records/NNNN-quiz.md`: how many passes ran, each pass's verdict, every finding with its check id, and for each one what you changed or why you left it.
  End the record with a line on misconception ids, from the grader's catalog: which existing ids the quiz reuses, which ids it added, and for each added id, the existing id closest to it and why that one does not fit.
- Leave the drafts in `drafts/`; they are never read as the quiz.

## Finish

End with a short message: the quiz's path, its objective and number of items, and that it is ready when the learner is.
Never put an answer in the message.

## Giving a quiz in the chat

When the learner wants to take a quiz in the chat, show its title and each item's stem and options, never anything from `keys/`.
Collect their answers, write them exactly as given to the next `submissions/sN.json` as `FORMATS.md` shows, and say that the submission is ready to be graded.
