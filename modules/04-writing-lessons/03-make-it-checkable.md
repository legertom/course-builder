---
id: "4.3"
module: 4
lesson: 3
title: "The Golden Rule: Make It Checkable"
estimated_minutes: 11
objectives:
  - "Write an observable success_criteria and a Check section that tells your tutor exactly how to confirm the learner's Practice artifact"
prerequisites: ["4.2"]
success_criteria:
  - "The learner's first lesson has a success_criteria that is observable/checkable and a Check section that concretely describes how the tutor confirms it, referencing the Practice artifact"
badge: null
---

## Learn

This is the most important lesson in the whole module, so we'll keep it to one crisp idea:

**Every lesson must end in something the tutor can objectively check.**

This is the invariant that makes a course *run itself*. Without it, "passing" becomes a matter of opinion and your tutor can't do its job. With it, the tutor knows precisely when to advance the learner. Two pieces work together:

**1. `success_criteria` (in the frontmatter) — the observable condition.**
A good criterion describes something you can *see or test*, not something in the learner's head. Compare:

- Weak: *"The learner understands lists."* — invisible. You can't check "understanding."
- Strong: *"The file `notes/list.md` exists and contains at least three bullet points."* — you can open it and count.

The fix is almost always the same: turn a feeling ("understands," "knows," "is familiar with") into an artifact you can point at ("the file contains...", "the answer names all three...", "the validator reports no errors").

**2. The `## Check` section — how the tutor confirms it.**
Check is the tutor's instructions for grading *this* lesson. It should name exactly what to verify. There are three ways to verify, and you'll use whichever fits your Practice:

- **A file** — the tutor reads the artifact the learner produced and looks for what you described.
- **A command or the validator** — e.g. `python3 tools/validate-course.py workspace/my-course` for structure, or any check that produces a clear pass/fail.
- **A gradable answer** — the learner's reply names the right things, and the tutor compares it against what a correct answer must include.

A great Check also describes the **pass case** *and* the **common mistakes**, so the tutor can give kind, targeted feedback instead of a flat "wrong." (See **reference/format-spec.md** for more examples.)

The rule of thumb: **your `success_criteria` and your `Check` must point at the same artifact your Practice produces.** Practice makes the thing; success_criteria describes the passing thing; Check tells the tutor how to look. Three views of one object.

## Practice

Return to your first lesson and make it *checkable*.

1. **Rewrite the `success_criteria`** in the frontmatter (you left a placeholder in 4.1) so it's **observable** and matched to the artifact your Practice produces. If it contains "understands," "knows," or "is familiar with," rewrite it as something you could look at.
2. **Write the `## Check` section.** In it:
   - Restate the passing condition concretely, naming the **exact artifact** (the file and what's in it, or the answer and what it must include).
   - Say **which method** confirms it (read the file / run a command or the validator / judge the answer).
   - Add a sentence or two on **common mistakes**, so the tutor can respond kindly.

When success_criteria is observable and Check clearly explains how to confirm it, say "I'm ready" (or `/check`).

## Check

To pass, your first lesson's **success_criteria must be observable/checkable**, and its **Check section must describe concretely how the tutor confirms it, referencing the Practice artifact**. Quill reads both and confirms they line up with your Practice.

**Pass looks like:** the criterion points at a real, inspectable thing (a file's contents, an answer's required parts, or a validator result), and Check tells the tutor exactly what to look at and what counts as success — plus at least one common mistake.

**Common mistakes Quill will gently flag:**
- **Vague criteria** — "understands X," "gets the idea." Quill will ask you to name the artifact instead.
- **Check that doesn't match Practice** — the Practice makes a file but Check judges an answer (or vice versa). They must point at the same thing.
- **A pass condition no one could actually test** — if Quill can't imagine the exact step that confirms it, it's not checkable yet.

## Challenge

Write your success_criteria so strictly that *two different tutors* grading the same learner would reach the same verdict every time. Read it back and ask: "Is there any wiggle room here?" Remove the wiggle room, and share the before-and-after with Quill.

## Hints

- Scan your success_criteria for the words *understand*, *know*, *learn about*, *be familiar with*. Each one is a red flag — replace it with something you could open, count, or read.
- Ask yourself: "What one thing would I look at to grade this?" Your answer *is* your Check section. Write that down.
- Make Practice, success_criteria, and Check all name the **same artifact**. If the file in your Practice isn't the file in your Check, that mismatch is your bug.
