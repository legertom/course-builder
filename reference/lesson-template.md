# Lesson Template

Copy everything between the two rules below into a new file inside a module folder (for example
`modules/01-my-module/1.1-my-lesson.md`), then fill in each part. The `#` lines in the frontmatter
are guidance comments — you can delete them once you've filled things in.

For the full explanation of why each part exists, see `reference/format-spec.md` (§6, "The lesson
skeleton").

---

```markdown
---
id: "M.L"                       # module.lesson, matching the folder/file — e.g. "1.1"
module: M                       # the module number, e.g. 1
lesson: L                       # the lesson number within the module, e.g. 1
title: "A clear, friendly title"     # what the learner sees; keep it inviting
estimated_minutes: 8            # aim for 5–12; one idea should fit this window
objectives:
  - "What the learner will be able to DO after this lesson — a promise you will test below"
prerequisites: ["1.0"]          # the id of the lesson right before this one; use [] ONLY for 1.1
success_criteria:
  - "An observable, checkable condition that proves the objective — a file, a validator pass, or a gradable answer"
badge: null                     # null, or a badge id string like "first-steps" if this lesson earns one
---

## Learn
# Explain ONE idea, warmly and concretely. Only what the Practice needs. Include the "why."

## Practice
# A small, unambiguous task that creates or edits a REAL file. Say exactly what to make and where.
# It must end in something checkable.

## Check
# State exactly what you (the tutor) verify to pass: the file(s), a validator/check to run, or the
# gradable answer. Restate the success_criteria concretely. Note the pass case and common mistakes.

## Challenge
# Optional stretch — never required to advance. Keep this heading even if it's a short reflection.

## Hints
# Exactly 3 hints, escalating: nudge → more direct → nearly the answer.
- Hint 1 — the smallest useful nudge
- Hint 2 — more direct
- Hint 3 — nearly the answer
```

---

## Quick reminders

- **One idea per lesson**, 5–12 minutes. If it teaches two things, split it into two lessons.
- **Exactly 3 hints, escalating** — smallest nudge first, nearly the answer last.
- **Every `success_criteria` must be checkable** — a real file, a validator/check, or a gradable
  answer. If you can't say what you'd look at to pass it, rewrite it until you can.
- **`prerequisites`** is the id of the lesson immediately before this one — `[]` only for lesson
  `1.1`.
- **Objectives are promises; `success_criteria` are how you test them** — every objective needs a
  matching criterion.
- **Keep all five headings** (`## Learn`, `## Practice`, `## Check`, `## Challenge`, `## Hints`),
  even if `Challenge` is just a short reflective prompt.
