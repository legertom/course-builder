# Glossary

Plain-English definitions of the terms you'll meet while building a course. One or two sentences
each — no jargon left undefined.

---

**Course engine (CLAUDE.md)** — The instruction file Claude reads first when your course folder is
opened; it holds the tutor's name, voice, and every rule for running the course. It's the "brain,"
and it contains rules only — never the actual lessons.

**progress.json / state** — The single small file that remembers where a learner is: which lesson
they're on, what they've finished, and which badges they've earned. It's the entire "database" of
your course, so copying it moves a learner's place and deleting it starts the course over.

**Module** — A big chunk of your course, like a chapter, grouping several related lessons under one
theme. Each module lives in its own folder and has a short `_module.md` intro.

**Lesson** — One small teaching step, taught as a single Markdown file with a fixed shape. Each
lesson covers **one idea** in about 5–12 minutes and ends in something the tutor can check.

**Frontmatter** — The small block of settings at the very top of a lesson file, fenced above and
below by `---` lines. It's the lesson's "ID card": its id, title, objectives, prerequisites, and
how to know when the learner has passed.

**YAML** — The simple `key: value` format used inside the frontmatter to list a lesson's settings.
You don't need to learn it — you just copy the shape from the template and fill in the values.

**Objective** — A one-line promise of what the learner will be able to *do* after a lesson,
starting with a verb they can actually perform ("shape," "explain," "set up"). Every objective must
have a matching `success_criteria` that tests it.

**success_criteria** — The observable, checkable condition in the frontmatter that means the lesson
is passed — a file that exists, a validator result, or a specific gradable answer. If it says
"understands X," it isn't checkable yet; rewrite it as something you could open, count, or read.

**Learn / Practice / Check / Challenge arc** — The friendly rhythm every lesson follows: **Learn**
one idea, **Practice** it by making something real, **Check** that it worked, and an optional
**Challenge** to stretch further. (Hints sit underneath as a fifth section for when a learner is
stuck.)

**Hint** — One of exactly three escalating nudges the tutor reveals **one at a time** when a learner
is stuck: a gentle nudge, then a more direct one, then nearly the answer.

**Badge** — A small reward the tutor awards when a specific lesson is passed, to celebrate a
milestone. A "badge map" in CLAUDE.md tells the tutor which lesson earns which badge.

**Slash command** — A one-word shortcut like `/lesson`, backed by a tiny file in `.claude/commands/`
that simply forwards to a behavior described in CLAUDE.md. It's a convenience only — the same
request works when the learner just types it in plain English.

**Plain-English fallback** — The principle that a learner can always just *say* what they want
("I'm ready," "check my work") and the tutor responds, even where slash commands don't appear.
Plain English is actually the *primary* path; slash commands are the optional extra.

**Tutor persona** — The character your engine defines: a name and a consistent voice (the default
is warm, calm, encouraging, and never condescending) that the tutor holds across every interaction.
In course-builder, that tutor is named **Quill**.

**Template** — The ready-made skeleton in the `template/` folder: bare starter files with the
correct structure that you copy into `workspace/my-course/` and fill in. It's inert scaffolding, not
a working course on its own.

**Validator** — The bundled checker `tools/validate-course.py`. Run it on a course folder and it
reports whether the structure and lesson frontmatter are valid, flagging **hard errors** (which must
be fixed) and gentler **warnings** (worth tidying, but not fatal).

**Workspace** — The folder where the learner does the real work a course asks for. In course-builder
you build *your* course inside `workspace/my-course/`; a course you build ships its own empty
`workspace/` for its learners.

**Playground** — A no-stakes scratch folder shipped with a course so learners have somewhere to
experiment without breaking anything.

**Reference** — The `reference/` folder: a quick-lookup shelf holding a cheatsheet, a glossary, and
a troubleshooting guide, so lessons can point to it instead of re-explaining the basics.

**Deploy / GitHub (optional)** — Sharing your finished course. **GitHub** is a free website that
stores folders of files and gives you a link to hand to others; pushing your course there backs it
up and makes it shareable. It's entirely optional and needs no account — you can just share a copy
of the folder instead. Either way, it's free.

**Markdown** — The plain-text formatting used for lessons and notes, where `#` marks headings and
`-` marks bullet points. It stays readable as ordinary text, which is why a course is just a folder
of text files.
