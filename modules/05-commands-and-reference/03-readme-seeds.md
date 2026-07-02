---
id: "5.3"
module: 5
lesson: 3
title: "README and Seed Folders"
estimated_minutes: 10
objectives:
  - "Write a human-facing README quick-start for your course and confirm its workspace and playground folders exist"
prerequisites: ["5.2"]
success_criteria:
  - "workspace/my-course/README.md exists with a one-paragraph description, how-to-start instructions (open the folder; say 'I'm ready'), and a command list; and workspace/ and playground/ folders exist inside workspace/my-course/"
badge: "fully-assembled"
---

## Learn

Everything you've built so far speaks to *Claude*. The README speaks to the **human** — the person who finds your course folder and, for a few seconds, has no idea what it is or what to do. The README is their welcome mat, read *before* Claude takes over.

A good course README is short and answers three questions:

1. **What is this?** One paragraph: the subject, who it's for, and the one thing they'll be able to do by the end.
2. **How do I start?** The two simple steps: *open this folder as your project in Claude Code*, then *say "I'm ready."* That's genuinely all it takes — and saying so puts a nervous newcomer at ease.
3. **What can I say?** The command list — the shortcuts *and* the plain-English phrase for each, so people know they never have to memorize a command. (This is the same seven you confirmed in 5.1.)

Then there are the **seed folders** — empty folders you ship on purpose so the learner has somewhere to land:

- **`workspace/`** — where the learner does the real work your course asks for. (You've been living in `workspace/my-course/` this whole time — that's this idea, one level up.)
- **`playground/`** — a no-stakes scratch area to experiment without breaking anything.

Shipping these folders (even empty) means a learner never has to wonder "where do I put my work?" — the answer is already there, waiting.

This is the last piece of the five-part format. Write the README, confirm the two folders, and your course is **fully assembled**.

## Practice

1. Write **`workspace/my-course/README.md`** with three parts:
   - **A one-paragraph description** of your course: what it teaches, who it's for, and the "you'll be able to do X" outcome.
   - **How to start:** open the folder as a project in Claude Code, then say "I'm ready."
   - **A command list:** the seven commands with the plain-English phrase beside each (a small table or a simple list is perfect). Quill can help you format it.

2. Confirm the seed folders exist inside your course: **`workspace/my-course/workspace/`** and **`workspace/my-course/playground/`**. If either is missing, ask Quill to create it. (An empty folder is fine — Quill can add a tiny placeholder file so it doesn't disappear.)

When the README is written and both folders exist, say "I'm ready" (or `/check`).

## Check

To pass, Quill reads `workspace/my-course/README.md` and confirms it has all three parts — a one-paragraph description, how-to-start instructions (open the folder; say "I'm ready"), and a command list — **and** confirms the `workspace/` and `playground/` folders exist inside your course.

**Pass looks like:** a short, friendly README a stranger could follow cold, plus the two seed folders present. When it passes, celebrate — that's the **`fully-assembled`** badge, and every part of the five-part format is now in place.

**Common mistakes Quill will gently point out:**
- A README that describes the course but forgets the *how to start* steps — those two lines are the most important part for a newcomer.
- A command list with shortcuts only and no plain-English phrasing (remember: plain English is the primary path).
- Missing a seed folder — Quill can create it in seconds.

## Challenge

Read your README out loud as if you were a friend who'd never heard of your course. Does the first paragraph make you want to start? Does "how to start" leave any doubt? Tweak one sentence to make it warmer or clearer, and tell Quill what you changed and why.

## Hints

- You've already written most of this. The description is your scope from Module 1; the command list is the seven from lesson 5.1. The README just gathers them in one friendly place.
- For the command list, reuse the two-column style from course-builder's own README: the command on the left, "or just say..." on the right.
- If a seed folder seems to vanish after you create it, that's because empty folders don't always stick — ask Quill to drop a tiny placeholder file inside so it stays.
