# Neverywhere Intro: reference (logged 2026-12-16)

> ⚠ Assumptions need your eyes
> 1. Ty's dictated "record this composition ... bring it back" read as: log the comp now open in AE (`MC - Neverywhere Intro`) like Photo Rush, so it can be reopened later. Confirm.
> 2. The project in AE is **untitled and never saved** (no file on disk). Only a JSON backup exists; Ty needs to Save As (or say where Claude should save it).

## Where it lives
- Open in AE on the Mac Studio, untitled project (266 items; holds Endcard, CTA, Full Set Out Now, Neverywhere_L3s, Telescreens linked comps).
- Backup of the whole project's structure (not a real .aep): G-DRIVE `Brand Assets/Neverywhere Intro Lab/untitled-project_backup_2026-12-16.json` (can be rebuilt with the AE connector's project import).
- Frames: `Brand Assets/Neverywhere Intro Lab/intro_frames_I1-I9.jpg`.

## How it's built (read-only)
- `MC - Neverywhere Intro`: 1080x1920, 23.976 fps, work area 1.42 s. Two copies of `neverywhere presents 2 Comp 2` (9:16 wrapper of the 16:9 `neverywhere presents 2 Comp 1`).
  - Top copy (off): Universe Glimmer (streak length 6 → 11 → 4, rotation 0 → 102°) inside a mask.
  - Bottom copy (on): Sapphire S_Flicker (amp 0.53, freq 16.8) + Gaussian Blur 1.
- `neverywhere presents 2 Comp 1` (16:9, motion blur on): 3D text "Neverywhere / presents", Perandory Semi Condensed 78 px, parented to a null.
  - Animator 1: five range selectors, Start 0 → 1 offset 1-2 frames each (staggered letter build, 0-13 f).
  - Animators 2-4: `Math.round(loopOut("continue"))` on End/Offset = hard stepped on/off per character (flicker-type reveal).
  - Animator 5: staggered exit 22-27 f. Position rises 17-31 f.
  - A Spot Light sweeps left to right (0 → 26 f), lighting the 3D text as it passes.
- Paid plugins: Sapphire S_Flicker, Universe Glimmer (and Deep Glow on the off Bodoni version). None travel in a MOGRT or to a teammate's Mac.

## Next (wait for Ty)
- Ty saves the project. Then copy it to the lab like Photo Rush.
- Template idea: intro title MOGRT (text field + native flicker + light sweep), sits with the Full Set / Out Now card.
