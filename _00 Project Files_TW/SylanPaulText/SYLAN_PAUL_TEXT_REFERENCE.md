# Sylan Paul v5 text look: breakdown and rebuild plan (2026-12-16)

> **⚠ Assumptions need your eyes**
> 1. I read "this is the way we're imagining" as: the text in the **v5 test** export (Jan 29) is the look you want, not the Bodoni text in the Feb finals. Which of A to F on the sheet do you mean: all of them, or mainly C (artist name) and D (caption)?
> 2. Fonts for C, B and D come from the Premiere project's saved title data. The font for A, E and F (the spiky caps) is my read by eye plus the style guide: **Perandory Semi Condensed**. Not confirmed from a file.
> 3. The v5 edit state itself was never saved on its own: there's no Premiere auto-save from Jan 29. The text lives on inside the current project, restyled later.

Source: `G-DRIVE …/Neverywhere_SylanPaul/03 Exports/01 Tests/Sylan Paul_9x16_Social_v5.mp4` (1080x1920, 24 fps, 63 s, exported by Premiere 2026 on 2026-01-29 17:38).
Sheets: `review/media/sylanpaul_text/` (out of git): `text_moments_v5.jpg` (tags A to F), `v5_every_second.jpg`, `final_v4_every_second.jpg`.

## Where the project is (it isn't lost)
The export's embedded metadata names its project: `Neverywhere_SylanPaul_1.prproj`, saved then on a drive called **Working** (`/Volumes/Working/Personal Projects/…`). That drive is now the G-DRIVE copy:
- Premiere: `Neverywhere_SylanPaul/01 Project Files/01 Premiere Pro/Neverywhere_SylanPaul_1.prproj` (last saved Feb 10, after the finals). Nested sequences **"sylan paul - name"** and **"FUCK - NY"** hold titles C and B. 33 auto-saves (Feb 6 to Feb 10) next to it, plus one from Jan 27 in the bby folder.
- After Effects (Dynamic Link comps 01 to 07, Photo Rush): `…/02 After Effects/Neverywhere_SylanPaul.aep` (Jan 29). A "(converted)" copy was saved today by the Photo Rush thread.
- End card (F): `Brand Assets/Working Files/Neverywhere_End Card 01 folder/Neverywhere_End Card 01 .aep` (Linked Comp 09).
- Intro (A): rendered `neverywhere presents_01.mov` in the edit; already logged as the Neverywhere Intro side study.
- Why it felt lost: the same project was restyled for the Feb finals, so opening it today shows Bodoni titles and "neverywhere.co", not the v5 look.

## The six text moments (v5)
| Tag | Time | Text | Font | Placement | Timing / motion | Treatment |
|---|---|---|---|---|---|---|
| A | 0:00.8 to 0:01.4 | NEVERYWHERE / PRESENTS | Perandory caps (by eye) | centred, upper third, small | cuts on, ~0.6 s, gone on the cut | soft white glow + flicker (house pair) |
| B | 0:14.1 to 0:15.4 | F[NY logo]CK / CK / ICE, full frame | Bodoni 72 Oldstyle Book (+ Nocturne Serif Light on one ICE layer) | three stacked lines filling the frame, logo overlapping | hard cut on and off with the shot, held ~1.3 s, no move | Universe Analog look on the clip under it (chroma split, contrast) |
| C | 0:19.5 to 0:20.8 | Sylan / Paul (typo; later fixed to "Sylvan") | **Nocturne Serif Light** | two lines, left aligned, x≈60 px, lower middle (y≈1000 to 1450) | hard cut on and off with the shot (~1.3 s), no move | **horizontal scan lines** (Red Giant Universe Analog) + light flicker (Sapphire S_Flicker, amplitude 0.7, rand freq 4) + Unmult; text glow param 13 / radius 23 |
| D | 0:40.1 to 0:40.9 | how's it sounding out there? | Bodoni 72 Book (italic in render) | one small line, centred right of middle | on and off with the shot | none, plain white |
| E | 0:55 to 0:58 | SYLVAN PAUL / Performing "SSHHH" | Perandory caps (by eye) | label above and below a framed photo | photo flips in, labels hold, all fade out ~0:58 | from MC - Photo Rush (own study) |
| F | 0:58 to 0:63 | STAY TUNED / FOR THE NEXT / HANG + NEVERYWHERE.FM | Perandory caps (by eye) | centred, stacked, URL low | blurs in to sharp ~0:58.3, then holds | glow, light-leak plate behind, film grain |

Common thread: white only; text arrives and leaves on the picture cut (no slides or fades), held 0.6 to 1.5 s; the texture does the work (scan lines, flicker, glow), not the motion.

Finals (Feb) for contrast: every serif line moved to Bodoni 72, a lyric line was added ("weird time / in the world / right now / come"), and the end card went Bodoni + "neverywhere.co". The v5 look is the scan-line / Nocturne / Perandory one.

## Rebuild plan (native effects first, in `Neverywhere_Home_v01.aep`)
Blocks first, each with a small test and Ty's OK:
1. **Name card (C)**: one MOGRT, 9x16 + 16x9. Controls: Line 1, Line 2, left/centre align, Position, Scale, Texture on/off. Scan lines native: Venetian Blinds (direction 0°/90°, width ~2 px, feather) or a Grid/Fractal Noise matte as track matte; flicker: Opacity/Exposure with a `wiggle(4, …)` expression; soft glow: native Glow at low intensity. Cut-on/off, no animation, so Ty trims it in Premiere.
2. **Caption (D)**: small italic line, same texture switch off by default.
3. **Statement (B)**: full-frame stacked words, 1 to 3 lines with auto-fit width per line.
4. A, E, F already have their own studies (Intro, Photo Rush, end card); reuse their type.
Then compose: a "text pack" doc showing all on one sequence.
Plugins seen (Universe Analog, Sapphire Flicker/Shake/FilmDamage, Magic Bullet Film, Universe Unmult) stay as references only; the templates use native effects so they open on a teammate's Mac.

UNTESTED, needs real press: nothing built yet.

## 2026-12-16 Test L1: v5 name-card look on the logo (Ty: "lock in the right font for the brand, choose the style effect, then composition in my opener project... put onto a logo")
- Brand font locked: **Perandory Semi Condensed** (style guide, already settled; it's the opener's font). Logo: `nevery logo_02.png` (white wordmark, already in the home project).
- Built in `Neverywhere_Home_v01.aep`, folder `05 Neverywhere Presents` (Ty's opener comp `MC - Neverywhere Intro` left untouched):
  - `NW_Opener_Logo_src_9x16` (id 5908): logo at 100% centred y=900, "PRESENTS" Perandory Semi Condensed 46 px, tracking 180, #E6E6E6, y=1030.
  - `NW_Opener_LogoScan_9x16_test` (id 5922), 1080x1920, 23.976, 2.5 s: black solid + the src comp with **native** effects: Venetian Blinds "Scan lines" (completion 30, direction 90, width 4, feather 0.5), Gaussian Blur "Soften" 0.8, Glow "Soft glow" (threshold 55%, radius 23, intensity 0.6). Opacity expression: stepped flicker-on over 4 frames (0/100/25/100), light random flicker at 12 fps (up to -18%, mimics S_Flicker amp 0.7), stepped flicker-off over the last 4 frames.
- Proof: `review/media/sylanpaul_text/L1_vs_C.jpg`, `L1_logo_scan_test.mp4` (out of git).
- Project NOT saved: it already had unsaved changes from earlier work, so Ty saves it.
- UNTESTED, needs real press: Ty plays it in AE and judges strength of lines/glow/flicker.
