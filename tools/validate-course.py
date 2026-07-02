#!/usr/bin/env python3
"""
validate-course.py — a friendly structure checker for a Claude-Code-as-tutor course.

Usage:
    python3 tools/validate-course.py [path-to-course-folder]

Defaults to the current folder. Prints a report of what's solid, what to watch,
and what's broken, then exits 0 if there are no hard errors (warnings are fine),
or 1 if something structural is broken.

Pure standard library — no installs needed. It parses the small slice of YAML
frontmatter these courses use (scalars, inline arrays like ["1.1"], and simple
block lists), so you don't need PyYAML.
"""

import json
import os
import re
import sys

REQUIRED_FRONTMATTER = [
    "id", "module", "lesson", "title", "estimated_minutes",
    "objectives", "prerequisites", "success_criteria", "badge",
]
SECTION_NAMES = ["Learn", "Practice", "Check", "Challenge", "Hints"]
COMMANDS = ["course", "lesson", "skip", "progress", "hint", "check", "exit"]

# --- code-stripping so teaching examples don't trip the checks -----------------
def strip_fenced(text):
    """Remove ```fenced code blocks``` so example headings/placeholders inside
    them aren't mistaken for the real thing."""
    return re.sub(r"```.*?```", "", text, flags=re.S)


def strip_code(text):
    """Remove fenced blocks AND `inline code`."""
    return re.sub(r"`[^`\n]*`", "", strip_fenced(text))


# A real fill-in placeholder is either a multi-word ALL-CAPS token like
# <YOUR TUTOR NAME> / <BADGE MAP>, or contains a giveaway word (YOUR/FILL/TODO/
# PLACEHOLDER), e.g. <FILL-IN>, <your-course-name>. It deliberately does NOT
# match format annotations like <ISO-8601>, <M.L>, or <username>, and (because we
# strip code first) it ignores placeholders shown as `code examples`.
_PH_SPACE = re.compile(r"<[A-Z0-9][A-Z0-9 _/'.-]*\s[A-Z0-9 _/'.-]*>")
_PH_WORD = re.compile(r"<[^>\n]{0,50}?(?:YOUR|FILL[- ]?IN|TODO|PLACEHOLDER)[^>\n]{0,50}?>", re.I)


def has_placeholder(text):
    t = strip_code(text)
    return bool(_PH_SPACE.search(t) or _PH_WORD.search(t))


def section_heading_pos(body, name):
    """Position of a real section heading line (e.g. a line that starts with
    '## Hints'), searching only outside fenced code. Returns -1 if absent."""
    m = re.search(rf"(?m)^\s*##\s*{name}\b", strip_fenced(body))
    return m.start() if m else -1


errors = []    # hard problems: the course won't run right
warnings = []  # worth fixing, but not fatal
oks = []       # things that look good


def err(msg):
    errors.append(msg)


def warn(msg):
    warnings.append(msg)


def ok(msg):
    oks.append(msg)


def strip_comment(value):
    """Drop a trailing ' # comment' that's not inside quotes."""
    in_s = in_d = False
    for i, ch in enumerate(value):
        if ch == "'" and not in_d:
            in_s = not in_s
        elif ch == '"' and not in_s:
            in_d = not in_d
        elif ch == "#" and not in_s and not in_d and i > 0 and value[i - 1] == " ":
            return value[:i].rstrip()
    return value.rstrip()


def unquote(v):
    v = v.strip()
    if len(v) >= 2 and v[0] in "\"'" and v[-1] == v[0]:
        return v[1:-1]
    return v


def parse_frontmatter(text):
    """Return (frontmatter_dict_or_None, body). Handles scalars, inline arrays,
    and block lists — enough for these courses."""
    m = re.match(r"^---\n(.*?)\n---\n?(.*)$", text, re.S)
    if not m:
        return None, text
    raw, body = m.group(1), m.group(2)
    fm = {}
    lines = raw.split("\n")
    i = 0
    while i < len(lines):
        line = lines[i]
        if not line.strip() or line.lstrip().startswith("#"):
            i += 1
            continue
        km = re.match(r"^([A-Za-z_][\w-]*):\s*(.*)$", line)
        if not km:
            i += 1
            continue
        key, val = km.group(1), strip_comment(km.group(2))
        if val == "":
            items = []
            j = i + 1
            while j < len(lines) and re.match(r"^\s+-\s+", lines[j]):
                items.append(unquote(strip_comment(re.sub(r"^\s+-\s+", "", lines[j]))))
                j += 1
            fm[key] = items
            i = j
            continue
        if val.startswith("[") and val.endswith("]"):
            inner = val[1:-1].strip()
            fm[key] = [unquote(x) for x in re.split(r",\s*", inner)] if inner else []
        else:
            fm[key] = unquote(val)
        i += 1
    return fm, body


def count_hints(body):
    start = section_heading_pos(body, "Hints")
    if start == -1:
        return 0
    clean = strip_fenced(body)
    start = re.search(r"(?m)^\s*##\s*Hints\b", clean).end()
    tail = re.split(r"\n\s*##\s", clean[start:])[0]
    return len([ln for ln in tail.split("\n") if re.match(r"^\s*-\s+\S", ln)])


def check_lesson(path, rel):
    text = open(path, encoding="utf-8").read()
    fm, body = parse_frontmatter(text)
    if fm is None:
        err(f"{rel}: no YAML frontmatter (must start with a --- block)")
        return
    missing = [k for k in REQUIRED_FRONTMATTER if k not in fm]
    if missing:
        err(f"{rel}: frontmatter missing field(s): {', '.join(missing)}")
    positions = {}
    for name in SECTION_NAMES:
        pos = section_heading_pos(body, name)
        if pos == -1:
            err(f"{rel}: missing section ## {name}")
        else:
            positions[name] = pos
    present = [positions[n] for n in SECTION_NAMES if n in positions]
    if len(present) == len(SECTION_NAMES) and present != sorted(present):
        warn(f"{rel}: sections are out of the usual order (Learn→Practice→Check→Challenge→Hints)")
    hints = count_hints(body)
    if hints != 3:
        warn(f"{rel}: found {hints} hint(s) under ## Hints (the format expects exactly 3, escalating)")
    if "prerequisites" in fm and not isinstance(fm["prerequisites"], list):
        warn(f"{rel}: 'prerequisites' should be a list, e.g. [\"1.1\"] or []")
    if "estimated_minutes" in fm:
        try:
            int(str(fm["estimated_minutes"]))
        except ValueError:
            warn(f"{rel}: 'estimated_minutes' should be a number")
    if has_placeholder(text):
        warn(f"{rel}: still contains a <PLACEHOLDER> — fill it in with your own content")


def main():
    root = sys.argv[1] if len(sys.argv) > 1 else "."
    root = os.path.abspath(root)
    if not os.path.isdir(root):
        print(f"❌ Not a folder: {root}")
        print("   Usage: python3 tools/validate-course.py <path-to-your-course-folder>")
        return 1

    print(f"🔎 Checking course at: {root}\n")

    # --- CLAUDE.md (the engine) ---
    claude = os.path.join(root, "CLAUDE.md")
    if not os.path.isfile(claude):
        err("CLAUDE.md is missing — this is the engine that turns Claude into your tutor.")
    else:
        ctext = open(claude, encoding="utf-8").read()
        if len(ctext.strip()) < 200:
            warn("CLAUDE.md looks very short — it should define your tutor's persona, startup, and rules.")
        else:
            ok("CLAUDE.md (the engine) is present.")
        if has_placeholder(ctext):
            warn("CLAUDE.md still contains <PLACEHOLDER> text — replace it with your course's details.")

    # --- progress.json (the state file) ---
    pj = os.path.join(root, "progress.json")
    if not os.path.isfile(pj):
        err("progress.json is missing — it stores where the learner is.")
    else:
        try:
            data = json.load(open(pj, encoding="utf-8"))
            for k in ["status", "current", "completed", "badges", "history", "settings"]:
                if k not in data:
                    warn(f"progress.json is missing the '{k}' field.")
            if data.get("status") not in ("not_started", "in_progress", "completed"):
                warn("progress.json 'status' should be not_started / in_progress / completed.")
            if data.get("status") == "not_started":
                ok("progress.json is valid and ships as 'not_started'.")
            else:
                ok("progress.json is valid JSON.")
        except json.JSONDecodeError as e:
            err(f"progress.json is not valid JSON ({e}). A stray comma is the usual cause.")

    # --- .claude/commands/ ---
    cmd_dir = os.path.join(root, ".claude", "commands")
    if not os.path.isdir(cmd_dir):
        warn(".claude/commands/ is missing — slash commands won't be registered (plain English still works).")
    else:
        missing = [c for c in COMMANDS if not os.path.isfile(os.path.join(cmd_dir, f"{c}.md"))]
        if missing:
            warn(f".claude/commands/ is missing: {', '.join(m + '.md' for m in missing)}")
        else:
            ok("All 7 slash-command files are present.")

    # --- modules / lessons ---
    mod_root = os.path.join(root, "modules")
    if not os.path.isdir(mod_root):
        err("modules/ folder is missing — this holds your curriculum.")
    else:
        module_dirs = sorted(
            d for d in os.listdir(mod_root)
            if os.path.isdir(os.path.join(mod_root, d)) and not d.startswith(".")
        )
        if not module_dirs:
            err("modules/ has no module folders yet — add at least one (e.g. 01-getting-started/).")
        lesson_total = 0
        for md in module_dirs:
            mpath = os.path.join(mod_root, md)
            if not os.path.isfile(os.path.join(mpath, "_module.md")):
                warn(f"modules/{md}/ has no _module.md (module intro).")
            lessons = sorted(
                f for f in os.listdir(mpath)
                if f.endswith(".md") and not f.startswith("_")
            )
            if not lessons:
                warn(f"modules/{md}/ has no lesson files yet.")
            for lf in lessons:
                lesson_total += 1
                check_lesson(os.path.join(mpath, lf), f"modules/{md}/{lf}")
        if lesson_total:
            ok(f"Found {lesson_total} lesson file(s) across {len(module_dirs)} module folder(s).")

    # --- README + reference (nice-to-have) ---
    if not os.path.isfile(os.path.join(root, "README.md")):
        warn("README.md is missing — a human quick-start helps people open your course.")
    if not os.path.isdir(os.path.join(root, "reference")):
        warn("reference/ folder is missing — a cheatsheet/glossary/troubleshooting helps learners.")

    # --- report ---
    for m in oks:
        print(f"  ✅ {m}")
    for m in warnings:
        print(f"  ⚠️  {m}")
    for m in errors:
        print(f"  ❌ {m}")

    print()
    if errors:
        print(f"❌ {len(errors)} hard error(s), {len(warnings)} warning(s). "
              f"Fix the ❌ items and run me again — you've got this.")
        return 1
    if warnings:
        print(f"✅ No hard errors! {len(warnings)} gentle warning(s) to tidy up when you're ready. "
              f"Your course will run.")
        return 0
    print("🎉 All checks passed — your course is structurally solid and ready to share!")
    return 0


if __name__ == "__main__":
    sys.exit(main())
