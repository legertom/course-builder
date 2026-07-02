# Cheat Sheet — Building a Course

The one page to keep open while you build. Everything here is covered, in order, by the six
modules of course-builder. Plain English is always the primary way to work — see the reminder at
the bottom.

---

## The five parts of a course, at a glance

A course is just a **folder of text files that Claude reads**. It has five parts:

| Part | What it is | Why it exists |
|---|---|---|
| **1. CLAUDE.md** | The **engine** — the tutor's name, voice, and all the rules for running the course. | Claude reads it first and *becomes* the tutor. About 80% of the work. Rules only — no lessons. |
| **2. progress.json** | The **state** file — where the learner is. | The whole "database." Ships as `not_started`; delete it to start over. |
| **3. modules/** | The **curriculum** — one folder per module, one file per lesson. | Kept out of CLAUDE.md so lessons load only when reached. This is *your* subject-matter content. |
| **4. .claude/commands/** | The **slash-command** shortcut files (one tiny file each). | Optional shortcuts. The real behavior lives in CLAUDE.md, so plain English always works too. |
| **5. reference/** | The **quick-lookup shelf** — cheatsheet, glossary, troubleshooting. | Lets lessons stay short and point here instead of re-explaining. |

Only **CLAUDE.md** and **progress.json** are strictly required to run; in practice you always have
**modules/** too. The last two are helpful but optional.

---

## The lesson skeleton (frontmatter fields)

Every lesson is **one Markdown file**: a frontmatter block (settings, fenced by `---` lines) plus
five sections. Copy `reference/lesson-template.md` rather than typing this from scratch.

```
---
id: "1.1"                       # the lesson number as text, in quotes
module: 1                       # module number
lesson: 1                       # lesson number within the module
title: "A clear, friendly title"
estimated_minutes: 8            # aim for 5–12; one idea should fit
objectives:
  - "What the learner will be able to DO — a promise you test below"
prerequisites: ["1.0"]          # the lesson right before this one; [] ONLY for 1.1
success_criteria:
  - "An observable, checkable condition — a file, a validator pass, or a gradable answer"
badge: null                     # null, or a badge id string if this lesson earns one
---

## Learn        — one idea, warmly, with the "why"
## Practice     — a small task that produces a real, checkable artifact
## Check         — exactly how the tutor confirms the Practice
## Challenge     — optional stretch; keep the heading even if it's a short prompt
## Hints         — exactly 3, escalating: nudge → more direct → nearly the answer
```

**The four rules that matter most:**
- **One idea per lesson**, 5–12 minutes. If it teaches two things, split it.
- **Every Practice ends in something checkable** — a file, a validator result, or a gradable answer.
- **Exactly 3 hints**, escalating.
- **prerequisites** = the id of the lesson immediately before; **`[]` only for lesson 1.1**.

---

## The 7 commands

Every one also works in plain English — the slash version is just a shortcut.

| Command | Just say... | What it does |
|---|---|---|
| `/course` | "where am I?" / "what's this?" | Show the module/lesson map and where the learner is now. |
| `/lesson` | "I'm ready" / "let's start" / "continue" / "next" | Start or resume the current lesson (Learn → Practice → Check → Challenge). |
| `/skip` | "skip this one" / "skip 2.2" | Move past a lesson **without** completing it — no pass, no badge. |
| `/progress` | "how am I doing?" | Report completed lessons, badges earned, and what's next. |
| `/hint` | "I'm stuck" / "give me a nudge" | Reveal the next escalating hint, one at a time. |
| `/check` | "I'm done" / "check my work" | Verify the current lesson's work; pass and save progress, or give kind feedback. |
| `/exit` | "I'm stopping for now" | Save progress, say goodbye, and explain how to come back. |

---

## The key moves (the whole build, start to finish)

1. **Copy the template.** Start from `template/` — a ready-made skeleton with the right shape —
   copied into `workspace/my-course/`. Quill runs the copy (`cp -R template workspace/my-course`).
   Never build from a blank folder.
2. **Edit progress.json.** Set `course` to your course's name; confirm `status` is `"not_started"`
   and `current` is `{ "module": 1, "lesson": 1 }`. Valid JSON, no trailing commas.
3. **Edit CLAUDE.md** — the engine, in four passes: (a) persona, tone, and startup; (b) the seven
   command behaviors + the plain-English-primary note; (c) lesson-running, progress-saving (write
   the file back!), verify-real-work, and guardrails; plus your **badge map**.
4. **Write lessons** under `modules/`, one Markdown file each: fill the frontmatter, write Learn +
   Practice (one idea, a produced artifact), make it checkable (observable `success_criteria` +
   a matching Check), add exactly 3 escalating hints and a Challenge. Add a `_module.md` per module
   (goal, lesson list, capability gained). Keep a clean prerequisite chain.
5. **Validate:** `python3 tools/validate-course.py workspace/my-course` — fix any hard errors, then
   run again until it comes back clean. (Warnings are fine to note.)
6. **Add the finishing pieces:** confirm the seven `.claude/commands/` files, fill in
   `reference/` (cheatsheet, glossary, troubleshooting), write the human `README.md`, and confirm
   the `workspace/` and `playground/` seed folders exist.
7. **Test & ship:** dry-run your course as a first-time learner, then share it — **optionally**
   push to GitHub (free), or just hand someone a copy of the folder. Either way, tell people to
   open the **course folder itself** (the one with `CLAUDE.md` in it).

**The validator command, every time:**

```
python3 tools/validate-course.py workspace/my-course
```

---

## Plain English is primary — the reminder

**Lead with plain English; treat slash commands as optional shortcuts.** A learner should always be
able to just *say* what they want ("I'm ready," "I'm stuck," "check my work") and have the tutor
respond.

Slash commands like `/lesson` only register in the Claude Code **app** when the learner opened **the
course folder *itself*** as their project (the shortcut files live in `.claude/commands/`). They do
**not** appear from a parent folder, or in Cowork / claude.ai. So never *require* a slash command —
plain English works everywhere. Build your own course the same way.
