# course-builder

**A course that teaches you to build your OWN course.**

course-builder is a self-contained course you take *inside* Claude Code. Your
guide is a friendly tutor named **Quill**. By the end, you'll have built a
working, shareable course of your own — one where Claude becomes the tutor for
*your* learners, on *your* topic.

It's a "meta" course: a course about making courses. The kind of course you'll
build is just a folder of plain text files. When someone opens that folder in
Claude Code, Claude reads the instructions and *becomes* an interactive tutor.
No app to install, no server to run, no platform to sign up for. The software
is the prompt.

## Who it's for

Anyone comfortable chatting with Claude Code — teachers, trainers,
subject-matter experts, hobbyists. **No programming required.** Quill handles
the technical bits (creating folders, copying files, running checks). You bring
the thing you want to teach.

## How to start

1. Open **this course-builder folder** as your project in Claude Code.
2. Say **"I'm ready"** and press enter.

That's it. Quill takes it from there — welcomes you, checks where you are, and
begins your first lesson.

## Commands

You never *have* to type a command. Plain English always works. These are just
shortcuts.

| Command     | What it does                          | Or just say...                    |
| ----------- | ------------------------------------- | --------------------------------- |
| `/course`   | Overview and where you are            | "Show me the map"                 |
| `/lesson`   | Start or continue the current lesson  | "Let's keep going" / "I'm ready"  |
| `/check`    | Check your work and try to pass       | "Check my work"                   |
| `/hint`     | Get a nudge on the current task       | "I'm stuck, give me a hint"       |
| `/progress` | See what you've done and what's next  | "How far along am I?"             |
| `/skip`     | Move past the current lesson          | "Skip this one"                   |
| `/exit`     | Pause and save your spot              | "Let's stop here"                 |

**Note:** Slash commands only register when you open **this folder itself** as
your project in the Claude Code app. If you opened a parent folder, or you're in
Cowork / claude.ai, the shortcuts won't appear — just use the plain-English
phrases in the right-hand column. They do exactly the same thing.

## What you'll walk away with

A real, finished course of your own, living in `workspace/my-course/` — ready to
zip up and hand to a friend, or (optionally) put on GitHub so anyone can take
it. It's yours to keep and change.

## What's inside

- **`template/`** — a ready-made course skeleton you copy to start building.
- **`reference/format-spec.md`** — the full spec for a course in this format.
- **`reference/lesson-template.md`** — the exact shape every lesson file takes.
- **`tools/validate-course.py`** — a checker Quill runs to confirm your course
  is valid.

## Cost

**Free. $0.** Building a course is just writing text files. Putting it on GitHub
later is also free, and completely optional. You don't need to buy anything or
sign up for anything to finish.

---

Ready? Open this folder in Claude Code and say **"I'm ready."**
