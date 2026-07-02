---
id: "5.2"
module: 5
lesson: 2
title: "Reference Materials: Cheatsheet, Glossary, Troubleshooting"
estimated_minutes: 12
objectives:
  - "Fill in a cheatsheet, glossary, and troubleshooting guide in your course's reference folder with real entries drawn from your own content"
prerequisites: ["5.1"]
success_criteria:
  - "workspace/my-course/reference/ has non-empty cheatsheet.md, glossary.md, and troubleshooting.md, each with at least a few real entries relevant to the learner's own course"
badge: null
---

## Learn

Notice how course-builder keeps pointing you to files like `reference/format-spec.md` and `reference/lesson-template.md` instead of re-explaining everything inside each lesson? That's a `reference/` folder at work — a small shelf of **quick-lookup material** so your lessons stay short and your learner (and Claude) can find answers fast.

A good `reference/` folder usually holds three files, and yours will too:

- **`cheatsheet.md`** — the key commands or actions at a glance. For a Claude course, that's often the command list (start a lesson, check my work, get a hint) plus any go-to steps a learner repeats. Think "the one page I'd tape to the wall."
- **`glossary.md`** — plain-English definitions of the terms your course uses. Every time your course introduces a word a newcomer might not know, it belongs here in one short sentence. This is what lets your lessons drop a term and say "see the glossary" instead of stopping to define it again.
- **`troubleshooting.md`** — common problems paired with fixes. "It says X → try Y." Whatever trips people up in *your* subject, capture it here so they're never stuck for long.

The trick is that these are pulled from **your own course's content** — not generic filler. Your glossary defines *your* terms. Your troubleshooting covers *your* likely snags. A few real, specific entries beat a long list of vague ones.

## Practice

Create (or fill in) three files inside **`workspace/my-course/reference/`**. Quill can scaffold empty files or copy stubs; you supply the entries.

1. **`cheatsheet.md`** — list the key commands or actions in your course. At minimum, the command list (start/continue a lesson, check work, get a hint, see progress). Add any repeated steps specific to your subject.
2. **`glossary.md`** — define at least **three** terms your course uses, one short plain-English sentence each. Pick terms a newcomer to *your* topic might not know.
3. **`troubleshooting.md`** — write at least **two** "problem → fix" entries for snags a learner in your course might hit.

Keep them real and specific to your course. When all three have genuine entries, say "I'm ready" (or `/check`).

## Check

To pass, Quill reads all three files in `workspace/my-course/reference/` and confirms each is **non-empty** and **relevant to your course** — real entries, not leftover placeholder text.

**Pass looks like:**
- `cheatsheet.md` lists your actual commands/actions.
- `glossary.md` defines at least three real terms from your course, plainly.
- `troubleshooting.md` gives at least two real problem→fix pairs.

**Common mistakes Quill will gently point out:**
- Leaving the template stubs unfilled (a file that still says "TODO" or "your term here" doesn't pass).
- Generic entries that could belong to any course — Quill will ask you to tie them to *your* subject.
- A glossary term with no definition, or a troubleshooting problem with no fix.

## Challenge

Skim the lessons you've written so far and hunt for any term you used without defining. Add it to your glossary. Then, in your lesson, you can simply point to the glossary instead of re-explaining — exactly the pattern course-builder uses with you. Tell Quill which term you rescued.

## Hints

- Don't overthink length — three glossary terms and two troubleshooting entries are plenty to pass. You can always add more later.
- Stuck on what to put in the cheatsheet? Start by copying the seven-command list from lesson 5.1, then add anything a learner repeats in your subject.
- For troubleshooting, think about the moment a learner might say "wait, it's not working" — what's the most likely cause, and what's the one-line fix? That pair *is* an entry.
