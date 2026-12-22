# Neverywhere workflow: two computers (Ty, 2026-12-16)

## Top question for every playbook step
**"Should this be a Mac Studio job, or should we do this on the work computer?"**
Ty: "When we're getting ready to do certain steps, we should be baking in our playbooks for this project to have a top question." Every playbook, skill or checklist in this harness opens with it. Answer it from the table below; if a step fits neither row, ask Ty.

## Who does what
| Mac Studio (home; user `tyw`) | Work computer (user `twest`) |
|---|---|
| Build templates and repeated graphics in After Effects: title cards, lower thirds, end cards, "neverywhere presents", "Full Set, Out Now" | Final editing in Premiere |
| Turn them into MOGRTs and graphics for Premiere | Colour in DaVinci Resolve (Resolve is only on the work computer; its project files live there) |
| Style guide, planning, Post Haste template | Final exports |

Ty: "building templates and all here from After Effects. Then we set up all of that stuff, all the repeated graphics and title card moments, and make them into templates that I can use as mogarts and graphics in Premiere Pro… then I will do all the final editing and coloring on my work computer."

Git carries the harness between them (`/send-to-other-mac` in harness-core). Footage stays on the G-DRIVE.

## The wrong-computer flag
- At session start, Claude is told which computer it is on (`_tools/which_machine.py hook-start`).
- On every message, if it names the other computer's job (for example "grade" on the Mac Studio, or "make a template" on the work computer), Claude gets a ⚠ WRONG COMPUTER? flag and asks the top question before doing anything. It flags, it never blocks.
- Check by hand: `python3 _tools/which_machine.py check "<job>"` (exit 2 = wrong computer).
- The machines and job words are in `_machine/machines.json`; add a word there when a job slips past.
- Cloud threads are on neither Mac: they ask the top question and run app work through Remote Control on the right Mac.

Proven 2026-12-16: 5 hand tests on the Mac Studio; on the work computer a real Claude session flagged "build the lower third mogrt" (Ty: "great that worked."). Still to see: the start message in a real Mac Studio session.

## Edit and export (from the 2026-12-21 retro; Ty approved all 13 proposals)
Work computer jobs. General rules and scripts live in harness-core's Premiere module (`modules/premiere-pro/README.md`); this is what Neverywhere adds.
- **Finals (P1).** `_00 Project Files_TW/MOGRTs/FINALS.json` lists the one current file per graphic and shape. A new version: `hc-finals set <file>`, then on the work computer `hc-finals install --remove-old` (only one "Final Version" of each graphic in Premiere). The style guide and handoffs name only what FINALS lists.
- **Export (P3).** Premiere's Export tab only; never Send to Media Encoder or Queue (Media Encoder turns the Universe/Sapphire nests dark and purple). Then `hc-export-check <file> --expect <length> --cuts <cuts> --frames <titles> --sheet <jpg>`, and list the spots Ty should play.
- **Time a full export early (P5).** Each new show: one full-length export well before the deadline one. Syte's 48 min took about 5 hours.
- **Lock and flatten (P4).** Once the B cam and mobile cam looks are locked, render those nests to ProRes 422 HQ and swap them in; keep the live nests in "<sequence> - live looks". Do it before the long export and before a handoff.
- **Nests (P6).** Run `Nest Owners PP.jsx` before editing a nest. A nest that changes for one sequence version gets copied and named for it (`Syte_mobilecam_v3`).
- **Notes rounds (P8).** Artist or crew notes on a cut: the `notes-pass` skill (copy, cut, titles with the shift maths, sync, frames). The artist's styled name lives in `_projects/projects.json` `show_details`.
- **Handoff (P7).** Before a project goes to Fabi, Tia or another editor: `Handoff Check PP.jsx` on the sequences being sent, then the checklist `_research/retro/2026-12-21_fabi_handoff_checklist.md`.
- **Drives (P10).** Each show's footage drive is recorded in `_projects/projects.json` `show_details`. Syte is on the Working drive.
- **Open calls first (P11).** Before starting a new lab or experiment, list the open decisions waiting on Ty and put them to him (through the coordinator); new labs start after.

## Final export and delivery (from the 2026-12-22 SYTE v3 retro; Ty approved P14–P19; applies to every Premiere and After Effects export)
- **Review every cut (P14).** After any export, check every cut, not a sample: grab the frame on each side of each cut and flag any frame from a camera or layer that shouldn't show there (a 1-frame gap lets a lower track flash through). Check that every graphic (logo bug, titles, lower thirds) runs its full intended length, to the last frame of the show.
- **Never block on a long render (P15).** Post status before starting any export or render longer than a couple of minutes, run it in the background, and keep answering messages while it runs. Give the owner the file path and a time estimate.
- **Track visibility before every export (P16).** Read the hide and mute state of every track in the sequence being exported. Hiding tracks in one sequence copy (for a clean version) can leak into the main one. Test-render one frame of a title before the full export.
- **Patch, don't re-render (P17).** For small fixes after a long export: render only the changed seconds from the fixed timeline, swap them into the earlier export by frame number (ffmpeg overlay, enabled only on the changed frames), then confirm the frame count, the audio length and a per-frame comparison against the earlier export. SYTE: 25 min instead of an overnight re-export.
- **Loudness at -14 LUFS / -1 dBTP (P18).** Set the mix to about -14 LUFS integrated, true peak no higher than -1 dB, in the timeline (Premiere: clip or track gain on the mix; AE: the comp's audio levels) so the export comes out right. If an export is already made, fix only its audio: two-pass ffmpeg loudnorm (linear) with the video stream copied.
- **One FINAL, the rest archived (P19).** When a final is made, move every superseded export into `_Output/Finals/_superseded/` so only one candidate is left to upload, and name it `<show>_FINAL.mp4`. Say the full path when handing it over.
