---
id: "3.2"
module: 3
lesson: 2
title: "What Each Command Does"
estimated_minutes: 10
objectives:
  - "Define the behavior of all seven commands in CLAUDE.md, and make plain English the primary way to trigger them."
prerequisites: ["3.1"]
success_criteria:
  - "workspace/my-course/CLAUDE.md defines the behavior of all seven commands (/course, /lesson, /skip, /progress, /hint, /check, /exit) and states that plain English is the primary way to trigger them."
badge: null
---

## Learn

Your tutor has a name and knows how to say hello. Now let's teach it what to *do* when a learner wants to move around the course.

A course in this format understands **seven commands**. Here's what each one is for:

- **/course** — show the big picture: the module and lesson map, and where the learner is now.
- **/lesson** — start or resume the current lesson (deliver its Learn → Practice → Check).
- **/skip** — move past the current lesson without completing it (some learners already know the material).
- **/progress** — report how far along the learner is: completed lessons, badges earned, what's next.
- **/hint** — give the next escalating hint for the current Practice (nudge, then firmer, then nearly the answer).
- **/check** — verify the learner's work for the current lesson and, if it passes, mark it complete.
- **/exit** — end the session gracefully, remind the learner their progress is saved, and invite them back.

Here's the key idea, and it's the most important one in this lesson: **the real behavior of these commands lives in `CLAUDE.md`, in plain English.** They are not code. `/hint` works because your `CLAUDE.md` says, in words, "when the learner asks for a hint, give the next one." That's it.

Why does that matter? Because it means **plain English is the primary interface.** A learner can type `/hint`, *or* they can just say "I'm stuck, give me a hint" — and both work, because the tutor is reading intent, not parsing a command. The slash commands are convenient shortcuts, nothing more.

There's a real catch worth writing down (Module 5 covers it fully): the slash `/` shortcuts only register in the Claude Code app when the learner has opened **the course folder itself** as their project. Open a parent folder, or use Cowork, and the `/` versions won't show up — but plain English *always* works. So your engine should treat plain English as the main road and slash commands as a nice-to-have.

Your template `CLAUDE.md` has a **command behaviors** section with each command listed. Your job is to describe what each one does *for your course*, and to include a line saying plain English is the primary way to trigger them.

## Practice

Open `workspace/my-course/CLAUDE.md` and complete the **command behaviors** section.

For **each** of the seven commands — `/course`, `/lesson`, `/skip`, `/progress`, `/hint`, `/check`, `/exit` — write one or two plain sentences describing what the tutor should do when a learner uses it (or says the equivalent in plain English).

Then add a clear note near that section, in your own words, stating that **plain English is the primary way to trigger any command** and that the slash versions are optional shortcuts.

You can adapt the wording to your subject, but every command needs a described behavior — not just a name. Tell Quill when you've saved, or say "check my commands." Quill is happy to draft this section for you if you'd rather review than write from scratch.

## Check

Quill will **read `workspace/my-course/CLAUDE.md`** and confirm:
- **all seven** commands (`/course`, `/lesson`, `/skip`, `/progress`, `/hint`, `/check`, `/exit`) have a **described behavior**, not just a name in a list,
- there's a **plain-English-primary note** saying learners can trigger commands by just talking, with slash commands as optional shortcuts.

**Pass looks like:** seven commands, each with a sentence or two of behavior, plus the plain-English note.

**Common mistakes:**
- **Names without behaviors** — a bare list like "`/hint`, `/check`, `/exit`" isn't enough; each needs to say what happens.
- **Missing a command** — it's easy to skip `/skip` or `/exit`. Quill will tell you which one is missing.
- **Forgetting the plain-English note** — this line is what makes your course work in Cowork and from parent folders, so don't leave it out.

## Challenge

Pick one command and write, next to its behavior, an example of the **plain-English phrase** a learner might use instead — like "how am I doing?" for `/progress`. Adding a few of these makes it obvious to future-you (and to the tutor) that talking naturally is expected, not a fallback.

## Hints

- Go down the list one command at a time and finish the sentence "When the learner does this, the tutor should…" — that turns each into a behavior instead of a label.
- The plain-English note can be short: one line like "Learners can trigger any of these by just saying what they want; the slash commands are optional shortcuts." Put it right above or below the command list.
- Want a head start? Ask Quill to draft all seven behaviors based on your course, then edit any that don't fit how you want your tutor to act.
