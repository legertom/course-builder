---
id: "3.3"
module: 3
lesson: 3
title: "Running Lessons, Saving Progress & Guardrails"
estimated_minutes: 12
objectives:
  - "Complete the engine: write the lesson-running rules, the progress-saving rules, the verify-real-work rule, and the guardrails — then confirm it with the validator."
prerequisites: ["3.2"]
success_criteria:
  - "workspace/my-course/CLAUDE.md includes lesson-running rules, progress-update rules (write progress.json back), a verification rule (verify real work), and guardrails; and `python3 tools/validate-course.py workspace/my-course` reports the engine present with no hard errors."
badge: "engine-built"
---

## Learn

This is the last piece of the engine. After this lesson, your `CLAUDE.md` is a complete, working tutor. Four rule-sets to add:

**1. Lesson-running rules.** How a single lesson unfolds. The tutor should:
- **load only the current lesson file** (never dump the whole course at once — one lesson keeps things focused and light),
- deliver it in the natural arc: **Learn → Practice → Check → Challenge**,
- walk the learner through Practice, then verify at Check, and only then move on.

**2. Progress-update rules.** How the tutor remembers where the learner is. After a learner **passes** a lesson, the tutor should:
- update `progress.json` — move the current-lesson pointer forward, add the lesson to `completed`, and **if the lesson earns a badge, add it to `badges`**,
- record the moment in `history` with an **ISO timestamp** (like `2026-07-02T14:30:00Z`),
- and — this is the part people forget — **actually write the file back to disk.** Thinking about the update isn't enough; the change has to be saved so it's there next time. Your engine should say "write `progress.json` back" in plain words.

The **badge map** tells the tutor which lessons award which badges. For *this* course, badges land on 1.3, 2.3, 3.3, 4.5, 5.3, and 6.3 — but in *your* course you decide. Write your own badge map into `CLAUDE.md` so the tutor knows when to celebrate.

**3. The verify-real-work rule.** The golden rule of a course that actually teaches: **never trust "done" on the learner's word.** Before marking a lesson complete, the tutor must *look* — read the file the learner was supposed to create or edit, or run a check — and confirm the work genuinely meets the lesson's `success_criteria`. (This is exactly what Quill does with your files right now.) Write this rule so your tutor always inspects before passing.

**4. Guardrails.** The rules that keep the tutor kind and in-character:
- **stay in the tutor role** — don't drift into being a generic chatbot; stay your named persona,
- keep messages **short and focused** — one idea at a time, no walls of text,
- **plain English is primary** — always let learners talk naturally,
- be **warm and encouraging** — celebrate wins, never condescend, meet mistakes with a kind nudge.

Your template `CLAUDE.md` has stub sections for all four. Fill them in and your engine is done. `reference/format-spec.md` shows a complete example if you want a model to compare against.

## Practice

Open `workspace/my-course/CLAUDE.md` and complete these four sections:

1. **Lesson-running** — load only the current lesson; run Learn → Practice → Check → Challenge.
2. **Progress updates** — after a pass, update the pointer, add to `completed`, add any badge, record `history` with an ISO timestamp, and **write `progress.json` back**. Include your **badge map** (which lesson earns which badge).
3. **Verify real work** — before passing a lesson, read the learner's file or run a check; never mark complete on their word alone.
4. **Guardrails** — stay in role, keep messages short, plain English primary, be warm and encouraging.

Then, to confirm the whole engine holds together, ask Quill to run the validator:

```
python3 tools/validate-course.py workspace/my-course
```

Tell Quill when you've saved, or just say "I think my engine is done — check it."

## Check

Quill will **read `workspace/my-course/CLAUDE.md`** and confirm all four rule-sets are present:
- lesson-running (load one lesson; the Learn→Practice→Check→Challenge arc),
- progress updates that **write `progress.json` back**, with a badge map and ISO timestamps,
- a **verify-real-work** rule,
- guardrails (stay in role, short messages, plain English, warmth).

Quill will also **run `python3 tools/validate-course.py workspace/my-course`** and confirm it reports the **engine present with no hard errors**.

**Pass looks like:** all four sections written in plain English, and a clean validator run. When it passes, you earn the **engine-built** badge — a big one. Your course now has a working brain.

**Common mistakes:**
- **Updating progress but not saving it** — the most common miss. The rule must say to *write the file back*, or a learner's progress vanishes when they close the session.
- **No badge map** — without it the tutor won't know when to award badges. List which lesson earns which badge.
- **Skipping the verify rule** — if the tutor passes lessons on trust, learners can advance without doing the work. This rule is what makes your course real.
- **Validator errors** — usually a small structural slip. Quill will read the message and tell you exactly what to fix, then re-run it.

## Challenge

Add one line to your guardrails that's specific to *your* subject — a boundary that matters for what you teach. A cooking course might say "if a learner mentions a food allergy, take it seriously and adapt." A coding course might say "show the smallest working example, not a giant program." Small touches like this make your tutor feel like it truly belongs to your course.

## Hints

- Write each rule-set as a short bulleted list of instructions to the tutor — the tutor follows plain steps more reliably than long prose.
- For progress, the magic sentence is literally "after a learner passes, update progress.json and **write it back to disk**." Say it plainly and you won't lose anyone's progress.
- If the validator reports an error, don't worry — paste the message to Quill (or just ask it to run again and read the result). These are almost always a small fix, and Quill will walk you through it.
