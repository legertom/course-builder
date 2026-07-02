---
id: "2.3"
module: 2
lesson: 3
title: "Draft your outline: modules, lessons, objectives"
estimated_minutes: 12
objectives:
  - "Write an OUTLINE.md that lists your course's modules and, under each, its lessons with a one-line objective, sequenced so every lesson depends only on earlier ones."
prerequisites: ["2.2"]
success_criteria:
  - "workspace/my-course/OUTLINE.md exists and lists at least 2 modules, each with its lessons and a one-line objective per lesson, in a sensible order."
badge: "scaffolded"
---

## Learn

You have a course folder and a named state file. Now let's give the course a *map*. An **outline** is the whole course sketched from a height: the modules, the lessons inside each, and one plain sentence saying what each lesson lets the learner *do*. You are not writing lessons yet — you are deciding what lessons there will be and in what order.

Three layers, top to bottom:

1. **Modules** — the big chunks. A module is a theme, like a chapter. ("Knead & Shape.")
2. **Lessons** — the small steps inside a module. Each teaches **one idea** in 5–12 minutes. ("Shape a boule.")
3. **Objectives** — one line per lesson finishing the sentence *"After this, the learner can…"* ("…shape wet dough into a round loaf without it sticking.")

The one habit that makes an outline good is a **clean prerequisite chain**: each lesson should only need what *earlier* lessons already taught. A learner should never hit a lesson that assumes something they haven't met yet. So put first things first — "measure your ingredients" comes before "mix the dough," which comes before "shape the loaf." If you notice a lesson leaning on something that appears later, slide it earlier. This ordering is exactly what you scoped back in lesson 1.3, now broken into steps.

Keep objectives **active and checkable** — start them with a verb the learner can actually *do*: "list," "shape," "explain," "set up." Avoid vague ones like "understand baking" (how would you ever check that?). A good objective quietly tells you what the lesson's practice will be.

Two modules with a few lessons each is plenty to start. You can always add more later — this is a sketch you'll refine, not a contract.

## Practice

Create a new file, **workspace/my-course/OUTLINE.md** (I can create it and type as you dictate), laying out your course. Use a simple shape like this:

```
# <Your course name> — Outline

## Module 1: <module title>
- Lesson 1.1: <lesson title> — <one-line objective, starts with a verb>
- Lesson 1.2: <lesson title> — <one-line objective>

## Module 2: <module title>
- Lesson 2.1: <lesson title> — <one-line objective>
- Lesson 2.2: <lesson title> — <one-line objective>
```

Your outline needs **at least 2 modules**, each with its lessons, and **one objective for every lesson**. Order them so each lesson only depends on earlier ones. Tell me the subject and we'll draft it together — I'll write it down and you make the calls about titles and order.

## Check

To pass, I will open **workspace/my-course/OUTLINE.md** and confirm:

- The file **exists** and is readable.
- There are **at least 2 modules**, each clearly titled.
- Each module lists its **lessons**, and **every lesson has a one-line objective**.
- The order is **sensible** — no lesson relies on something taught later.

**Pass looks like:** two or more modules, every lesson carrying a short verb-first objective, arranged so a learner could go top to bottom without ever being asked to know something they haven't learned yet. When it passes, you earn the **scaffolded** badge — your course now has a real skeleton *and* a plan for what fills it.

**What I'll nudge on (kindly):**
- **A missing objective** — a lesson with just a title. I'll ask what the learner should be able to *do* after it.
- **A vague objective** — "understand X." I'll help reshape it into something checkable, like "explain X in two sentences" or "do X."
- **An out-of-order lesson** — one that depends on a later lesson. I'll suggest moving it earlier so the chain stays clean.

## Challenge

Look at your outline and ask: *is any single lesson trying to teach two ideas?* If a lesson's objective has an "and" in it ("mix the dough **and** shape the loaf"), that's often two lessons hiding as one. Splitting it now — while it's just a line in an outline — is far easier than untangling it later. Try splitting any two-idea lessons into two.

## Hints

- Start from your lesson-1.3 outcome and break it into a handful of steps — those steps are your lessons. Group related steps into modules.
- For each lesson, finish the sentence "After this, the learner can ___" with a verb — that sentence *is* your objective.
- Read your lessons top to bottom as if you knew nothing: the first time you think "wait, I haven't learned that yet," move the lesson it needs earlier.
