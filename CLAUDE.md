# Neverywhere Harness

**What this project is for:** showcasing up-and-coming bands and artists in New York City lofts (R1.1), for music fans and music heads in NYC, NYC first and beyond later (R1.2). Run by Ty with Fabi, Tia and friends; shot at a non-residential studio in Brooklyn (R1.2). The bar is the Telescreens and Coulou edits (R1.3).

Table of contents only: each rule lives in one place. New rules follow the rule ladder in the house rules.

| Topic | Where it lives |
|---|---|
| TW's working style, house rules, folder layout, standing rules | harness-core plugin (`style/` and `lead-kit/HOW_WE_WORK.md`; load every session) |
| Schedules, spend rules, playbooks | harness-core `lead-kit/` (start at its `README.md`) |
| Commands (`hc-*`) | the `harness-core:tools` skill |
| After Effects safety, `/ae-preflight` | harness-ae module (on: `apps` has after-effects) |
| This project's settings (owner, apps, folder names) | `.claude/harness.json` |
| Which computer does which job, the playbook's top question, the wrong-computer flag | `WORKFLOW.md`, `_machine/machines.json`, `_tools/which_machine.py` (hooks in `.claude/settings.json`) |
| Look, type, formats, graphics kit | `STYLE_GUIDE.md` (draft 1, page linked inside); `LOOK.md` is the short version |
| Shows, allowed material, AI rule | `_projects/projects.json` |
| Interview answers (read these, don't ask again) | `_research/INTERVIEW_ANSWERS.json` |
| Pages, directors, references, schedules (proposed) | `_research/SETUP_PROPOSALS.md` |
| What stays out of git | `NOT_IN_GIT.md` |
| Current finals of every shared graphic (install, style guide, handoff read it) | `_00 Project Files_TW/MOGRTs/FINALS.json` (`hc-finals`) |
| Exports, editor handoff, notes rounds, nests, open calls | `WORKFLOW.md` (Edit and export section) |
| MOGRT builds (review-and-revise loop, export gate, build book) | `.claude/skills/mogrt-build` skill, `_tools/mogrt_gate.py` |

## Hard rules (this project only; Ty approved 2026-12-16)
- Never email, DM or post anything (Neverywhere Instagram, YouTube, messages to artists and venues) unless Ty says so for that case (R10.1).
- Footage, audio and app project files stay on the show's drive and out of git: the G-DRIVE (`/Volumes/G-DRIVE PROJECT/Personal Projects/Neverywhere Series`) or the Working drive (`/Volumes/Working/Personal Projects/Neverywhere Series`), recorded per show in `_projects/projects.json` `show_details` (drive per show: retro P10, Ty approved 2026-12-21); the repo holds code, notes, rules and small templates (R3.3, R2.2).
- One After Effects and one Premiere project per show, made with the Post Haste template `Neverywhere_PP_AE`; sequences split by output (R5.1).
- Ask Ty before any paid AI run; no budget is set (R9.2).
- Shareable parts work on a teammate's Mac (R5.4).
