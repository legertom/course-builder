---
id: "6.2"
module: 6
lesson: 2
title: "Put It on GitHub (Optional) — or Just Share the Folder"
estimated_minutes: 10
objectives:
  - "Make your course shareable — either by pushing it to a free GitHub repo or by making a shareable copy of the folder — and know that others must open the course folder itself for commands to work"
prerequisites: ["6.1"]
success_criteria:
  - "The learner's course is shareable — EITHER pushed to a GitHub repo (git remote -v shows an origin) OR the learner has made or located a shareable copy of the workspace/my-course folder — and they know to open the course folder itself so commands work"
badge: null
---

## Learn

Your course is a folder of text files. That's wonderful news for sharing, because a folder can travel any way you like — and none of the options cost a thing.

**Option A — GitHub (free, optional, and shareable).** GitHub is a free website that stores folders of files. Putting your course there does two nice things: it *backs up* your work somewhere safe, and it gives you a link you can hand to other people so they can open your course too. The steps (Quill can run these for you if you're signed in to GitHub) are: turn your course folder into a *repo* — a tracked folder — with `git init`, save a snapshot of everything with a *commit*, create the repo on GitHub, and *push* your snapshot up to it. You don't need to memorize any of that; Quill drives it.

**Option B — a simple copy.** Don't want a GitHub account? You never need one. You can share your course by making a copy of the `workspace/my-course/` folder — zip it up, drop it in a shared drive, hand someone a USB stick. It's just files. This works perfectly.

**The one thing that matters either way:** when someone opens your course, they must open the **course folder *itself*** — the folder that contains `CLAUDE.md` — as their project. Not the folder *above* it. This is the difference between the course working and the course sitting there silently. The slash-command shortcuts live inside the course folder, so Claude only sees them when that exact folder is opened. (Plain English always works, but opening the right folder is what makes the whole thing come alive with a greeting.) If you push to GitHub, that means the *repo root* is the course — so tell people "open the repo folder itself."

This lesson is **optional to advance** — pick whichever sharing path fits you, and don't worry if you'd rather keep your course entirely private for now.

## Practice

Choose **one** path with Quill:

**Path A — Push to GitHub.** If you're signed in to GitHub (or willing to sign in — it's free), ask Quill to help you: initialize the repo, make your first commit, create a new GitHub repo, and push your course up. When it's done, you'll have a link you could share.

**Path B — Make a shareable copy.** If you'd rather stay local, ask Quill to help you make a copy of your `workspace/my-course/` folder that you could hand to someone — for example, zip it into a single file, or note exactly where the folder lives so you could copy it to a drive.

Either way, finish by telling Quill, in your own words, **what someone must open to use your course** (the course folder itself — the one with `CLAUDE.md` in it). Then say you're done (or `/check`).

## Check

To pass, your course must be **shareable one of two ways**, and you must know the golden sharing rule:

- **If you pushed:** Quill runs `git remote -v` and confirms it shows an **origin** — proof your course is on GitHub.
- **If you kept it local:** Quill confirms you've made or located a **shareable copy** of `workspace/my-course/` (a zip, or a clear location you could copy from).
- **Either way:** you can state that a new user must **open the course folder itself** (the one containing `CLAUDE.md`) for the slash commands to work.

**Pass looks like:** either an origin remote exists, or you have a copy you could genuinely hand to someone — plus you've said, in your own words, that people open the course folder itself.

**Common mistakes Quill will gently flag — all easy fixes:**
- **Not signed in to GitHub.** No problem — switch to Path B and share a copy instead. GitHub is never required.
- **Pushing the wrong folder.** If you push the folder *above* your course (or a parent that contains extra clutter), the repo root won't be the course. Quill will help you point the repo at `workspace/my-course/` so the repo root *is* the course.
- **Forgetting the open-the-folder rule.** If you tell people to open a parent folder, their commands won't register. Quill will remind you to say "open the course folder itself."

## Challenge

Write a one-sentence "how to start" note you'd send along with your course — something like *"Open this folder in Claude Code and say 'I'm ready.'"* Keep it so short and clear that someone who's never seen your course could follow it. Share it with Quill.

## Hints

- If you're not sure whether you're signed in to GitHub, just ask Quill to check — and remember Path B (a simple copy) is always available and needs no account.
- After a push, `git remote -v` is the quick proof it worked: it should list an **origin** URL pointing at your new repo.
- The open-the-right-folder rule is the whole reason commands sometimes "don't work" for people — when you share, always say "open the folder that has `CLAUDE.md` inside it."
