---
id: "3.1"
module: 3
lesson: 1
title: "Persona, Tone & the First Hello"
estimated_minutes: 10
objectives:
  - "Give your tutor a name and a voice, and write the startup behavior that greets a brand-new learner."
prerequisites: ["2.3"]
success_criteria:
  - "workspace/my-course/CLAUDE.md names a tutor and states the audience, and has a startup section describing what to do on the first message (read progress.json; greet; offer lesson 1) — with the template's angle-bracket fill-ins replaced by real values in those sections."
badge: null
---

## Learn

Meet the most important file in your whole course: **CLAUDE.md** — the *engine*.

When someone opens your course folder in Claude Code, Claude reads `CLAUDE.md` first. Everything the tutor knows about how to behave lives here. This one file is roughly 80% of the work of building a course, so we'll take it a piece at a time over the next three lessons.

One thing to hold onto: **CLAUDE.md is rules, not curriculum.** It says *how to teach* — the tutor's voice, how to greet someone, what each command does. It does **not** contain the actual lessons; those live in separate files you'll write in Module 4. Keeping them apart means Claude only loads one lesson at a time instead of the whole course at once.

Today you'll write the first two pieces:

**1. The persona (name + voice).** Your tutor needs a name and a personality that fits your subject and your learners. A tutor teaching sourdough baking to nervous beginners sounds different from one drilling a sales team on objection handling. Decide:
- a **name** (ours is Quill),
- a **voice** in a sentence or two (e.g. "warm, patient, never rushes; celebrates small wins"),
- the **assumed level** of your audience (e.g. "complete beginners, assume no prior experience").

**2. The startup behavior.** This is what the tutor does the *instant* a learner sends their first message. Good startup logic:
- **reads `progress.json`** (the state file you customized in Module 2) to see where the learner is,
- if the status is `not_started`, **greets warmly** — a 3–4 line hello that says what the course teaches and what they'll be able to do by the end,
- leads with **plain English** ("just say 'I'm ready' to begin"), and **offers lesson 1**,
- if the learner is partway through, gives a short **"welcome back"** and points to their current lesson.

Your template `CLAUDE.md` already has these sections sketched with placeholders like `<YOUR TUTOR NAME>` and `<YOUR AUDIENCE>`. Your job is to replace them with real choices. If you want to see how a fully-written engine reads, peek at `reference/format-spec.md`.

## Practice

Open `workspace/my-course/CLAUDE.md` and fill in the **Persona / tone** and **Startup** sections.

1. **Persona / tone** — replace the placeholders with:
   - your tutor's **name**,
   - a one-or-two-sentence description of its **voice**,
   - a line naming **who the course is for** and their **assumed level**.

2. **Startup** — write, in plain English, what the tutor does on the first message:
   - read `progress.json`,
   - if `not_started`, greet warmly (3–4 lines: what the course teaches + the outcome), lead with plain English, and offer lesson 1,
   - if already in progress, welcome them back and point to their current lesson.

Tell Quill when you've saved your changes, or just say "check my CLAUDE.md." Quill can also do the typing for you — tell it the name, voice, and audience and it will fill the sections in.

## Check

Quill will **read `workspace/my-course/CLAUDE.md`** and confirm:
- a **real tutor name** is present (not the placeholder `<YOUR TUTOR NAME>`),
- the **audience / assumed level** is stated,
- there's a **Startup section** that describes reading `progress.json`, greeting on `not_started`, and offering lesson 1.

**Pass looks like:** every placeholder in these two sections is replaced with your own words, and the startup steps are all there.

**Common mistakes:**
- **Placeholders left behind** — leftover `<YOUR AUDIENCE>` or `<YOUR TUTOR NAME>` text means it's not done yet. Quill will point to the exact spot.
- **A name but no voice** — "the tutor is called Sage" is a start, but add the personality so the greeting has a tone to match.
- **A greeting with no offer to begin** — make sure the startup ends by inviting the learner to start lesson 1 in plain English.

## Challenge

Read your greeting out loud as if you were a first-time learner who's a little unsure of themselves. Does it feel welcoming? Does it make the payoff clear in one line? Tweak a sentence so the very first thing your learner reads makes them want to keep going.

## Hints

- Not sure what to name it? Pick something that fits the subject's mood — calm and encouraging for beginners, crisp and focused for professionals. You can always rename later.
- For the startup, write it as a short numbered list of actions: "1. Read progress.json. 2. If not_started, greet…" — plain steps are easier for the tutor to follow than a paragraph.
- Stuck on the exact wording? Tell Quill your subject, audience, and desired vibe, and ask it to draft the persona and startup sections for you — then adjust anything that doesn't sound like you.
