---
name: mogrt-build
description: Build, change or re-export a Neverywhere MOGRT (bug, lower third, song title, Full Set, end card, any Essential Graphics template) with the self-improving review loop - start from the motion library's build book, lock the look, build, run the export gate, review over footage, log every note as a lesson, and fold the lessons back into the build book. Use on any MOGRT, "mogart", Essential Graphics or lower-third / title template ask, before the first After Effects edit of it.
---

# MOGRT build with a review-and-revise loop

Ty, 2026-12-17: "I want our MOGRT and our build book to also have a self-improving review, like a review-and-revise loop in it, so it's always learning from all the work we're doing. Anytime we're doing a MOGRT build, it'll be learning and self-improving itself, just as we do with these retros."
Why: the first Neverywhere MOGRT build (2026-12-16/17) took 44 exports and never read the motion library's build book, which already had the intake and the pitfalls. Retro: `_research/retro/2026-12-17_mogrt_retro.md`.

ML = `~/Documents/ty_claude_workspace/TW_Motion Library` (the shared build book lives there; it is Ty's, read it and add to it, never reorganise it).

## The loop (every MOGRT build, every round)

### 1. Start from the build book (once per build)
- `cd "$ML" && python3 _directors/technical/build_book/prebuild.py match "<what we're building>" --write` → a brief in `ML/_directors/technical/build_book/briefs/`. Read the brief, then family **F1** (and F8 for lower thirds / name cards) in `ML/_directors/technical/build_book/FAMILIES.md`: Best approach, Pitfalls, Ask Ty up front. Retros it lists: read § 3 and § 4 only.
- Skip only for a small tweak to an exported MOGRT (one value): say "small tweak, no brief" in one line, but still run steps 4-6.

### 2. One batched intake
Ask Ty once (defaults shown): Is the look locked (show one sheet over real footage at 100%)? Which variants (9x16/16x9, one-line/two-line)? What changes length? Which controls, against **Ty's pattern** (F1 Best approach 10): 3-6 plain-named controls, Text first, optional-line on/off, colours, **Position and Scale from the middle** (Ty, 2026-12-17), a Notes field last; variants as separate templates, menus for set choices.
No rig until Ty says the look is locked.

### 3. Build
- Only `NW_*` comps in folders 01-06 of the home project are MOGRT sources; tests go in `_tests`. One look source copied to every comp; after a look change, list every MOGRT comp and say which got it.
- AE safety: `harness-ae:ae-preflight` first.

### 4. Export gate (every export, automatic)
- Render one mid frame of each comp with `ae_render_frame` (`colorManaged: "off"`), then
  `python3 _tools/mogrt_gate.py <each .mogrt> --frame <each.mogrt>=<frame.png>`.
- A FAIL stops the push. WARNs go in the reply to Ty in one line.

### 5. Review over footage
- Every look or layout call is a tagged sheet (`hc-tag-sheet`) of the graphic over real footage at 100% size, plus one full-speed clip when motion changed. Never black crops for look calls.
- Long name, accents (`Beyoncé Ñoño Ångström`), and empty first/last frames on every text MOGRT.

### 6. Log the lesson (every round, in the same turn as Ty's note)
- `_00 Project Files_TW/MOGRT_BUILD_LOG.md`: the version, Ty's words, what changed, the gate result.
- If the note was something the book should have caught (a pitfall, a missing question, a check), add one line to the brief's `## Build log` in ML, and, if a script could catch it next time, a new check in `_tools/mogrt_gate.py`.

### 7. Learn (when Ty approves a MOGRT, or at the end of a build session)
- Write or update the retro (`_research/retro/<date>_mogrt_retro.md`; ML's format: `ML/_directors/technical/retros/`).
- In ML `FAMILIES.md` F1: Ty's quoted decisions go straight in (his words + date); every other new line goes in as "proposed, not adopted" for Ty's tick. Never delete a line; strike it through with the date.
- Show Ty the proposed lines in one list. Adopt only what he ticks.
- Commit in each repo with `hc-commit-mine`; push only when Ty says.

## Rules
- Ty's own MOGRTs are the reference for controls; never copy Spotify toolkit files into this repo (patterns only).
- Every rule here that Ty changes is written with his words and the date.
