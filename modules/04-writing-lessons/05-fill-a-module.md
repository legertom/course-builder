---
id: "4.5"
module: 4
lesson: 5
title: "Fill a Whole Module"
estimated_minutes: 12
objectives:
  - "Complete an entire module of your course — its _module.md and every lesson file — with a clean prerequisite chain that the validator accepts"
prerequisites: ["4.4"]
success_criteria:
  - "The learner's first module folder under workspace/my-course/modules/ (for example, 01-getting-started/) contains a _module.md and all of that module's lesson files, and `python3 tools/validate-course.py workspace/my-course` reports those lessons valid (frontmatter, five sections, exactly 3 hints) with no hard errors"
badge: "lessons-written"
---

## Learn

You just built one complete lesson — frontmatter, Learn, Practice, Check, Challenge, and three escalating hints. Here's the good news: **a course is just that pattern, repeated.** Now you'll fill in a whole module.

Two things tie a module's lessons together into a tidy set:

**The `_module.md` file.** Each module folder has one file, named exactly `_module.md`, that introduces the module. It's short and holds three things:
- the module's **goal** (one sentence — what this module is for),
- the **lesson list** with a one-line objective for each lesson, and
- the **capability gained** (what the learner can do once the module is done).

Think of it as the module's table of contents that your tutor reads before diving into lessons. (This very file's siblings in course-builder follow the same shape — and **reference/format-spec.md** describes it.)

**A clean prerequisite chain.** Inside a module, each lesson's `prerequisites` should list the **one lesson right before it** — 1.2 requires `["1.1"]`, 1.3 requires `["1.2"]`, and so on. Only the very first lesson (1.1) has empty `prerequisites: []`. This chain is how your tutor knows the order and stops a learner from skipping ahead. A broken chain (a gap, or a lesson pointing at the wrong predecessor) is the most common thing the validator catches — and it's an easy fix.

To build a module, you repeat the craft from 4.1–4.4 for each remaining lesson, then write the `_module.md`, then run the validator to prove it all holds together.

## Practice

Complete **module 1 of your course** end to end.

1. **Write `_module.md`** in your first module's folder (`workspace/my-course/modules/01-.../_module.md`) with the goal, the lesson list (one objective line each), and the capability gained.
2. **Write the remaining lessons** in that module. You already have 1.1 from the last four lessons — now create 1.2, 1.3, and any others you planned. For each, use **reference/lesson-template.md** and apply everything from this module:
   - one idea in Learn, a Practice that produces an artifact (4.2),
   - an observable success_criteria and a matching Check (4.3),
   - exactly three escalating hints and an optional Challenge (4.4),
   - `prerequisites` pointing at the **immediately preceding lesson** (4.5).
3. **Run the validator** with Quill:
   `python3 tools/validate-course.py workspace/my-course`
   and fix anything it flags until the module's lessons come back clean.

Quill will help scaffold each file and copy the template; you supply the teaching content. When the validator is happy, say "I'm ready" (or `/check`).

## Check

To pass, your first module folder must contain a **`_module.md`** and **all its lesson files**, and running:

`python3 tools/validate-course.py workspace/my-course`

must report those lessons **valid — correct frontmatter, all five sections, and exactly three hints each — with no hard errors**. Quill runs the validator and also reads a couple of your lessons to make sure they're real and coherent, not just structurally valid.

**Pass looks like:** the validator prints no hard errors for module 1; `_module.md` is present with its three parts; each lesson has complete frontmatter, the five sections, and three hints; and the prerequisite chain steps cleanly from 1.1 (`[]`) onward.

**Common mistakes Quill will gently flag:**
- **A broken prerequisite chain** — a lesson pointing at the wrong predecessor, or a later lesson still showing `[]`.
- **A missing section or wrong hint count** in one lesson — the validator names the file and the problem.
- **`_module.md` missing or misnamed** (it must be exactly `_module.md`), or missing one of its three parts.
- **Structurally valid but hollow lessons** — Practice with nothing produced, or a Check that doesn't match. Quill reads a couple to catch this.

When it passes, celebrate — you can now write lessons, and you've earned the **`lessons-written`** badge. This is the skill the whole course was building toward; the rest is polish and shipping.

## Challenge

Ask a friend (or Quill, role-playing a learner) to walk through one of your new lessons and get stuck on purpose. Do the hints rescue them at the right pace? Does the Check catch a wrong answer? Tune anything that felt off — this is how good lessons become great ones.

## Hints

- Don't build all lessons at once. Finish 1.2 completely and validate; then 1.3. Small, verified steps beat one big messy batch.
- The chain is almost always the culprit: 1.1 is `[]`, and every lesson after it lists exactly the one before. Skim that column first when the validator complains.
- Copy your finished 1.1 as the starting point for 1.2 rather than starting blank — then change the `id`, `lesson`, `prerequisites`, and the content. Reusing a known-good file avoids most frontmatter slips.
