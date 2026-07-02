---
id: "4.4"
module: 4
lesson: 4
title: "Escalating Hints & the Optional Challenge"
estimated_minutes: 9
objectives:
  - "Add exactly three escalating hints and an optional Challenge to your first lesson so the tutor can reveal help gradually"
prerequisites: ["4.3"]
success_criteria:
  - "The learner's first lesson has exactly 3 hints that escalate from gentle nudge to nearly-the-answer, plus a Challenge section"
badge: null
---

## Learn

Your first lesson can now teach, ask, and check. Two small sections finish it — and they're the ones learners quietly love.

**Three escalating hints.** When a learner is stuck, you don't want to hand over the answer immediately — that skips the learning. But you also don't want them to give up. The fix is a ladder of hints the tutor reveals **one at a time** (that's what `/hint` does — first ask shows hint 1, next ask shows hint 2, and so on). The convention in this format is **exactly three**, and they must **escalate**:

1. **Hint 1 — the gentlest nudge.** Points at *where* to look or *what to reconsider*, without giving anything away. "Re-read what the Practice asks you to produce."
2. **Hint 2 — more direct.** Names the specific concept or step. "You need a heading called `## Learn` above your explanation."
3. **Hint 3 — nearly the answer.** Almost hands it over, so no one stays stuck. "Add exactly this line at the top: `## Learn`, then write your idea below it."

The magic is in the *gap between rungs*. If all three hints say roughly the same thing, the ladder is broken — a learner who needed more after hint 1 gets no further help. Each hint should give meaningfully more than the last.

**The optional Challenge.** The `## Challenge` section is a harder stretch for learners who finished early and want more. It is **never required to advance** — the tutor offers it, but passing the lesson never depends on it. Even a small reflective prompt works ("Now try it with a second example"). Keep the section present in every lesson, even when it's short.

## Practice

Return to your first lesson and finish its bottom two sections.

1. **Write exactly three hints** under `## Hints`, as three bullet points that **escalate**:
   - Hint 1: a gentle nudge (where to look / what to reconsider).
   - Hint 2: more direct (name the concept or step).
   - Hint 3: nearly the answer.
   Make sure each one clearly gives *more* than the one before it.
2. **Write a `## Challenge`** — one harder extension or a reflective prompt tied to your lesson's idea. Keep it optional and short.

When you have three escalating hints and a Challenge, say "I'm ready" (or `/check`).

## Check

To pass, your first lesson must have **exactly three hints that escalate** and a **Challenge section**. Quill reads the sections (and can run `python3 tools/validate-course.py workspace/my-course`, which checks the hint count) to confirm.

**Pass looks like:** three bullets under `## Hints`, clearly stepping up from nudge → direct → nearly-the-answer, and a `## Challenge` section that offers something optional.

**Common mistakes Quill will gently flag:**
- **Too few or too many hints** — two, or four. The format wants exactly three; the validator will say so.
- **Hints that don't escalate** — three that all restate the same tip. Quill will point out where the ladder flattens and ask you to widen the gaps.
- **No Challenge section**, or a Challenge that's secretly *required*. It must always be optional.

## Challenge

Hand your three hints to Quill and ask it to role-play a stuck learner: does hint 1 leave a little mystery, does hint 2 move things forward, does hint 3 make it nearly impossible to stay stuck? Adjust any rung that's too close to its neighbor.

## Hints

- Draft hint 3 first — write the near-answer — then walk *backward*, removing detail for hint 2 and again for hint 1. It's easier to make a hint vaguer than to make it more specific.
- Test the gaps: if a learner read only hint 1, would they still be stuck? If a learner read hint 3, is it almost impossible to fail? If yes to both, your ladder is well-spaced.
- For the Challenge, the simplest reliable move is "now do it again with a harder or second example." That always fits, and it's genuinely useful.
