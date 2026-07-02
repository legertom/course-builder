# Troubleshooting

Something not working? Take a breath — **errors are a completely normal part of building a course**,
not a sign you did anything wrong. Almost every problem here is a one-line fix, and Quill is happy to
fix any of them with you. Find the symptom that matches and follow the fix.

---

## A slash command says "unknown" or just does nothing

**What's happening:** Slash commands like `/lesson` only register in the Claude Code **app** when
you opened **the course folder *itself*** as your project — the folder that contains `CLAUDE.md`.
They won't appear if you opened a *parent* folder, or if you're in **Cowork** or on **claude.ai**.

**The fix:** You have two easy options, and neither is a real problem:
- **Just use plain English.** Say what you want — "I'm ready," "check my work," "I'm stuck." Plain
  English works *everywhere*, and it's the primary way to use any course in this format.
- Or, in the Claude Code app, reopen the **course folder directly** as your project so the shortcut
  files in `.claude/commands/` are visible.

You never *need* a slash command to advance. If one didn't register, nothing's broken — plain
English does exactly the same thing.

---

## progress.json "won't read" / won't parse

**What's happening:** `progress.json` must be **valid JSON**, and JSON is fussy about punctuation.
The most common culprit by far is a **trailing comma** — an extra comma *after* the last item in a
list or object. JSON allows commas *between* items but never after the last one.

**The fix:**
- Look for a comma right before a closing `]` or `}` and remove it.
- Check that every quote and brace has its matching partner, and that keys are in `"double quotes"`.
- Run the validator — it points straight at the problem:
  `python3 tools/validate-course.py workspace/my-course`
  A malformed file shows as: *"progress.json is not valid JSON … A stray comma is the usual cause."*
- If it's badly tangled, remember the safety net: **deleting `progress.json` restarts the course**,
  and the engine recreates a fresh one. Quill can also just fix the comma for you.

---

## A lesson fails the validator

Run the validator to see exactly which file and which problem:
`python3 tools/validate-course.py workspace/my-course`. It reads the message to you line by line.
Here's what the common ones mean:

- **"frontmatter missing field(s): …"** *(hard error)* — A required field is absent. Every lesson
  needs all nine: `id`, `module`, `lesson`, `title`, `estimated_minutes`, `objectives`,
  `prerequisites`, `success_criteria`, `badge`. Add the named field. (Copying
  `reference/lesson-template.md` starts you with all of them in place.)
- **"no YAML frontmatter (must start with a --- block)"** *(hard error)* — A `---` fence at the top
  or bottom of the settings block got deleted, so the frontmatter isn't recognized. Put both `---`
  lines back, one above and one below the settings.
- **"missing section ## …"** *(hard error)* — One of the five headings is gone. Every lesson needs
  all five, spelled exactly: `## Learn`, `## Practice`, `## Check`, `## Challenge`, `## Hints`. Add
  the missing one back.
- **"found N hint(s) under ## Hints (the format expects exactly 3, escalating)"** *(warning)* — You
  have two, or four, instead of three. This won't block the course from running, but the format
  wants **exactly three escalating hints**, so adjust to three bullets: nudge → more direct →
  nearly the answer.
- **"'prerequisites' should be a list"** *(warning)* — Write it as `["1.1"]` (the lesson right
  before) or `[]` for lesson 1.1 only.

Fix the ❌ **hard errors** first — those are what must go — then re-run until it comes back clean.
⚠️ warnings are worth tidying but won't stop your course from working.

---

## Leftover `<PLACEHOLDER>` text from the template

**What's happening:** The template ships with fill-in markers like `<YOUR TUTOR NAME>`,
`<YOUR AUDIENCE>`, or a `<BADGE MAP>` stub. If any survive, that section isn't finished yet — and
the validator will warn: *"still contains a `<PLACEHOLDER>` — fill it in with your own content."*

**The fix:** Open the file it names and replace each placeholder with your own words — your tutor's
name, your audience, your badge map. Then re-run the validator to confirm none remain. (This is a
warning, not a hard error, but leaving placeholders in means the course reads as unfinished, so
clear them before you share.)

---

## The tutor won't greet me when I open the folder

**What's happening:** Claude only becomes your tutor when it can find and read `CLAUDE.md`. If the
greeting never comes, `CLAUDE.md` almost certainly isn't at the **root of the folder you opened** —
either it's nested one level down, or you opened a *parent* folder instead of the course folder
itself.

**The fix:**
- Make sure `CLAUDE.md` sits **directly inside** the folder you open as your project — not in a
  subfolder. When someone shares a course, tell them to open the folder that has `CLAUDE.md` in it.
- Confirm the engine is actually present and complete:
  `python3 tools/validate-course.py workspace/my-course`
  A missing engine shows as: *"CLAUDE.md is missing — this is the engine that turns Claude into your
  tutor."* A very short one warns that it needs a persona, startup, and rules.
- If `CLAUDE.md` is there but the greeting is thin, check its **startup** section describes reading
  `progress.json` and greeting on `not_started`.

---

## Validator says "Not a folder" or "file not found"

**What's happening:** The path you gave doesn't point at a real course folder — usually the wrong
path, or the command was run from the wrong directory.

**The fix:**
- Pass the path to your course folder: `python3 tools/validate-course.py workspace/my-course`.
  Note it's **`workspace/my-course`** — your own course — not `workspace` and not the course-builder
  root.
- Run it from the **course-builder root folder**, so that both `tools/` and `workspace/my-course`
  resolve. If paths still don't line up, that's the cause — Quill will re-run it from the right
  place.
- Double-check the folder name matches what you actually created (if you named yours something other
  than `my-course`, use that name in the path).

---

**A last reassurance:** none of these are failures — they're the normal bumps of building something
real. When the validator complains or something doesn't greet you, stay calm, read the message, fix
the one thing it names, and run it again. You've got this.
