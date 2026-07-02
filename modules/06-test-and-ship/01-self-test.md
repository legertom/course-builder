---
id: "6.1"
module: 6
lesson: 1
title: "Self-Test: Try Your Course Like a First-Time Learner"
estimated_minutes: 10
objectives:
  - "Run the structure checker over your whole course and dry-run its first-open experience and opening lesson, fixing anything that breaks"
prerequisites: ["5.3"]
success_criteria:
  - "`python3 tools/validate-course.py workspace/my-course` reports no hard errors (a clean structure), and the learner has dry-run at least their first lesson (1.1) with Quill"
badge: null
---

## Learn

Your course is fully assembled — congratulations, that's the hard part. Before you share it, there's one habit that separates a course that *looks* done from one that actually *works*: test it the way a stranger will meet it. A first-time learner doesn't know what you meant. They only know what's on the page.

There are two kinds of testing, and you'll do both.

**First, the structure check.** You've met the validator before — the little program bundled with course-builder that reads a course folder and reports whether the pieces are all present and correctly shaped. It catches the boring-but-fatal problems: a lesson missing a section, frontmatter that's malformed, a broken prerequisite chain. Running it over your *whole* course, one last time, is your safety net.

**Second, the dry-run.** This is the part people skip, and it's the most valuable. You pretend to be the learner. You imagine opening the course folder cold: does it greet you warmly and tell you how to start, with no setup steps? Then you walk through one full lesson — Learn, then Practice, then Check — and ask honestly: *would a newcomer know exactly what to do?* This is the same quality checklist described in `reference/format-spec.md`: every part present, the first-open greeting works with zero setup, and at least one lesson runs cleanly end to end.

The point isn't perfection. It's to catch the things that only show up when you stop being the author and start being the learner.

## Practice

Two steps, in order.

**Step 1 — Run the checker.** Ask Quill to run:

```
python3 tools/validate-course.py workspace/my-course
```

If it reports any **hard errors**, fix them with Quill's help — then run it again until it comes back clean. (Warnings are fine to note; hard errors are what must go.)

**Step 2 — Dry-run your opening lesson.** Ask Quill to walk you through **your own lesson 1.1** as if *you* were the learner meeting your course for the first time. Read the greeting the way a newcomer would. Read the Learn section. Try the Practice. See whether the Check would actually pass or fail you. If anything feels confusing, vague, or broken, note it — and fix the ones you can right now.

When the checker is clean and you've walked through 1.1, tell Quill you're done (or say `/check`).

## Check

To pass, two things must be true:

1. **`python3 tools/validate-course.py workspace/my-course` reports no hard errors** — Quill runs it and confirms a clean structure.
2. **You've dry-run at least your first lesson (1.1)** with Quill, reading it as a first-time learner would.

**Pass looks like:** the validator comes back with no hard errors, and you've actually walked through 1.1 — greeting, Learn, Practice, Check — noticing (and ideally fixing) anything a newcomer would trip on.

**Common mistakes Quill will gently flag:**
- **Leftover placeholders** — a `<title>` still in angle brackets, a `TODO`, or lorem-ipsum text you meant to replace. The validator or Quill's read-through will spot these.
- **A lesson missing a section or its hints** — the five sections must all be present, and lessons need exactly three hints. A missing `## Check` or a lesson with two hints is a hard error.
- **A first-open experience that needs setup** — if opening your course would make the learner do a chore before the greeting, that's a red flag. Opening should just *work*.

## Challenge

Do a "cold read" of your Practice sections: for each lesson, ask *could a learner finish this without asking me a single question?* Find the one lesson where the answer is "no," and tighten its Practice until the answer becomes "yes." Tell Quill which lesson you fixed and what you changed.

## Hints

- Run the validator first and read its output top to bottom — it names the exact file and problem, so fix them one at a time and re-run.
- For the dry-run, actually *do* the Practice in your 1.1 as if you were the learner — don't just read it. Doing it surfaces confusion that reading hides.
- If Quill's read-through finds a leftover placeholder or a missing section, treat it as a normal edit: open the file, replace or add the piece, save, and re-check. Nothing here is a big deal to fix.
