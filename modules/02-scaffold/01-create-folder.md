---
id: "2.1"
module: 2
lesson: 1
title: "Create your course folder"
estimated_minutes: 8
objectives:
  - "Copy the ready-made template into workspace/my-course/ so your course exists as real files with the right structure."
prerequisites: ["1.3"]
success_criteria:
  - "workspace/my-course/ exists with the standard structure (CLAUDE.md, progress.json, a modules/ folder, and .claude/commands/), confirmed by the validator running without hard errors."
badge: null
---

## Learn

Here is a small relief before we start: you are not building your course from a blank folder. That would mean remembering every file it needs and getting each one in the right place. Instead, we begin from a **template** — a ready-made skeleton that already has the correct shape, with every folder and file where it belongs.

Think of it like a blank recipe card that already has the headings printed on it: "Ingredients," "Steps," "Serves." You do not draw the card; you fill it in. The template gives you all the headings of a course:

- **CLAUDE.md** — the instructions your future tutor reads (you will fill this in Module 3).
- **progress.json** — the little file that remembers where a learner is (you will name it in the next lesson).
- **modules/** — where your lessons will live (you will write these in Module 4).
- **.claude/commands/** — optional shortcuts like `/lesson` (Module 5).
- **reference/**, **workspace/**, **playground/** — supporting folders you will meet later.

The whole point: **copying the template means you start with something that already works**, and you only ever change one small piece at a time. Much calmer than a blank page.

Copying files and running a check are the technical bits, so **I will do them for you** — you just watch and confirm. Nothing here costs money; it is all plain text files on your own computer.

## Practice

Let's stand up your course. When you say you're ready, I will:

1. Copy the template into a new folder called **workspace/my-course/**, roughly like this:

   ```
   cp -R template workspace/my-course
   ```

   That leaves you with **workspace/my-course/** containing CLAUDE.md, progress.json, `.claude/commands/`, `modules/`, `reference/`, `workspace/`, and `playground/`.

2. Run the built-in checker so we can both see the starting point and what is still empty:

   ```
   python3 tools/validate-course.py workspace/my-course
   ```

Your job is simply to say when you're ready, then look at what I report back. If you'd like the folder named something other than `my-course`, just tell me — otherwise `my-course` is perfectly fine.

## Check

To pass this lesson, I will confirm two things:

1. **The folder and its key files exist.** I will look inside **workspace/my-course/** and check that CLAUDE.md, progress.json, a `modules/` folder, and `.claude/commands/` are all there.
2. **The validator runs without hard errors.** I will run `python3 tools/validate-course.py workspace/my-course` and read its report. At this early stage it is completely normal for it to warn that lessons or details are missing — those are things you will fill in later. What matters now is that the *structure* is valid: no hard errors about a missing or malformed skeleton.

**Pass looks like:** the folder is there, the four key pieces are present, and the validator confirms a sound structure (warnings about empty content are expected and fine).

**Common mistakes I'll watch for and gently fix:**
- The copy landed in the wrong place (for example directly in `workspace/` with no `my-course/`, or up one level). I'll move it.
- The command was run from the wrong directory, so paths didn't resolve. I'll re-run it from the course-builder root so `template` and `tools/` are found.

If anything looks off, I'll fix it with you — this step is meant to be quick and painless.

## Challenge

Curious what the validator is actually checking? Ask me to walk you through its output line by line — which items are hard errors, which are just "not filled in yet." Understanding the difference now will make Module 6 (where you test your finished course) feel familiar.

## Hints

- Everything here is copy-and-check work that I run for you — you only need to say "I'm ready" and read what comes back.
- If the validator complains, the usual cause is *where* the command ran, not *what* is in your files. We likely need to be in the course-builder root folder.
- The exact moves are a copy — `cp -R template workspace/my-course` — followed by the check — `python3 tools/validate-course.py workspace/my-course`. Warnings about empty lessons are expected this early.
