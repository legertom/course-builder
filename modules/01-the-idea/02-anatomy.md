---
id: "1.2"
module: 1
lesson: 2
title: "Anatomy of a Claude course: the five parts"
estimated_minutes: 10
objectives:
  - "Name the five parts of a Claude course and describe what each one does in your own words"
prerequisites: ["1.1"]
success_criteria:
  - "workspace/notes-anatomy.md lists the five parts (CLAUDE.md, progress.json, modules, commands, reference) with a short description of each"
badge: null
---

## Learn

Now that you have an idea, let's peek under the hood. Every course in this format — including this very one you're taking — is built from **five parts**. Don't worry about memorizing details; I just want you to recognize the pieces so the rest of the course feels familiar.

**1. CLAUDE.md — the engine.** This is the instruction file Claude reads first. It holds the tutor's personality, the tone, and all the rules for running the course: how to greet the learner, how to check work, how to give hints. Think of it as the brain. It's most of the work in building a course — but it's all written in plain English, and I'll help you write it.

**2. progress.json — the state file.** This little file remembers where the learner is: which lesson they're on, what they've finished, which badges they've earned. When we say **"state lives in a file,"** this is what we mean — this one file is the whole memory of the course. Ships as "not started"; delete it to start over.

**3. modules/ — the curriculum.** This is the actual teaching content: one folder per module, one text file per lesson. Keeping lessons here (instead of stuffing them into CLAUDE.md) means Claude only loads a lesson when it's needed. This is where *your* subject-matter expertise lives.

**4. .claude/commands/ — the slash commands.** These are the optional keyboard shortcuts, like `/lesson` or `/hint`. They're thin — the real behavior lives in CLAUDE.md — so plain English always works even if someone never touches a slash command.

**5. reference/ — the quick-lookup shelf.** A cheat sheet, a glossary, a troubleshooting page. Handy references the tutor (or the learner) can glance at without wading through everything.

Two ideas tie these together:

- **"Claude is the LMS."** An LMS is the software that usually runs online courses — tracking progress, grading, showing the next lesson. Here there's no such software: Claude does all of that, just by following the plain-English rules in CLAUDE.md.
- **The Learn → Practice → Check → Challenge arc.** Every lesson follows the same friendly rhythm: **Learn** one idea, **Practice** it by making something real, **Check** that it worked, and an optional **Challenge** to stretch further. You're feeling this rhythm right now.

Want the full picture in one place? There's a complete reference at **reference/format-spec.md** you can browse anytime. For this lesson, the five parts above are all you need.

## Practice

Let's make sure the five parts stick. In your own words — not copied from above — jot down the five parts and what each one does. One short line each is plenty.

Tell me your descriptions and I'll save them to **workspace/notes-anatomy.md**. Or if you'd rather, dictate it as a list and I'll write it down. The goal isn't perfect wording; it's that *you* can say what each piece is for.

## Check

To pass, your notes file needs all five parts named, each with a plausible description. Here's what I'll do:

- I'll read **workspace/notes-anatomy.md** and confirm it names all five: **CLAUDE.md, progress.json, modules, commands, and reference** — each with a short "what it does."

**Pass looks like:** all five are present and each description is roughly right (e.g., "progress.json remembers where I am").

**Common mix-ups I'll gently catch:** swapping two roles (for instance, saying the lessons live in CLAUDE.md — they live in modules/), or listing only four parts. If something's off, I won't just mark it wrong; I'll point to the one that needs a tweak and let you fix it.

## Challenge

Optional: for each of the five parts, add one line saying how *your own* course (from your idea in lesson 1.1) might use it. For example, "modules/ — a folder for my three coffee lessons." This quietly turns the anatomy into a first sketch of your course.

## Hints

- Picture a classroom: which part is the *teacher's rulebook*, which is the *attendance sheet*, which is the *textbook*? That maps neatly onto CLAUDE.md, progress.json, and modules.
- If a description won't come, describe the part by what would break without it — "without progress.json, the course would forget where I am."
- Peek back at the Learn section or open **reference/format-spec.md**, then close it and write the descriptions from memory in your own words.
