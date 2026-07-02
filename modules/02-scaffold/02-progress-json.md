---
id: "2.2"
module: 2
lesson: 2
title: "Your state file: name it and start it fresh"
estimated_minutes: 8
objectives:
  - "Edit workspace/my-course/progress.json so it carries your course's name and starts a learner at the very beginning."
prerequisites: ["2.1"]
success_criteria:
  - "workspace/my-course/progress.json is valid JSON with course set to the learner's course name, status \"not_started\", and current {module:1,lesson:1}."
badge: null
---

## Learn

Every course in this format needs a way to remember where a learner is. Yours does that with a single small file: **progress.json**. It is the entire "database" of your course — no server, no app, just one text file. When someone opens your course, the tutor reads this file to know what to do next; when they finish a lesson, the tutor writes to it.

A quick word on the name: **JSON** is just a tidy way of writing down a list of facts so a computer can read them. It uses labels and values inside curly braces, like a form that's been filled in. Here is the shape yours starts with:

```json
{
  "course": "My Course",
  "status": "not_started",
  "current": { "module": 1, "lesson": 1 },
  "completed": [],
  "badges": [],
  "history": [],
  "settings": {}
}
```

What each part means, in plain English:
- **course** — the name of your course (the one thing you'll change today).
- **status** — where the learner is overall. It ships as **"not_started"** so anyone opening a fresh copy begins at the beginning.
- **current** — a pointer to the exact lesson they're on. It ships pointing at **module 1, lesson 1**.
- **completed / badges / history** — empty lists for now; the tutor fills these in as the learner progresses.
- **settings** — small preferences; you can ignore it for today.

One friendly fact worth remembering (and later, worth telling your own learners): **deleting progress.json restarts the course.** Because all the "where am I" memory lives in this one file, removing it wipes the slate clean. That's the whole restart mechanism — no menus, no reset button.

Today you only need to do one real thing: **put your course's name in.** We'll also double-check that status and current are set to start fresh.

## Practice

Open **workspace/my-course/progress.json** (I can open and edit it for you) and make three small checks:

1. Set **"course"** to your course's actual name — the one you scoped back in lesson 1.3. For example, `"course": "Sourdough for Absolute Beginners"`.
2. Confirm **"status"** is `"not_started"`.
3. Confirm **"current"** is `{ "module": 1, "lesson": 1 }`.

Tell me your course's name and I'll make the edit, or edit it yourself and I'll check it. The other fields (completed, badges, history, settings) should stay as they are.

## Check

To pass, I will read **workspace/my-course/progress.json** and verify:

- It is **valid JSON** — the computer can actually read it (no missing commas, no extra commas, quotes and braces all matched).
- **"course"** holds your course's name, not the placeholder `"My Course"`.
- **"status"** is exactly `"not_started"`.
- **"current"** is `{ "module": 1, "lesson": 1 }`.

**Pass looks like:** all four true at once — the file parses cleanly and carries your course's name, ready to start a learner at lesson 1.

**Common mistakes I'll catch and help fix:**
- **A trailing comma** — an extra comma after the last item in a list or object. JSON is fussy about this and it's the most common reason a file "won't read." I'll spot it and remove it.
- **Forgot to rename** — the name is still `"My Course"`. I'll remind you and pop your real title in.
- Accidentally changing `not_started` or the `current` pointer. I'll set them back so your course starts fresh.

## Challenge

Peek at the other fields and imagine the file *after* a learner finishes lesson 1.1: **completed** would list `"1.1"`, **current** would advance to the next lesson, and **history** might note the date. You don't need to change anything — just picturing how this one file evolves will make Module 3, where you tell the tutor to write to it, click into place.

## Hints

- You're changing just one value today — the **"course"** name. Everything else should stay as the template shipped it.
- If the file "won't read," suspect a **comma**: JSON allows commas *between* items but never *after the last one* in a list or object.
- The finished file has `"course"` set to your title, `"status": "not_started"`, and `"current": { "module": 1, "lesson": 1 }` — I can open it and make exactly those edits for you.
