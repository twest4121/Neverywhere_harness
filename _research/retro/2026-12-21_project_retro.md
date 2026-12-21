# Neverywhere project retro (2026-12-16 to 12-21)

**All 13 approved by Ty, 2026-12-21:** "Approved all of those proposals, so get working on each one of them." Where each one landed: "## Done" at the end.
Covers the whole project so far: harness setup, style guide, MOGRTs, installs on the work computer, FX lab and camera looks, texture wall, exports, proxies, the two-computer workflow and the Syte artist-notes pass. The MOGRT build itself has its own retro (`2026-12-17_mogrt_retro.md`); it isn't repeated here.
Motion library copy (build-book format): `TW_Motion Library/_directors/technical/retros/2026-12-21_neverywhere-project/RETRO.md`.
Fabi handoff checklist (draft): `2026-12-21_fabi_handoff_checklist.md` in this folder.
Review page (tick proposals there): https://claude.ai/artifact/VmYYL8wkvCeKr3gQN9iBCX (source `review/retro.html`).

> **⚠ Assumptions need your eyes**
> 1. I read this from the threads, git and notes only. I didn't open Premiere, After Effects or the drives, so anything about the current state of the Syte project is as of the last thread that looked.
> 2. I guessed the biggest cost of the week was versions piling up (MOGRTs, openers, nests, "Final Version" labels), not the build work itself. Tell me if it felt different from your side.
> 3. For Fabi I assumed the clean export (no supers) is what Fabi mainly cuts from, and the Premiere project is for pulling other camera angles. If Fabi will cut inside your project, the checklist's media and plugin steps matter much more.

## What it took
- 16 threads in 6 days, across the Mac Studio, the work computer and the cloud.
- Harness set up and proven in a day (interview, layout, wrong-computer flag).
- 44 MOGRT exports; finals: Bug v02, Lower third v13, Song title v06, Full Set v04, opener v03.
- One full show (Syte, 48 min) cut, looked, titled and approved by the artist, with one 9.5 s cut and a 13-frame sync fix.
- 5 threads still waiting on you, 1 pull request (style guide PR 2) open since 12-17, 1 branch (innovation pitches) not merged.

## What went well
- **Backups every time.** Sequence copies, a checkpoint sequence before the leak/leader fill, copied nests for the v3 sync fix. Your original was never touched.
- **Finding causes by testing.** The dark, purple export was traced to Media Encoder by exporting the same 3 minutes straight from Premiere and comparing.
- **The artist-notes pass.** From your message to a saved v3 with the cut, 13 titles and a sync check took about an hour, including the timecode shift after the cut.
- **Remote work in Premiere.** Laying 168 leak and leader pieces over 91 clips by script, with blend modes set and coverage checked.
- **The two-computer flag** caught a wrong-computer ask in a real session.

## What cost us time
1. **Versions piled up instead of replacing each other.** Each install added the new MOGRT beside the old one, so the v10, v11 and v12 lower thirds were all labelled "Final Version". The Syte show still uses the older vertical opener (`..._9x16_v02_alpha`) in the 16:9 frame. Nothing lists "the final for each graphic", so today you're asking for a full cleanup.
2. **Lessons stayed in the thread that learned them.** "Export from Premiere, not Media Encoder" was found on 12-16. On 12-17 another thread suggested using Queue next time, which sends the job to Media Encoder. The rule isn't in WORKFLOW.md or any export checklist.
3. **Copying a sequence doesn't copy its nests.** The leak and leader went into "mobile cam Copy 01" while the full show used "mobile cam". The v3 sync fix needed copied nests ("mobile cam v3 sync", "mobile cam Copy 01 v3 sync"). Nest names don't say which version they belong to.
4. **Nobody timed a full-length export.** All earlier exports were 2 to 3 minute tests. The first full show took about 5 hours, CPU-bound: 90 Sapphire Blur Chroma, 90 Universe AV Club, 590 Track Matte Keys and 468 Lumetri, all still live, plus 4K H.264 phone footage, reading and writing on one USB drive.
5. **The footage rule and the real drive differ.** The hard rule says footage lives on the G-DRIVE. The Syte show lives on the "Working" drive. That matters as soon as someone else opens the project.
6. **I can't hear.** Every cut and sync fix ended with "please play 10:28" or "32:37". Nothing measured the audio across the cut.
7. **Decisions queued up while new work started.** Style guide: text white or light grey, the camera treatment section, PR 2. MOGRTs: plugins allowed or native only (last retro's P8). Photo Rush waits on "go on E1", the Neverywhere Intro AE project is still unsaved, two ink loops still fail, and the proxies thread is open.
8. **The work computer's repos drifted.** About 21 MOGRT files were deleted on disk (cause unknown), the Motion Library checkout has about 278 uncommitted items and was behind GitHub, and the FX Scout branch has an unpushed commit.
9. **Setting up tools we hadn't seen.** Hooking the proxy script to Excalibur took six back-and-forths, because Execute Script only lists scripts in one folder. It's fixed now, but it isn't written down.

## Settled (your words)
- 2026-12-21 Keep only finals: "Use only the final versions of our mogarts and graphics. Clean up all the old versions and delete those from our bank and from our Premiere projects." (being done in the style guide thread)
- 2026-12-21 The Syte edit is the reference: "Update the style guide to reflect how we're treating things and where we finally landed with this edit, as it's the most up-to-date, refined edit."
- 2026-12-21 Fabi gets a clean slate: an export "without the song titles and without the opening Neverywhere title at the very top of the edit, so that he can have a clean slate, no supers to select from." (being done in the Syte thread)
- 2026-12-21 Backups: "Please make a copy of the sequence, and then make all these changes, so if anything's messed up, we have a backup."

## Proposals (tick to approve)
- [x] **P1 One list of finals.** A `MOGRTs/FINALS.json` with the one current file for each graphic and shape (bug, lower third, song title, Full Set, opener; 9x16 and 16x9). The install step installs only those and removes the older installed copy. The style guide, the handoff checklist and the cleanup read the same list. New version = edit one line.
- [x] **P2 A 16:9 opener.** Make opener v03 in 16:9 (or decide the full show uses the 9x16 logo centred) and put it in FINALS. Today the show runs the older vertical v02.
- [x] **P3 Export checklist, in WORKFLOW.md.** Export from Premiere's Export tab, never Send to Media Encoder or Queue. Check the sequence name. After export: file length, frames at every title, and an audio-level check across each cut point (ffmpeg, numbers in the reply). Every thread reads it before an export.
- [x] **P4 Lock and flatten before the long export and before handoff.** When a camera look is locked, render the B cam and mobile cam nests to ProRes once and swap them in, keeping the live nests in a backup sequence. Expected: a much shorter full-show export, and Fabi's Mac doesn't need Universe or Sapphire. UNTESTED: time one full export after flattening.
- [x] **P5 Time one full-length export early.** On every new show, export the whole thing once before the deadline export, so the length of the real export is known.
- [x] **P6 Nests follow their sequence.** Name nests with the sequence version (`Syte_mobilecam_v3`). Before editing a nest, list which sequences use it (a small Premiere script in harness-core, since it's general).
- [x] **P7 Editor handoff check (harness-core, Premiere module).** One script that lists, per sequence: offline media and where it points, drives used, fonts, third-party effects, MOGRTs, LUT files. It writes a one-page report to send with the project. First use: Fabi (see checklist).
- [x] **P8 Artist-notes pass as a skill.** Duplicate the sequence, make the cuts, place titles from the artist's timecode list with the shift after each cut worked out, check sync, grab frames, list the spots for you to play. Store the artist's styled name per show (SYTË) in `_projects/projects.json`.
- [x] **P9 Song title position menu.** The centred song title sometimes lands on a face (mostly the drummer's). Add a menu (Centre, Lower, Upper) the way your own MOGRTs use menus for set choices.
- [x] **P10 Footage drive per show.** Either change the hard rule to "footage on the G-DRIVE or the Working drive, recorded per show in `_projects/projects.json`", or move Syte onto the G-DRIVE. Your call.
- [x] **P11 Settle the open calls before new labs.** One decision card per open call, in this order: text white vs light grey (style guide), camera treatment section, merge PR 2, plugins in MOGRTs (yes or native only), Photo Rush E1, save the Intro project. Then new lab work.
- [x] **P12 Weekly repo check on both computers.** Run `hc-handoff-check` in the harness and the Motion Library on both Macs once a week: unpushed commits, deleted files, open branches. Report only; nothing restored or pushed without your word. First run: find out why ~21 MOGRTs vanished from the work computer folder.
- [x] **P13 Write down tool setups once they work.** Excalibur Execute Script (scripts must sit in `Documents/Knights of the Editing Table/Excalibur/Scripts`; a link to the harness-core file works) goes into the harness-core Premiere module's README.

## Next
- Ticked proposals go into WORKFLOW.md (P3, P5, P10), `_00 Project Files_TW/MOGRTs/FINALS.json` (P1), harness-core's Premiere module (P6, P7, P13) and a new skill (P8). P2 and P9 are MOGRT builds and start with `/mogrt-build`.

## Done (2026-12-21)
Ty also asked that what's general goes into the Motion Library and harness-core, for every project that edits: "a lot of these things may be smart to think about adding to our motion library, as it may be relevant even for our Harness core and all of our other projects".
| # | Where it landed | State |
|---|---|---|
| P1 | `hc-finals` (harness-core) + `_00 Project Files_TW/MOGRTs/FINALS.json` here | tested on made-up files; first real install on the work computer waits |
| P2 | 16:9 opener: an After Effects build on the Mac Studio (`/mogrt-build`) | asked for through the coordinator |
| P3 | harness-core `modules/premiere-pro/README.md` + `hc-export-check`; WORKFLOW.md | script tested on a made-up clip |
| P4 | harness-core Premiere README + WORKFLOW.md | rule written; first flatten on Syte waits for the work computer |
| P5 | harness-core Premiere README + WORKFLOW.md | rule written |
| P6 | `Nest Owners PP.jsx` (harness-core) + WORKFLOW.md | UNTESTED in Premiere |
| P7 | `Handoff Check PP.jsx` (harness-core) + Fabi checklist | UNTESTED in Premiere |
| P8 | `notes-pass` skill (harness-core) + `show_details` in `_projects/projects.json` | written |
| P9 | Song title position menu: After Effects build on the Mac Studio | asked for through the coordinator |
| P10 | CLAUDE.md, NOT_IN_GIT.md, `_projects/projects.json`: drive recorded per show (picked over moving Syte, which would mean copying the whole show) | done |
| P11 | WORKFLOW.md; the open calls sent to the coordinator for cards | rule written. The core's always-loaded rules file is at its 2 KB limit, so the global version waits for Ty |
| P12 | `hc-repo-check` + `templates/scheduled-tasks/weekly-repo-check.md` (harness-core) | tested on made-up repos; the task needs setting up on each Mac |
| P13 | harness-core Premiere README (Excalibur) | done |
