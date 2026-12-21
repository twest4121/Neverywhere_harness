# MOGRT build retro (2026-12-16 to 12-17)

Proposals only. Nothing changes in the workflow until Ty ticks a line.

> **⚠ Assumptions need your eyes**
> 1. I guessed the Universe VHS look is now the house texture for every MOGRT, which overrides the "native effects only, works on any Mac" rule from v04. Decide: plugins allowed in MOGRTs (and every Mac installs Universe), or native only.
> 2. I guessed most of the extra rounds came from the look changing direction, not from bugs. Tell me if the rounds felt different from your side.

## What it took
- Lower third v02 to v13 (12 exports), song title v01 to v06, Full Set v01 to v04, bug v01 to v02: 44 MOGRT files in two days.
- Rounds by cause, lower third:
  - **Look changes (7):** v04 texture menu (Clean, T1, T2) → v06 T1 softer → v08 logo scan look → v09 clean grey, no noise → v10 house grain + wiggle → v11 calmer → v13 your VHS layer.
  - **Layout and controls (3):** v05 right edge + default names, v07 equal gap, v12 smaller role.
  - **Bugs (2):** v04 blank text in Premiere, v06 accent marks left after the exit.
- Song title and Full Set mostly followed the lower third, one round behind each time.

## What went well
- Measuring sizes and positions from the finished Telescreens and Coulou edits gave right first sizes (the bug was approved first try).
- The test checks caught real problems before you did: long names, accents, exit leftovers, empty first and last frames.
- One home project with a folder per graphic, and all exports in one MOGRTs folder.

## What cost us time
1. **The look wasn't locked before rigging.** Every look change had to be redone in five comps and re-exported. The texture went native → logo scan → clean → grain → calmer → plugin VHS.
2. **I judged strength on black crops, you judged on footage at full size.** I turned the colour fringe up so I could see it in a still (v10), and on real footage it read too glitchy (v11).
3. **Five comps drifted apart.** Each change was copied comp by comp. The Full Set had no texture layers, the 16x9 lower third had no VHS layer, and the song titles were a round behind.
4. **Too many test comps next to the real ones.** `_lt_v1-7`, `_ltpv_*`, `_lt_h*`, `Pre-comp 1`: you were tuning in a test comp while I was exporting from `NW_L3_9x16`, so your changes had to be carried over by hand, and today it wasn't clear which comp was the MOGRT.
5. **No transparency check on export.** L3 9x16 v12 went out fully opaque (the VHS effect fills the frame) and was pushed. Nothing checked it.
6. **Testing in Premiere only happens on the work computer**, after export, commit, push, pull and install. Each round trip is slow, and the version number climbs each time.
7. **Small blocks weren't signed off before composing.** Texture was tested on its own (T1, T2), but type size, gap and role size kept changing after the texture was added on top.

## Settled
- 2026-12-17 Every Neverywhere MOGRT keeps a Position and a Scale control, both working from the middle of the graphic. Ty: "I do like keeping a position and a scale control that's centered in the middle, centered on our asset, so I can just scale it up and move it from the middle anchor."
  - Today: the song titles already do this. The lower third's Position works from the right edge of the name, Full Set has Scale but no Position, and the bug has a Position menu (Top right / Coulou spot) and a Size slider.

## Proposals (tick to approve)
- [ ] **P1 Lock the look on one still first.** Before any MOGRT rig, agree the look on one tagged sheet over real footage at full size (name, role, song, Full Set side by side). Rig only after you say it's locked.
- [ ] **P2 One look source, synced by script.** Keep the look layers in one "NW_LOOK master" comp. A `sync look` step copies them into every MOGRT comp and reports any comp that differs (parity check) before export.
- [ ] **P3 Export gate (automatic).** Every export checks, per MOGRT: the frame stays mostly see-through (fails above 15% covered); the text defaults aren't blank; the first and last frames are empty; plugins used are listed. Export stops on a failure.
- [ ] **P4 Judge on footage.** Every review picture is the graphic over real footage at 100% size, plus one full-speed clip. No more black crops for look calls.
- [ ] **P5 Clean comp layout.** Only `NW_*` comps in folders 01-05 are MOGRT sources. Tests go in a `_tests` folder, named `_test_<what>_<date>`. When you tune by hand, tune in the `NW_*` comp (or tell me the comp, and I copy it in straight away).
- [ ] **P6 Controls checklist per MOGRT**, from your four 2026 Social toolkit MOGRTs (read in place on the work computer, nothing copied):
  - **4 to 6 controls, plain names.** Order: Line 1 text, Line 2 text, Line 2 on/off, any extra, Text colour, Background colour, Design Notes.
  - **Real placeholder words** as defaults ("Talent Name", "Subtitle Goes Here").
  - **Line 2 on/off checkbox.**
  - **Text colour** (and background colour where there's a block).
  - **A "Design Notes" text field last**, holding the usage rules inside the MOGRT.
  - **No Position or Scale controls**: editors use Premiere's own Motion.
  - **Comp cropped to the text band**, 23.976, about 2.5 s, native effects only.
  - From your four 2026 UI MOGRTs (Music UI; Audiobooks UI, TwoLine and Scrolling):
    - **3 to 5 controls each.**
    - **A media slot ("Cover Art")** so editors drop in an image.
    - **Separate templates for edge cases, not switches.** A one-line, a two-line and a scrolling version, each with its own note pointing to the others ("For longer titles, use the AudiobooksUI_TwoLine template").
    - **Small fine-tune sliders with tight ranges** only where text length breaks the layout: Adjust Gap (-45 to 0), Adjust Height (-20 to 20), End X for the scroll.
    - **A Note field last** saying what to adjust and when.
    - **Only Slider Control** in `usedEffects`, so they run on any Mac. The export check (P3) can read this list from `definition.json` to flag plugins.
  - From your 2026 Feature Set MOGRT:
    - **Controls sorted into collapsible groups, one per part of the graphic.** "Feature Set" holds Text Color and Background Color (closed by default). "Second Line" holds its text, Text Color 2, Background Color 2 and a Position.
    - **Colour controls** for text and background on every part.
    - **A Position point control** for the part that moves.
    - Native only (Color Control).
  - From your three SPOT Fitness MOGRTs (Header, L3s, Supers):
    - **Dropdown presets instead of loose sliders:** "Spacing Preset" and "Color Options" menus. The Supers keep the fine Y sliders inside closed groups (P1, P2) behind the preset.
    - **An on/off checkbox per optional line** (Line 2, Line 3, Subheader).
    - **Scale shown directly** as the layer's Scale, last in the list.
    - Text first, in a "Text" or "Copy" group; native effects only.
  - From your two band lower thirds (L3 Left Slide 01, L3 Right Slide 01):
    - **One template per side**, not a left/right switch.
    - **Only 3 controls:** Name, Name Size (0 to 100, to shrink long names) and Band.
  - **What this means for ours:**
    - Add a Role on/off, a Text colour and a Design Notes field.
    - Use a menu for any choice with set options (look, spacing, colour) instead of several sliders.
    - Group our controls the same way: Text (name, role), Look (texture), Placement (Position, Scale from the middle).
    - Consider a Name size slider (shrink only, 0 to 100) for long names, as in your band lower thirds.
    - For long names, make a two-line lower third and song title as separate templates, with a note pointing to them, instead of more switches.
    - Drop the look controls now that the look is locked: Texture menu, Logo scan look and the four house-look sliders.
    - Keep Scale from the centre, because you asked for it on the lower third (2026-12-16). Position stays only if you still want it over Premiere's Motion.
    - Today ours have 6 to 9 controls each.
- [ ] **P7 Fewer Premiere round trips.** Bundle notes into one pass per round ("send all notes in one list"), and only bump the version once per round, not per fix.
- [ ] **P8 Plugin rule.** Settle assumption 1. If plugins are allowed, the export gate lists them and the work computer setup list says to install Universe.

## Also learned
- **I didn't start from the motion library's template knowledge.** Its build book family F1 already had an intake, a template checklist and MOGRT pitfalls (0-100 sliders, Media Replacement, real text defaults). The look-lock question would have come up in that intake. Proposal: every MOGRT build in any harness starts from F1.

## Carried into the motion library (2026-12-17, Ty: "These learnings are brought into the motion library")
- Retro: `TW_Motion Library/_directors/technical/retros/2026-12-17_neverywhere-mogrts/RETRO.md`
- Build book F1 (`_directors/technical/build_book/FAMILIES.md`): Ty's MOGRT control pattern (best approach 10), the look-lock question, and the plugin-VHS and black-crop pitfalls (marked proposed).

## Next
- When your MOGRTs arrive: I read each one's controls (names, types, order, defaults) and turn P6 into a real checklist.
- Ticked proposals go into a `MOGRT_WORKFLOW.md` playbook in `_00 Project Files_TW/` and, for P3, a script in `_tools/`.
