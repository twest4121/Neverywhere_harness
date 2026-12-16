# Photo Rush: reference and lab (started 2026-12-16)

> ⚠ Assumptions need your eyes
> 1. "My other competition" read as "my other composition": `MC - Photo Rush`, the comp open in AE on the Mac Studio. Confirm.
> 2. The lab is its own folder (`Brand Assets/Photo Rush Lab/`), not inside `Neverywhere_Home_v01.aep`. Say if it should move.
> 3. "The motion you love" read as the whole piece (cascade + waves + mirror + photo burst), not one part.
> 4. Template type (MOGRT with ~6 media fields vs. an AE template comp duplicated per show) is Ty's call after E1.

Review page: https://claude.ai/artifact/Gbb915HktXfR4hHXXPEDbJ (source `review/photorush.html`, media in `review/media/PR_*`, not in git).

## Where it lives (G-DRIVE, `Personal Projects/Neverywhere Series/`)
- Original (never edit or save): `Neverywhere/Neverywhere_SylanPaul/01 Project Files/02 After Effects/Neverywhere_SylanPaul (converted).aep`, comp `MC - Photo Rush` (id 1). Precomps: `Photo Set 01` (936), `gabbyPhotorush 01` (1391).
- Lab copy (byte copy, made 2026-12-16): `Brand Assets/Photo Rush Lab/PhotoRush_Lab_v00_source-copy.aep`. Not yet reduced to the one comp (needs AE to switch projects; Ty's go).
- Old test render (29 Jan 2026, no photo burst yet): `Brand Assets/Photo Rush Lab/_renders/PhotoRush_original_render.mov` (copied from `Neverywhere_SylanPaul/03 Exports/01 Tests/`).

## How it's built (read from the file, read-only)
- Comp: 1080x1920, 24 fps, work area 0.04 s to 5.79 s; action is about 3.7 s.
- **Grid:** 12 disabled shape layers, 360x480 rectangles = 3 columns x 4 rows. Each clip uses one as its alpha track matte (AE layer-matte), plus a rectangular mask.
- **Cascade:** ~28 clip layers (`redglass`, `sPaul_MS04`, `sylanPaul_Interview0003`, `showtime_B cam01`), in-points 1-5 frames apart: 0,0,2,3,5,5,8,9,11,11,13,15,17,20,22,27,32,35,40,43,44,46,48,50,52,60,63. Four waves of footage land in the same cells, newest on top.
- **Clear:** out-points staggered 46-83 frames, so cells drop out one by one.
- **No easing anywhere:** no transform keyframes in the grid. The feel is pure timing (cuts and holds).
- **Main comp:** two copies of `Photo Set 01` at 66.5%, offset (997,586) and (279,1098), each with Mirror (centre 540,956, angle 90).
- **Photo burst:** `gabbyPhotorush 01` = 6 stills, 4 frames each; used at 200% stretch with time remap + `loopOut()`. Top copy: Scale hold keys 46 → 69 → 84%, Exposure 0 → +2.58 over 3 frames (flash to white), Levels.
- **Effects:** Red Giant Universe `uni.AV Club` (Edge Freakout 0.9) on every main-comp layer: paid plugin, will not travel in a MOGRT or to a teammate's Mac (R5.4). One Lumetri adjustment layer grades the grid.

## Experiments (wait for Ty's go; smallest piece first)
- E1 Rebuild one wave natively: one clip, 12 cells, Stagger (frames) slider. Pass = matches B4.
- E2 Native stand-ins for AV Club edges (Roughen Edges, Turbulent Displace, thin dark stroke).
- E3 Fill order: rows, diagonal, spiral, centre out, seeded random.
- E4 Grid size: 2x3, 3x4, 4x6, uneven with one big cell.
- E5 Push: zoom punch per cell, cells on beat via audio markers, colour flash on last cell.
- E6 Photo burst as its own block.

## Template controls (draft)
Media 1-6 · Columns · Rows · Stagger (frames) · Hold (frames) · Fill order · Waves · Mirror on/off · Edge look (Clean/Rough/Stroke) · Flash at end on/off.

## Settled
(none yet)
