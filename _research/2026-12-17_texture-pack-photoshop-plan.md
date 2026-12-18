# Plan: Print Halftone route on the texture packs (work computer, Photoshop, background run)

Written 2026-12-17 on the Mac Studio from Ty's ask: "It would be cool to do that [the halftone project] with some of these really cool texture packs that we have, like Liquid Dream and Halftone. We can make a plan to do that on my work computer, where I have Photoshop… I can run in the background… I'll let you know when you can pick that up."
**Status: waiting. Don't start until Ty says go on the work computer.**

> **⚠ Assumptions need your eyes**
> 1. "The halftone project" = Print Halftone (Motion Library, td-2026-10-26-t5 and td-2026-11-11-ht2): Photoshop Bitmap screens, then the Atomica ink finish **1A** (Edge Ring + Ink Absorption, High Viscosity SM), 2048 px seamless tiles. Decide: same finish, or try other Atomica settings here?
> 2. "Halftone" pack = TGTS **Atomica** (and maybe **Acid Tone**), and Liquid Dream's own `Halftoned/` folder. Decide: which packs are in the first run?
> 3. Output is a **bank of textures** for Neverywhere (remood plates, the texture wall, overlays on performance), not AE buttons yet. Decide: do you also want a Pattern dropdown in AE later?
> 4. Size: 2048 px seamless tiles like the halftone bank, plus a 1080×1920 plate crop of each. Decide: OK, or 4K?
> 5. Wispr Flow files on the work computer come later; this plan doesn't use them.

## What it makes
Each source texture goes through: grey levels → Photoshop **Bitmap halftone screen** (round, line, cross, ellipse, square, diamond, the shapes the ht2 bank already proved) at a few weights → **Atomica 1A** ink finish → seamless 2048 tile + a 9:16 plate. Then the Motion Library tools (`TW_Motion Library/_tools/`, and FX Lab's Remood card) pick them up: `texture_wall.py` adds them as a new family, `texture_combos.py` layers them with leaders, light and watercolor, and `remood.py` puts the performer on them.

## Sources (first run, small)
| Pack | Where (G-DRIVE `Video Assets/_ALL assets /_Textures/`) | Pick |
|---|---|---|
| Liquid Dream | `TGTS-Liquid-Dream-V2.0/02 Bitmap Textures/` (56 tif; wall tags Q01-Q56) | 4: Q05, Q08, Q19, Q31 |
| Watercolor | `Watercolor-Texture-Vol3/` (wall tags W01-W35) | 2: W09, W20 |
| Natural / paint | stills from the wall (`Tests/texture_wall/stills/`) | 2: P14 ink, N12 smoke |
Ty swaps picks before the run. Tags are on the wall sheets in `_exports/2026-12-17_texture-wall_*.jpg`.

## Building blocks (each gets Ty's OK before the next)
1. **Proof (one tile):** Q05 → round screen, 40% weight → Atomica 1A → 2048 seamless. Show raw vs inked side by side. Ty says yes or changes the finish.
2. **One texture, all shapes:** Q05 through the 6 screen shapes at 3 weights (18 tiles), one tagged sheet.
3. **Batch runner:** the `ps_frame.py` pattern from the halftone retro: one frame per osascript call (`with timeout of 900 seconds`), PSD saved before and after each action, a progress file so it resumes after a crash, runs in the background.
4. **Full first run:** the 8 picks × Ty's chosen shapes and weights. Tagged sheet per source.
5. **Back to the Mac Studio:** copy the bank to the G-DRIVE (`Personal Projects/Neverywhere Series/Tests/texture_wall/halftone/`), push the scripts; the Mac Studio adds the family to the wall and runs combos + remood.

## Lessons from the halftone build (must follow)
- Close only documents the script opened; list open docs before and after (a close-all loop lost Ty's unsaved work once).
- Atomica needs the art on its own layer, 8-bit RGB, and the Atomica .pat set loaded, or it renders blank white.
- 2048 Atomica runs pass the 2-minute AppleEvent limit: one frame per call, long timeout.
- Edge Ring darkens the border: work on a 2560 canvas and crop the middle 2048 at a 16 px multiple so the tiles stay seamless.
- Save greyscale PNGs (14 MB vs 96 MB RGB for the same pixels).
- Source: `TW_Motion Library/_directors/technical/retros/2026-11-11_print-halftone/RETRO.md`.

## Needs on the work computer
Photoshop with Atomica installed (licence: yes, Ty 2026-11-11) and its pattern set loaded; the G-DRIVE mounted; `git pull` of this repo.

## To start (Ty, on the work computer)
Open Claude in `Neverywhere_harness`, say: "pick up the texture pack Photoshop plan", and point it to the Wispr Flow files when ready.
