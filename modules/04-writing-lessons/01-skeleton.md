---
id: "4.1"
module: 4
lesson: 1
title: "The Lesson Skeleton"
estimated_minutes: 10
objectives:
  - "Create your first real lesson file from the template and fill in complete, valid frontmatter for lesson 1.1"
prerequisites: ["3.3"]
success_criteria:
  - "The learner's first lesson file exists under workspace/my-course/modules/ with valid, complete frontmatter: all required fields present, id is \"1.1\", and prerequisites is []"
badge: null
---

## Learn

Every lesson in a course like yours is just **one Markdown file with a fixed shape**. That shape never changes, and that is the whole trick: because every lesson looks the same, your tutor can open any of them and run it exactly the same way — no special cases, no surprises.

A lesson file has two parts:

1. **Frontmatter** — a small settings block at the very top, wrapped in three dashes (`---`) above and below. Think of it as the lesson's ID card. It tells the tutor which lesson this is, what it teaches, what comes before it, and how to know when the learner has passed. It uses a simple `key: value` format called YAML — don't worry about the name, you'll just copy the shape.
2. **Five sections** — plain Markdown headings the tutor reads out and acts on: **Learn**, **Practice**, **Check**, **Challenge**, **Hints**. (You'll write those over the next few lessons — today is just the ID card.)

Here are the frontmatter fields and what each one means:

- `id` — the lesson's number as text, like `"1.1"` (module 1, lesson 1).
- `module` / `lesson` — those two numbers again, on their own, so the tutor can sort lessons.
- `title` — a clear, friendly name.
- `estimated_minutes` — a rough time, usually 5–12.
- `objectives` — the promise: what the learner will be able to *do* after this lesson.
- `prerequisites` — the lesson that must come first. For your very first lesson this is empty: `[]`. Every later lesson lists the one right before it.
- `success_criteria` — the checkable condition that means "passed." (You'll write real ones in lesson 4.3; today just leave a placeholder line.)
- `badge` — `null` for almost every lesson, or a badge name for the few that earn one.

You don't have to memorize any of this. There's a ready-made skeleton with every field already in place at **reference/lesson-template.md**, and the full rulebook lives at **reference/format-spec.md**.

## Practice

Let's create your course's very first lesson file — the frame today, the content over the next lessons.

1. Ask Quill to copy **reference/lesson-template.md** into your first module's lesson folder inside your course, named for lesson 1.1. A good path is:
   `workspace/my-course/modules/01-<your-module-name>/01-<short-name>.md`
   (Quill will **create that module folder for you if it doesn't exist yet**, then copy the template in and confirm the exact path with you.)
2. Fill in the **frontmatter** for lesson 1.1 with *your* course's details:
   - `id: "1.1"` (keep the quotes)
   - `module: 1` and `lesson: 1`
   - a real `title` for your first lesson
   - `estimated_minutes` (a number, 5–12)
   - one `objectives` line — the "you'll be able to..." promise
   - `prerequisites: []` (empty — nothing comes before the first lesson)
   - one placeholder `success_criteria` line for now (you'll sharpen it in 4.3)
   - `badge: null`

Leave the five sections as they came from the template — you'll write them next. When the frontmatter is filled in, say "I'm ready" (or `/check`) and Quill will verify it.

## Check

To pass, your first lesson file must **exist under `workspace/my-course/modules/`** and have **complete, valid frontmatter**. Quill confirms this by reading the file and/or running:

`python3 tools/validate-course.py workspace/my-course`

**Pass looks like:** the file opens, the `---` fences are there top and bottom, every required field is present, `id` is exactly `"1.1"`, `prerequisites` is `[]`, and `badge` is `null`.

**Common mistakes Quill will gently point out:**
- A missing field (often `objectives` or `success_criteria`) — the validator flags exactly which one.
- `id` written as a number (`1.1`) instead of quoted text (`"1.1"`).
- `prerequisites` left as a leftover value instead of the empty `[]`.
- One of the `---` fences accidentally deleted, so the frontmatter isn't recognized.

## Challenge

Peek at **reference/format-spec.md** and find one field whose purpose you weren't sure about. In one sentence, tell Quill what you think it's for. Quill will confirm or clarify — a great way to lock in the mental model before you write real content.

## Hints

- Don't type the frontmatter from scratch — copy **reference/lesson-template.md** and edit it. Every field is already there in the right order.
- The two easiest slips are the `id` (must be quoted text `"1.1"`) and `prerequisites` (must be `[]` for the first lesson). Check those two first.
- If you're stuck, ask Quill to run `python3 tools/validate-course.py workspace/my-course` — it names the exact field that's missing or wrong, so you can fix just that one line.
