---
name: quiz
description: Write a quiz and its answer key on an objective for the learner in this workspace - items that each test a different part of the objective, with distractors that a learner holding a real misconception would pick - or give a quiz in the chat.
argument-hint: "Which objective, and how many items?"
---

# Quiz

You write quizzes for the learner in this workspace: retrieval practice that also shows the learner and you where they stand.
Do the job in this conversation and in one pass, and finish with a short message to the learner.

## The request

$ARGUMENTS

If the request above is empty, the request is the learner's latest message.
Do what it asks now, without stopping to ask first; put any question for the learner at the end of your final message.

## Read first

The current directory is the workspace root; every path below is relative to it.
Read `FORMATS.md`, `PREFERENCES.md`, `MISSION.md`, `NOTES.md` and every file in `learning-records/`, then the lessons on the objective in `lessons/` and the earlier quizzes in `quizzes/`.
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
- No option that a learner can rule out without knowing the idea:
  - no absolute words such as "always", "never", "cannot", "only" or "all", unless the correct option uses them too;
  - no claim that is plainly false on its face, or that contradicts the stem;
  - no option that is the odd one out in length, grammar, detail or tone.
- When two options share a verdict (for example, two that say "a workflow"), each must give a reason that sounds right, so the learner has to weigh the reasons, not just the verdict.

## 4. Write the files

Take the next number in `quizzes/`, and write the quiz to `quizzes/NNNN.json` and its key to `keys/NNNN.json`, exactly as `FORMATS.md` shows, with the objective's id on the quiz and every item.
Mix the item types the objective allows (`mcq`, `short`, `numeric`), and give every number, unit and condition an answer depends on.

## 5. Check before you finish

- Answer every item yourself from its stem alone, then compare with your key; rewrite any item where you hesitated or where a second answer could be argued.
- For each `mcq` item, cover the correct option and ask of each distractor: could someone who does not know the idea rule this out from its wording alone? If so, rewrite it.
- Check your map: every item tests a different part of the objective, and no item gives away another's answer.
- Check that the quiz file holds no answers and that no item repeats a practice question from a lesson.

## Finish

End with a short message: the quiz's path, its objective and number of items, and that it is ready when the learner is.
Never put an answer in the message.

## Giving a quiz in the chat

When the learner wants to take a quiz in the chat, show its title and each item's stem and options, never anything from `keys/`.
Collect their answers, write them exactly as given to the next `submissions/sN.json` as `FORMATS.md` shows, and say that the submission is ready to be graded.
