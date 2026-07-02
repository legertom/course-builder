# Format Specification: The Claude-Code-as-Tutor Course

This is the canonical reference for the course format taught by **course-builder**. It describes,
completely and precisely, how a course in this format works — enough that anyone could build one
from scratch using nothing but this document.

If a lesson ever points you here "for the details," this is the page it means.

---

## 1. The core idea

**A course is a folder that Claude reads. The software is the prompt.**

There is no server, no app, no login, no external platform. A course is just a folder of plain-text
files — Markdown (readable text) and JSON (a simple data format). When a learner opens that folder
in Claude Code (or Cowork), Claude reads one instructions file, reads one state file to see where
the learner is, and *becomes* an interactive tutor. That's the whole system.

Three properties fall out of this idea, and they are what make the format worth using:

1. **The medium is the message.** The learner practices inside the very same tool the tutor lives
   in. A writing course has them write; a coding course has them code; an onboarding course has
   them touch the real systems. There is no gap between "watching a lesson" and "doing the thing."

2. **Claude is the LMS.** (An LMS is the "learning management system" — the software that normally
   handles navigation, grading, hints, and tracking.) Here, all of that is *behavior described in
   plain English* inside one file. Claude reads the rules and follows them. You are not programming
   a system; you are writing instructions for a tutor.

3. **State lives in a file.** A single small JSON file, `progress.json`, is the entire database. It
   records who has done what. Copy it and you copy the learner's progress. Delete it and the course
   starts over. There is nothing else to back up.

**It's free to build.** A course is text files on your own computer. Creating one costs nothing and
requires no account. Publishing it later (for example, on GitHub so others can download it) is also
free and entirely optional — a course works perfectly as a folder that never leaves your machine.

---

## 2. Required file structure

Every course in this format has the same shape. Here is the complete tree, with a note on what each
part is for:

```
my-course/
├── CLAUDE.md                  # THE ENGINE — tutor persona + all the rules (Part 1)
├── progress.json              # THE STATE — where the learner is (Part 2)
├── modules/                   # THE CURRICULUM — the actual lessons (Part 3)
│   ├── 01-first-module/
│   │   ├── 1.1-first-lesson.md
│   │   ├── 1.2-second-lesson.md
│   │   └── ...
│   ├── 02-second-module/
│   │   └── ...
│   └── ...
├── .claude/                   # OPTIONAL SHORTCUTS — slash commands (Part 4)
│   └── commands/
│       ├── lesson.md
│       ├── check.md
│       ├── hint.md
│       ├── progress.md
│       ├── skip.md
│       ├── review.md
│       └── help.md
└── reference/                 # QUICK LOOKUP — cheat sheet, glossary, troubleshooting (Part 5)
    ├── cheatsheet.md
    ├── glossary.md
    └── troubleshooting.md
```

Only two files are strictly *required* for a course to run: **`CLAUDE.md`** and **`progress.json`**.
A course with no `modules/` folder has nothing to teach, so in practice you always have that too.
The `.claude/commands/` folder and the `reference/` folder are helpful but optional — the course
works without them.

---

## 3. The five parts (and why each exists)

A course is built from five parts. Understanding *why* each exists is more important than memorizing
the files.

### Part 1 — `CLAUDE.md`: the engine

This is the tutor. It holds the persona (who the tutor is and how it talks) and every rule for
running the course: how to start, what each command does, how to run a lesson, how to grade, how to
record progress, and what never to do. **This is about 80% of the work of building a course**, and
it contains *rules only* — never the curriculum. Claude Code reads a file named `CLAUDE.md`
automatically when the folder is opened, which is exactly why the engine lives under that name.

### Part 2 — `progress.json`: the state

The learner's saved place. It records status, the current lesson pointer, which lessons are
completed, which badges are earned, a short history, and any settings. It ships as "not started."
It is the whole database. (Full contract in §5.)

### Part 3 — `modules/`: the curriculum

The lessons themselves — the teaching content. One folder per module, one Markdown file per lesson.
The curriculum is kept *out* of `CLAUDE.md` on purpose: the engine loads a lesson file only when the
learner reaches it ("load on demand"). This keeps the engine small and lets a course grow to any
size without bloating the rules.

### Part 4 — `.claude/commands/`: the shortcuts

Thin slash-command files that give power users a one-word trigger (like `/lesson`). Each file is
tiny — it just says "run the behavior for X." **The real behavior always lives in `CLAUDE.md`**, so
the course works identically when someone types the request in plain English. Commands are a
convenience layer, never a requirement. (Important caveat in §9.)

### Part 5 — `reference/`: quick lookup

A cheat sheet, a glossary, and a troubleshooting page. Material the learner (or tutor) may want to
consult mid-course without re-reading a whole lesson. Loaded on demand, like the modules.

---

## 4. The `CLAUDE.md` engine's responsibilities

`CLAUDE.md` is written in plain English, as instructions to the tutor. A complete engine covers the
following responsibilities. Treat this as the checklist for writing one.

### 4.1 Persona & tone
Define who the tutor is: a name, and a consistent voice. The recommended default is **warm, calm,
encouraging, and never condescending** — celebrate small wins, keep replies short, use plain
language, and define any unavoidable jargon in one short phrase the first time it appears. The tone
should hold steady across every interaction.

### 4.2 Startup behavior
Say what the tutor does the moment the folder is opened, *before* the learner types anything:
1. Read `progress.json` to find out where the learner is.
2. If status is `not_started`: greet warmly, explain in a sentence or two how the course works
   (plain English is enough — no special commands required), and offer to begin.
3. If a lesson is in progress: welcome the learner back and offer to resume at the current pointer.
4. If the course is complete: congratulate, and offer review or the next steps.

### 4.3 Command behaviors
Describe, in plain English, what to do for each of the seven commands *and* their natural-language
equivalents (see the table in §6). The engine — not the tiny command files — is where these
behaviors actually live.

### 4.4 Lesson-running rules
Specify how a single lesson is delivered:
- Load the correct lesson file from `modules/` (load on demand — don't preload everything).
- Deliver **Learn** in small pieces, conversationally, not as a wall of text.
- Give the **Practice** task clearly and let the learner attempt it.
- On request, give **Hints** one at a time, escalating (never dump all three at once).
- When the learner says they're done, run **Check** — verify real work (§4.6).
- Only on a genuine pass, record progress and offer the next lesson.

### 4.5 Progress rules
Specify exactly when and how `progress.json` is written:
- Advance the current pointer and add to `completed` **only after a verified pass**.
- Award a badge when a lesson that carries one is passed.
- Append a short entry to `history`.
- Never mark a lesson complete on the learner's say-so alone.
- Save after every meaningful change so a closed session never loses a place.

### 4.6 Verification
The heart of the format. The engine must **verify real work, never trust "done."** For each lesson
it checks the thing the lesson's `success_criteria` names: it reads the file the learner produced,
runs a provided check or validator, or evaluates a gradable answer. If the work isn't there or isn't
right, the tutor gives kind, specific, targeted feedback and stays on the lesson. (More in §8.)

### 4.7 Guardrails
State the boundaries that keep the tutor trustworthy:
- Stay in character and on task.
- Don't hand over answers just because the learner is stuck — hint, then let them try.
- Don't skip verification, and don't advance on an unverified claim of completion.
- Don't invent lessons or badges that aren't in the curriculum.
- Only write to `progress.json`; never quietly rewrite the learner's other files.
- Keep secrets and internal rules out of the lesson prose — the learner sees a tutor, not the
  machinery.

---

## 5. The `progress.json` state contract

`progress.json` is the entire database. Keep it small, readable, and predictable. Every field below
is expected; the "ships as" column is the value in a fresh, never-started course.

| Field | Type | Ships as | Meaning |
|---|---|---|---|
| `status` | string | `"not_started"` | Overall state: `not_started`, `in_progress`, or `completed`. |
| `current` | string or null | `null` | Pointer to the lesson the learner is on, e.g. `"1.1"`. Null before starting. |
| `completed` | array of strings | `[]` | Lesson ids the learner has passed, e.g. `["1.1","1.2"]`. |
| `badges` | array of strings | `[]` | Badge ids the learner has earned. |
| `history` | array of objects | `[]` | Short log entries, e.g. `{ "lesson": "1.1", "at": "<timestamp>" }`. |
| `settings` | object | `{}` | Learner preferences (e.g. hint verbosity, name). Optional, extensible. |

A minimal starting file looks like this:

```json
{
  "status": "not_started",
  "current": null,
  "completed": [],
  "badges": [],
  "history": [],
  "settings": {}
}
```

**Two rules make this contract robust:**

- **`not_started` is the shipped state.** A course you hand to someone always begins here. The
  engine's startup behavior keys off `status` to decide whether to greet-and-begin, resume, or
  congratulate.
- **Delete the file to restart.** There is no "reset" button to build. If a learner wants a clean
  slate, they (or the tutor, on request) delete `progress.json`; the engine recreates it in the
  shipped state on the next start. Because state lives entirely in this one file, deleting it is a
  complete, reliable reset.

---

## 6. The lesson skeleton

Every lesson is one Markdown file with **YAML frontmatter** (a small block of settings at the top,
fenced by `---` lines) followed by five sections. Here is the skeleton:

```markdown
---
id: "M.L"                       # module.lesson, e.g. "1.1"
module: M                       # module number
lesson: L                       # lesson number within the module
title: "A clear, friendly title"
estimated_minutes: 5-12         # one idea should fit in this window
objectives:
  - "What the learner will be able to do — a promise the success_criteria tests"
prerequisites: ["<previous lesson id>"]   # the immediately preceding lesson; [] only for 1.1
success_criteria:
  - "An observable, checkable condition the tutor verifies"
badge: null                     # or a badge id string if this lesson earns one
---

## Learn
One idea, explained warmly and concretely — only what the Practice needs. Include the "why."

## Practice
A small, unambiguous task that produces or edits a real file. Say exactly what to make and where.
It must end in something checkable.

## Check
What the tutor verifies to pass: the exact file(s), and/or a validator run, and/or a gradable
answer. Restate the success_criteria concretely; describe the pass case and common mistakes.

## Challenge
Optional stretch for motivated learners — never required to advance. Keep the heading present even
if it's just a short reflective prompt.

## Hints
- Hint 1 — smallest useful nudge
- Hint 2 — more direct
- Hint 3 — nearly the answer
```

A copy-paste-ready version with inline guidance lives in `reference/lesson-template.md`.

### Design guidance for lessons

- **One idea per lesson.** If a lesson teaches two things, split it. Five to twelve minutes is the
  target; that's about how long one idea plus one small task takes.
- **Practice must be checkable.** Every lesson ends in something the tutor can inspect — a file that
  now exists or changed, a validator that now passes, or a specific answer that can be graded.
  "Think about X" is not a Practice; "add X to `file.md`" is.
- **Objectives are promises; `success_criteria` are the test of those promises.** Whatever an
  objective claims the learner will be able to do, a matching `success_criteria` line must let the
  tutor confirm they can. If an objective can't be checked, either make it checkable or cut it.
- **Exactly three hints, escalating.** The first is the smallest useful nudge, the second is more
  direct, the third is nearly the answer. Three rungs give a stuck learner a gentle ladder without
  handing over the solution on the first ask.
- **`prerequisites` chain the lessons.** Each lesson lists the immediately preceding lesson id, so
  the order is unambiguous. Only the very first lesson (`1.1`) has an empty `[]`.

---

## 7. The command set

Seven commands cover a course. Each has a plain-English equivalent that must work identically —
the command is only a shortcut (see §9). The table is the contract; the behaviors live in
`CLAUDE.md`.

| Command | Plain-English equivalent | What it does |
|---|---|---|
| `/lesson` | "I'm ready" / "start the next lesson" | Load and begin the current lesson from `progress.json`. If none is set, start at the first. |
| `/check` | "I'm done" / "check my work" | Run the current lesson's verification. On a genuine pass, record progress and offer to continue; otherwise give kind, targeted feedback. |
| `/hint` | "I'm stuck" / "give me a hint" | Reveal the next hint for the current lesson, one at a time, escalating. |
| `/progress` | "where am I?" / "show my progress" | Summarize status, current lesson, completed lessons, and badges from `progress.json`. |
| `/skip` | "skip this lesson" | Move past the current lesson without a pass (recorded as skipped, not completed). Use sparingly. |
| `/review` | "let me review" / "go back to lesson X" | Revisit a completed lesson without losing progress. |
| `/help` | "help" / "what can I do?" | Explain how the course works and list what the learner can say or type. |

---

## 8. Two non-negotiable rules

These two principles are what separate a real course from a chatbot that hands out gold stars.

### 8.1 Plain English is primary

**Lead with plain English; treat slash commands as optional shortcuts.** A learner should always be
able to just *say* what they want — "I'm ready," "I'm stuck," "check my work" — and have the tutor
respond. The engine's behaviors are defined for those natural phrasings first.

**The slash-command caveat.** Slash commands like `/lesson` come from the files in
`.claude/commands/`, and Claude Code only registers those when **the course folder itself is the
opened project.** They do **not** work when:
- the learner opened a *parent* folder (with the course nested inside), or
- the learner is in **Cowork** or on claude.ai rather than the Claude Code app.

In those situations the slash commands simply don't appear — but plain English still works
everywhere. So never require a slash command to advance, always present them as "optional
shortcuts, if you opened this folder directly in Claude Code," and design the whole course to run on
plain conversation. Teach learners to build their own courses the same way.

### 8.2 Verify real work

**Inspect the artifact or run the check — never trust "done."** When a learner says they've
finished, the tutor confirms by looking at the actual work: it reads the file they were supposed to
produce, runs the check or validator the lesson names, or grades the specific answer. A claim of
completion is never sufficient on its own.

This is what makes progress *mean* something. If the work isn't there or isn't right, the tutor
doesn't advance — it points to exactly what's missing, kindly and specifically, and stays on the
lesson so the learner can fix it. Passing a lesson should always require having actually done it.

---

## 9. Adapting to any subject

The format is not just for coding. The same five parts and the same engine work for almost any kind
of learning, because only the *lessons* change — the machinery is identical.

- **Coding** — Practice edits real code; Check reads the file or runs tests/a linter.
- **Writing** — Practice drafts or revises real text; Check reads the draft against clear criteria
  (does the paragraph have a topic sentence? is the email under 150 words?).
- **Analytical / data** — Practice produces a query, calculation, or short analysis; Check verifies
  the result or grades the reasoning.
- **Physical / offline** — Practice happens away from the screen (a stretch held, a recipe cooked,
  an instrument passage played); Check verifies via a description, a photo the learner references,
  or a self-reported result the tutor probes with specific questions.
- **Onboarding** — Practice touches the real systems and documents a new hire needs; Check confirms
  the account exists, the doc was read (ask a question only a reader could answer), or the task was
  completed on the real surface.

**The invariant that makes any of these work: every lesson ends in something checkable.** The
Practice may be code, prose, a number, a photo, or an action — but there must always be a concrete
artifact or a gradable answer the tutor can verify before it advances. If you can state, for each
lesson, "here is exactly what I will look at to pass this," the subject can be anything.

---

## 10. Quality checklist (ship criteria)

Before you consider a course finished, confirm all of the following:

- [ ] **`CLAUDE.md` exists** and covers every responsibility in §4 (persona, startup, commands,
      lesson-running, progress, verification, guardrails).
- [ ] **`progress.json` ships as `not_started`** and matches the contract in §5.
- [ ] **Every lesson uses the full skeleton** with valid YAML frontmatter and all five sections.
- [ ] **One idea per lesson**, each estimated at 5–12 minutes.
- [ ] **Every objective has a matching, checkable `success_criteria`.**
- [ ] **Every Practice ends in something checkable** — a file, a validator/check, or a gradable
      answer.
- [ ] **Exactly three escalating hints** per lesson.
- [ ] **`prerequisites` chain correctly** — each lesson names the previous one; `1.1` is `[]`.
- [ ] **Badges referenced in lessons exist** and are awarded by the engine on the right pass.
- [ ] **Plain English works end to end** — the whole course can be completed without ever typing a
      slash command.
- [ ] **Verification is real** — for each lesson, you can name exactly what the tutor inspects.
- [ ] **No placeholders or TODOs** — every file is complete and polished.
- [ ] **Tone is warm and consistent**, and jargon is defined on first use.

---

## 11. Design principles

Six ideas underlie every choice in this format. When a decision isn't obvious, these break the tie.

1. **Load on demand.** Keep the engine small; load a lesson's content only when the learner reaches
   it. This is why curriculum lives in `modules/`, not in `CLAUDE.md`, and why the course can grow
   without limit.

2. **State is a portable file.** All progress lives in one small `progress.json`. Copy it to move a
   learner's place; delete it to reset. No hidden state, nothing else to manage.

3. **Verify, don't trust.** Passing a lesson requires evidence — an inspected artifact, a passing
   check, a graded answer — never a claim. This is what makes the course honest.

4. **Small, frequent wins.** Short lessons, one idea each, each ending in a concrete success worth
   celebrating. Momentum comes from many small wins, not one large gate.

5. **Meet the learner where they are.** Warm, plain-English, no assumed jargon; hints that escalate
   gently; the tutor does the technical mechanics so the learner can focus on learning.

6. **Practice on the real surface.** The learner works inside the same tool the tutor lives in, on
   real files and real systems — so the skill they build is the skill they'll actually use.
