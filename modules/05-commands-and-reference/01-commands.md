---
id: "5.1"
module: 5
lesson: 1
title: "Slash Commands and Plain English"
estimated_minutes: 8
objectives:
  - "Confirm your course has the seven slash-command files, and explain why plain English is the primary way to use them"
prerequisites: ["4.5"]
success_criteria:
  - "workspace/my-course/.claude/commands/ contains the seven command files (course, lesson, skip, progress, hint, check, exit), and the learner has written a one-line note in workspace/my-course/README-notes.md stating that plain English works everywhere"
badge: null
---

## Learn

You've seen shortcuts like `/lesson` and `/check` all through course-builder. Now let's look at how they actually work — because you already have them in your own course, and they're simpler than they look.

A slash command is just a **tiny text file** that says "do the thing described in CLAUDE.md." Your course keeps these files in a folder called `.claude/commands/`, one small file per command. Open one and you'll see it's a single sentence — for example, `lesson.md` just says *"Follow the `/lesson` rules defined in CLAUDE.md."* That's the whole file. The real behavior — what actually happens when someone starts a lesson — lives in your engine (CLAUDE.md), which you already wrote. The command file just **forwards** to it.

Why do it this way? Because it means every command works **two ways**:

- As a shortcut: the learner types `/lesson`.
- As plain English: the learner says *"let's start the lesson"* — and CLAUDE.md handles it exactly the same, because that's where the real rules are.

Here's the important caveat, and it's the reason **plain English is your primary path**: slash commands only appear in the Claude Code app when someone opens **your course folder *itself*** as their project. If they open a parent folder, or they're in Cowork or claude.ai, the `/` shortcuts simply won't show up. But plain English *always* works, everywhere. So the shortcuts are a nice-to-have; the plain-English phrasing is what you can truly rely on.

The good news: the template you copied already includes all seven command files, ready to go. You don't have to write them — you just need to confirm they're there and understand what they do.

The seven commands are: **course** (show the map), **lesson** (start/continue), **check** (check my work), **hint** (give me a nudge), **progress** (how far along am I), **skip** (move past this one), and **exit** (pause and save my spot).

## Practice

Two small steps.

1. Ask Quill to **list the files** in `workspace/my-course/.claude/commands/` and confirm all seven are present: `course.md`, `lesson.md`, `skip.md`, `progress.md`, `hint.md`, `check.md`, and `exit.md`. (If one is missing, Quill can copy it from the template — but the template ships all seven, so they should already be there.)

2. Create a short note file at **`workspace/my-course/README-notes.md`** with **one line** reminding future users that plain English works everywhere — even when the slash shortcuts don't show up. Something like:

   > *Plain English always works. Slash commands (`/lesson`, `/check`, ...) are optional shortcuts that only appear when you open this course folder itself in the Claude Code app — but you can always just say what you want.*

Write it in your own words. When both steps are done, say "I'm ready" (or `/check`) and Quill will verify.

## Check

To pass:

- Quill lists `workspace/my-course/.claude/commands/` and confirms **all seven** command files are present.
- Quill reads `workspace/my-course/README-notes.md` and confirms it contains a one-line note saying **plain English works everywhere** (the shortcuts are optional).

**Pass looks like:** seven files in the commands folder, and a note that clearly states plain English is the reliable, primary way to use the course.

**Common mistakes Quill will gently point out:**
- Thinking a slash command is *required* — it never is; the plain-English phrase always does the same thing.
- A missing command file (rare, since the template ships all seven) — Quill can copy the missing one from the template.
- Forgetting to write the note, or writing a note that describes the commands but never says plain English works everywhere.

## Challenge

Open one of the command files — say `check.md` — and read its single line. Then tell Quill, in your own words, where the *real* behavior for `/check` actually lives and why keeping it there (not in the command file) is a good idea. This locks in the "logic lives in CLAUDE.md" mental model you'll rely on for the rest of your course.

## Hints

- The commands folder is hidden — its name starts with a dot (`.claude`). Ask Quill to list it for you; it can see hidden folders even when your file browser doesn't.
- Your note doesn't need to be long. One sentence is plenty: plain English always works, slash commands are optional shortcuts that only show up when the course folder itself is open.
- If a command file is missing, don't write it from scratch — ask Quill to copy it from the matching file in `template/.claude/commands/`.
