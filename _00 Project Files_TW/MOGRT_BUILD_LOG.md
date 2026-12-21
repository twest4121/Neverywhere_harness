# MOGRT build log (first batch, Mac Studio)

**Home project (Ty, 2026-12-16: "one After Effects project that's the base project and home for all of our Neverywhere assets"):** `Brand Assets/Neverywhere_Home/Neverywhere_Home_v01.aep` on the G-DRIVE (out of git). Save new versions as `_v02`, `_v03`…
Folders: 01 Bug · 02 Lower Third · 03 Song Title · 04 Full Set - Out Now · 05 Neverywhere Presents · 06 End Card · 10 Sources · 20 Imported originals (reference only) · _preview (not exported).
"20 Imported originals" holds copies of `Working Files/Nevery_TT and Endcard.aep` (has the Neverywhere_L3s and Full Set, Out Now comps) and `Working Files/Neverywhere_End Card 01 .aep`; the files on disk are untouched. New work duplicates comps out of there, never edits them in place.
MOGRTs export to `Brand Assets/MOGRTs/`. Preview stills (bug painted out of finals with ffmpeg delogo): `Brand Assets/Neverywhere_Home/_preview_stills/`.
Superseded: `Brand Assets/MOGRTs/_AE/Neverywhere_MOGRTs_v01.aep` (the first 10 minutes, before the home project).

## 2026-12-16 · Block 1: the bug · UNTESTED, needs real press in Premiere
- Source: `Brand Assets/nevery logo_02.png` (864×158, boxed И wordmark, packed into the MOGRT).
- Positions measured from the finals (box edges in pixels):
  - 16:9 top right = Telescreens Full Show: centre 1711,85, 293 px wide (scale 33.9%).
  - 16:9 Coulou spot = coulou_showtime 01: centre 1645,957, 480 px wide (scale 55.6%).
  - 9:16 top right = Telescreens Nothing Cutdown: centre 862,272, 265 px wide (scale 30.7%).
- `Neverywhere_Bug_16x9_v01.mogrt` (1920×1080, 23.976, 10 s, static so it stretches): Position dropdown (Top right / Coulou spot), opacity slider.
- `Neverywhere_Bug_9x16_v01.mogrt` (1080×1920, 30, 10 s): opacity slider.
- Note: the style guide said 12% of width on 16:9; the Telescreens final is 15%, so the build follows the final.
- Preflight: AE 27.0.1, no dialogs, render queue empty, empty untitled project before the save-as.

Ty on the bug (2026-12-16): "This looks great. Keep going here."

## 2026-12-16 · Block 2: the lower third · UNTESTED, needs real press in Premiere
- Built from the `Neverywhere_L3s` comp inside "20 Imported originals" (copied as `NW_L3_9x16`, then `NW_L3_16x9`); the original `.mogrt` and `.aep` are untouched.
- Typo fixed in the template name: `Neverywhere_L3_9x16_v02.mogrt`, `Neverywhere_L3_16x9_v02.mogrt` (v02 because the old file is v1).
- Controls renamed: Name, Name position, Role, Role position, Rule length (the old unlabelled "Slider Control" is the rule's width).
- Hold made longer: the exit moved 2 s later, so at the default 5 s it holds about 3.4 s (it was about 1.4 s). Intro (0-0.85 s) and outro (3.8 s-end) are protected regions, so stretching the clip in Premiere only makes the hold longer.
- 16:9: same build under a "Layout (16x9)" null, scaled 70% and placed lower left (name about 98 px tall, role about 57). Role's Transform effect reset to (975, 596) so it hides properly on exit, as in 9:16.
- Frame rate: both stay 23.976 (interviews are 23.976). The 9:16 MOGRT plays fine in a 30 fps social sequence.
- Known: in the 16:9 one, the "Name position" and "Role position" values are inside the 70% layout, so their numbers don't match the frame's pixels. Dragging still works.

## 2026-12-16 · Lower third approved, notes applied (v03) · bug v02

Ty approved the lower third on the review page (https://claude.ai/artifact/S4udGs6xpLbtUBMfPD8EHE) with notes: "make sure the motion looks really smooth"; "in the final MoGart, we need scale control from the center point"; and a new test, a VHS / scanline texture over the lower third.

- **Scale:** new "Master scale" guide null in NW_L3_9x16 (pivot 498,1062) and NW_L3_16x9 (pivot 448,868), at the graphic's own centre, with anchor equal to position so 100% is pixel-identical (checked). Slider "Scale" on Style Controls, clamp 10 to 400, shown as "Scale (%), from the centre". Checked at 70% and 140%: no clipping. Scaling from the frame's centre was tried first and pushed the graphic off the left edge, so it was dropped.
- **Role clipping fix:** the Role's Transform effect clipped the text when scaled. The effect is now off, with its offset moved into the Role layer's anchor (61.17,-132.06) in both comps. The 16:9 Role now uses the same geometry as 9:16 (it was hand-tuned before).
- **Smoothness:** comp motion blur on (shutter 180, phase -90) on Name, Role and Rule. The exit now accelerates (out ease 75%, linear arrival). The first review clips were 12 fps; the v03 clips are 23.976.
- **Bug v02:** a "Size" slider (25 to 300) shown as "Bug size (%)", scaling around the bug's own anchor, in both bug comps.
- **Texture test (not a template yet):** comps _test_L3_16x9_T1_VHS, _test_L3_16x9_T2_scanlines and _test_L3_9x16_T1_VHS, built from native effects (Venetian Blinds scanlines, Shift Channels red/cyan split ±3px on Screen copies, Noise, Glow, a 12 fps 1–2px jitter). The house textures (crt_rectangle.png, 8mm grain) are on /Volumes/Working, which is not mounted on the Mac Studio.
- **Exported:** MOGRTs/Neverywhere_L3_9x16_v03, _L3_16x9_v03, _Bug_16x9_v02, _Bug_9x16_v02 (control names checked in definition.json). v01/v02 kept. Note: egp.export_mogrt wrote each file inside a folder of the same name; the files were moved up.
- UNTESTED, needs real press: the Scale and Bug size sliders in Premiere.

## 2026-12-16 · Block 3, song title (v01, waiting on Ty)

- Measured from `Neverywhere_Telescreens/03 Exports/02 Finals/Telescreens_Baby Cutdown_v2.mp4` (1080x1920, 30): "Telescreens" cap height about 59 px, "Baby (acoustic version)" about 27 px, baselines 918 and 960, centred. On screen 0 to about 2.9 s with a hard cut.
- Comps in 03 Song Title: `NW_SongTitle_9x16` (1080x1920, 30, 3 s; Helvetica-Bold 85, Helvetica-Light 39.5; group at 540,914) and `NW_SongTitle_16x9` (1920x1080, 23.976, 3.003 s; 75 / 34.5; group at 960,514).
- Rig: a "Title group" null (anchor 0,0, at the block's centre) parents Artist and Song. Its position comes from a Point control and its scale from a Slider; an expression shrinks the group so the wider line fits 90% of the frame width. "Soft shadow" checkbox drives the Drop Shadow opacity (off by default). Lines fade and rise 14 px over 0.3 to 0.4 s (Song 0.08 s later) and fade out over the last 0.3 s. Motion blur on. Protected intro 0 to 0.6 s, outro last 0.4 s.
- Checked: the match against the Baby cutdown crop, the shadow, a long song name (fits), and clips at full speed (S1 30 fps, S2 23.976). `hc-design motion` found nothing.
- Exported `MOGRTs/Neverywhere_SongTitle_9x16_v01.mogrt` and `_16x9_v01.mogrt`. Controls: Artist, Song, Position, Scale (%) from the centre, Soft shadow (for bright shots).
- UNTESTED, needs real press: typing names in Premiere and the shadow checkbox.

## 2026-12-16 · Block 4, Full Set / Out Now (v01, waiting on Ty)

- Source: the imported comp "Full Set, Out Now" (id 300, from Nevery_TT and Endcard.aep), left untouched. Duplicated to `NW_FullSet_9x16` (3914) in 04 Full Set - Out Now. 1080x1920, 30 fps, 4 s.
- Card 1 is Full / Set and Card 2 is Out / Now, all Perandory-SemiCondensed and white, using the original keys and eases. Text is now centre-justified, and each word's x is moved so it lands at 540 through its null. Motion blur on (180 / -90).
- Controls null: Scale slider and Black background checkbox (drives a black solid, off by default). A "Master scale" guide null at 540,960 parents the four word nulls. Protected markers: intro 0 to 0.7 s, outro last 0.5 s.
- EGP has 4 word fields, Scale and Black background. Exported `MOGRTs/Neverywhere_FullSet_9x16_v01.mogrt`, and the control names were checked in definition.json.
- Checked: default clip at full speed (F1). Long words Coming / Soon and Full / Session (F2) leave margins of 151 and 111 px. `hc-design motion`: one P2 for black from 3.80 to 3.97 s, which is the original's empty tail; kept.
- Preview comps `_pv_FullSet_9x16` and `_test_FullSet_long` are in _preview (not exported).
- UNTESTED, needs real press: typing words and the background checkbox in Premiere.

## 2026-12-16 · Review page: approved blocks collapse and archive

- Approve folds a block to its title with a green line. On the next visit approved blocks move to an "Approved" archive section. Tested in headless Chrome with a fake database.

Next action: Ty approves or notes Song title, Full Set and the texture pick on the review page  |  Still unverified: the collapse and archive with a real click on the live page; all MOGRT controls in Premiere

## 2026-12-16 · Texture switch in the lower third and song title (L3 v04, song title v02)

- Each template got a dropdown "Texture" on its controls layer (Clean, T1 VHS, T2 Scanlines), shown in EGP as "Texture (Clean, T1 VHS, T2 Scanlines)". Clean is the default.
- Three adjustment layers sit right under the controls layer; on the song title they are at the top. From the top:
  - "Texture": jitter Transform on T1, Venetian Blinds (38 on T1, 28 on T2, 90°, width 4, feather 1), Noise 18 on T1, Glow intensity 0.6 on T1. Its opacity is 0 on Clean.
  - "Texture: split red" and "Texture: split cyan": blend mode Screen, Transform ±3 px with the same jitter, Shift Channels. Opacity is 55 on T1 and 0 otherwise.
- Lesson: Venetian Blinds on a Screen adjustment layer punches holes through the original. Keep the blinds only on the top "Texture" layer.
- The split is a little softer than the first test comps, because the copies now screen over the text instead of sitting under it. I matched it by eye at 55% opacity.
- Native effects only: no Universe effects and no Mettle VR effect, so the templates work on any Mac.
- Exported to `MOGRTs/`: `Neverywhere_L3_9x16_v04`, `Neverywhere_L3_16x9_v04`, `Neverywhere_SongTitle_9x16_v02`, `Neverywhere_SongTitle_16x9_v02`. The Texture control was checked in each definition.json. Previews X1 to X8 are on the review page. `hc-design motion` on X2: no findings.

Next action: Ty picks T1 and/or T2 on the review page  |  Still unverified: the Texture dropdown in Premiere (UNTESTED, needs real press); the approve and collapse behaviour with a real click

## 2026-12-16 Lower third v05: shared right edge, default names (Ty's Premiere notes)
- Rebuilt in NW_L3_9x16 (3465) and NW_L3_16x9 (3523). A guide null "Lockup" holds the right edge. "Name line" and "Role line" nulls are its children. Name, role and both mattes are anchored on their right edge. The rule is anchored on its right end, and its width = the longer text line x Rule length %.
- The "Name position" and "Role position" controls are replaced by one "Position (right edge of name and role)".
- Auto-fit on the Lockup scale keeps the lockup 60 px (9:16) / 96 px (16:9) inside the frame at any Scale. The Master scale pivot follows the centre of the lockup.
- Source Text fallback expression: a blank field shows "Artist Name" / "ROLE".
- **Root cause of the empty fields in Premiere:** the v04 (and older) MOGRTs had blank text defaults saved (`textEditValue: ""`). Fix: re-made the Name and Role layers and re-added them to Essential Graphics while their text was "Artist Name" / "ROLE". The v05 definition.json now reads Name="Artist Name", Role="ROLE".
- Loop 1 (9:16, 4 names): a big Scale ran off the left edge; fixed with the auto-fit.
- Loop 2 (both sizes, 6 tests): the 16:9 rule was 1.4x too long, because the text layers there carry their own 70% scale. Fixed: widths now include each layer's scale.
- Loop 3: the 16:9 rule touched the role. Rule moved to 44 and Role line to 2.6 (lockup space). Full-speed clips L5 and L6 rendered.
- Motion check: P2 frozen stretch on the hold, which is expected. On L6 the check saw no movement at all (graphic too small for its threshold), but the in/out frames show the animation.
- First v05 export (blank defaults) is kept in MOGRTs/_superseded/.
- Exported: MOGRTs/Neverywhere_L3_9x16_v05.mogrt, Neverywhere_L3_16x9_v05.mogrt. Test comps `_lt_[vh]1-6` and `_ltpv_[vh]1-6` are in the home project.
- Review page v7: block "Lower third fix", tags N1-N12, L5, L6.

Next action: Ty opens both v05 files in Premiere, types a long and a short name, and approves on the review page | Still unverified: v05 in Premiere (UNTESTED, needs real press); whether "right margin" means right-aligned (assumed)

- 2026-12-16 Settled: right margin = right-aligned (Ty: "yes"). Ty is testing v05 in Premiere.

Next action: Ty tests v05 in Premiere and approves or notes on the review page | Still unverified: v05 in Premiere (UNTESTED, needs real press)

## 2026-12-16 MOGRT pass 2: lower third v06, song title v03 (Ty's Premiere notes)
- Exit bug: on 16:9 the name/role keyframes travelled 84/52.5 units, less than text height plus matte, so the letter tops and accent marks stayed inside the mask after the out. Fix: a position expression scales the keyed travel so it equals (text height + 27.5) x layer scale, for both the in and the out. The last frame is checked to have 0 white pixels on both sizes with "Beyoncé Ñoño Ångström".
- The song title fades out, so it has no leftover marks; it was checked with accents.
- T1, in all four comps: jitter (random-0.5)*2 → *0.5; split offset ±3 → ±1, opacity 55 → 30; scanline completion 38 → 52. T2 is unchanged.
- Exported: L3_9x16_v06, L3_16x9_v06, SongTitle_9x16_v03, SongTitle_16x9_v03. Defaults checked in definition.json. Copied to `_00 Project Files_TW/MOGRTs/`.
- Review page v9: block "MOGRT pass 2", tags X9 to X13.

Next action: Ty tests v06/v03 in Premiere and sends the T1 reference | Still unverified: v06/v03 in Premiere (UNTESTED, needs real press); T1 strength until Ty's reference arrives

## 2026-12-16 Lower third v07: equal gap around the bar (Ty: "i want equal spacing")
- New slider on Style Controls, "Gap" (9:16 default 11, 16:9 default 8, in Lockup units), exposed in the MOGRT as "Gap (name to bar = bar to role)". The control is listed first, because EGP adds controls to the top of the list.
- Rule position expression: the name's resting bottom edge (from its source rect, anchor, scale and position key 2), plus Gap, plus half the stroke width.
- Role line position expression: the role's resting top edge goes to the rule, plus half the stroke, plus Gap.
- Applied to NW_L3_9x16 (3465), NW_L3_16x9 (3523) and Ty's _lt_v7 > Pre-comp 1 (5601).
- Measured at rest (2.5 s), name-to-bar / bar-to-role gaps in px:
  - 9:16: 11/11 Kevin Holliday, 11/11 Bo, 5/5 long name (the lockup auto-fit scales the gap with everything else).
  - 16:9: 5/6 Kevin Holliday, 5/6 Bo, 5/5 accents.
  - First and last frames are still empty.
- Exported L3_9x16_v07 and L3_16x9_v07. Defaults "Artist Name"/"ROLE" checked. Copied to `_00 Project Files_TW/MOGRTs/`. Sheet: review/media/G1_equal_gap.jpg (G1-G5).
- The tight scan line texture (NW_TEX_plugin_scan_VHS_matte_9x16_v02_tight.mp4) is only in _lt_v7. It is not in the v07 MOGRTs yet.

Next action: Ty tests v07 in Premiere and decides whether the tight scan line texture goes into the MOGRTs | Still unverified: v07 in Premiere (UNTESTED, needs real press)

## 2026-12-16 Lower third v08: "Logo scan look" switch (Ty: "the logo mark ... I want to use for lower thirds as well")
- Source: NW_Opener_LogoScan_9x16_test (id 5922), built natively: Venetian Blinds 30 / 4 / 0.5, Gaussian 0.8, Glow (threshold 55, radius 23, intensity 0.6), cut on/off flicker. Its uni.VHS and S_ScanLines layers are left out: they need plugins, and S_ScanLines draws nothing on its own.
- New checkbox on Style Controls, "Logo scan look", exposed as "Logo scan look (cut on/off, scan lines, glow)". Off = v07 behaviour.
- When it is on:
  - A new adjustment layer "Logo scan look (cut on/off + glow)" (under the Texture layers) turns on scan lines, softening and glow.
  - Name and Role stop sliding (position holds key 2).
  - The Rule's trim draw-on/off holds full.
  - Name, Rule and Role each cut on from their own start (0 / 0.21 / 0.42 s) with the on pattern 0,100,25,100. All three cut off over the last 4 frames (100,30,100,0), with a light flicker (12 fps, 0-18%).
- Bug found and fixed in the loop: before a layer's in-point, the frame index went negative and Role's opacity expression broke. Clamped with Math.max(0, ...).
- Checked on 9:16 and 16:9 with Kevin Holliday / ARTIST. Equal gaps from v07 still hold.
- Exported L3_9x16_v08 and L3_16x9_v08: 8 controls, defaults "Artist Name"/"ROLE". Sheet: review/media/L1_logo_look.jpg (L1-L3). Clip: L4_logo_look_9x16.mp4.
- The AE project is not saved by me: it also holds another thread's unsaved work, so Ty saves it.

Next action: Ty saves the AE project, views L4, tests v08 in Premiere | Still unverified: v08 in Premiere (UNTESTED, needs real press)

## 2026-12-16 Lower third v09: clean light grey text (Ty: "Stay gray, keep it clean across the board. You don't want that noise, that blur post-effect.")
- New adjustment layer "Text grey (clean)" sits under the Texture layers and just above the text. It uses Levels (Individual Controls), with Output White x "Text grey (%)" on Style Controls (default 92 = RGB 235). The control is not in the MOGRT, so the grey stays the same everywhere.
- Noise was tried and removed in the same pass. The "Soften" Gaussian blur was removed from the Logo scan look. Scan lines and glow stay.
- Applied to NW_L3_9x16, NW_L3_16x9 and Ty's _lt_v7 > Pre-comp 1. Measured: brightest text pixel 235,235,235 on both sizes.
- Exported L3_9x16_v09 and L3_16x9_v09.
- Style guide says all text white: this is now open for Ty (lower third grey; whether every MOGRT follows).

Next action: Ty decides whether the grey covers all MOGRTs and the style guide | Still unverified: v09 in Premiere (UNTESTED, needs real press)

## 2026-12-17 House look (grain + wiggle) on L3 v10, Song v04, Full Set v02 (Ty: "The look of the grain and the wiggle is exactly what I'm wanting ... a locking style across all of our logos")
- Source: _ltpv_v7 > "ADJ - VHS" (alpha-matted to the text): Noise HLS (grain, lightness 8, grain size 0.1, phase 0 to 2880 over 4.5s), uni.VHS (frame jitter 2, blend 11%), uni.RGB Separation 1.
- Native rebuild, so it travels in a MOGRT. A new top adjustment layer, "House look (grain + wiggle)", is always on, with four sliders on the layer that are not exposed in Premiere:
  - Grain amount (%) 8, driving Noise HLS with phase time*639.4.
  - Wiggle (px) 0.5, driving a Transform jitter at 12 fps.
  - Colour fringe (%) 60.
  - Fringe offset (px) 2.
- Colour fringe reuses the "Texture: split red/cyan" layers. Their opacity is now max(house fringe, the Texture menu's T1 30), and their offset is ±Fringe offset. The Full Set card got copies of those layers from the song title.
- Full Set has a black background, so the grain shows faintly on the black too, as in the logo opener.
- Exported: L3_9x16/16x9_v10, SongTitle_9x16/16x9_v04, FullSet_9x16_v02. Sheet: review/media/H1_house_look.jpg (H1-H4). Clip: H5_house_look_L3.mp4.
- Not matched: uni.VHS's cyan/yellow tint and its slight softness. The native fringe is red/cyan, and there's no blur (Ty: no blur).
- Not done: the bugs (v02). Ty to confirm whether they get the look too.

Next action: Ty compares H1/H5 and says if the fringe and grain strength match | Still unverified: in Premiere (UNTESTED, needs real press)

## 2026-12-17 Neverywhere Presents opener render (Ty: "This is a key thing we use across all of our projects. We want it up in GitHub.")
- Rendered NW_Opener_LogoScan_9x16_test (id 5922, 2.5s, 23.976) as ProRes 4444 (HQ + Alpha). Includes its uni.VHS and S_ScanLines layers, with no watermark seen. 87 MB.
- It has a black background (the comp's own Black background layer), so the alpha channel is solid.
- Saved to the G-DRIVE at Brand Assets/Openers/ and in the repo at _00 Project Files_TW/Openers/. .gitignore and NOT_IN_GIT.md now have a narrow exception for that folder.

Next action: Ty pulls on the work computer | Still unverified: a transparent (no black) version, if wanted

## 2026-12-17 Opener v02 with transparency (Ty: "It definitely needs to be exported as an alpha layer")
- v01 was solid: it had a black background, and uni.VHS fills the whole frame even with its Render Alpha option on.
- New comp NW_Opener_LogoScan_9x16_alpha (id 6204), copied from the test comp:
  - Black background turned off.
  - ADJ - VHS and ADJ - scan lines 03 are alpha-matted to a hidden copy of the logo layer, "MATTE - logo alpha", the same setup as _ltpv_v7.
- Checked: frame 0 is fully clear, and later frames are 97.7% clear with only the logo solid. Composited over a colour, it looks right.
- Rendered as ProRes 4444 with alpha, 13 MB, to Openers/Neverywhere_Presents_Opener_9x16_v02_alpha.mov on the G-DRIVE and in the repo. v01 was removed from the repo and kept on the G-DRIVE.
- Lost by matting to the logo: the VHS tape lines and noise outside the letters (they were on the black).

Next action: Ty checks v02 over footage in Premiere | Still unverified: in Premiere (UNTESTED, needs real press)

## 2026-12-17 Ty's work-computer notes: opener v03, calmer house look (L3 v11, Song v05, Full Set v03)
Ty: "we can remove the presents ... just have the Neverywhere logo. Have this flicker strobe opening ... a little bit of glow on it so it just seems like a nice, visible white". "the lower third, it's a little too glitchy, so we're going to have to tone down the glitchiness ... make sure this is carried through across everything else."

**Opener** (comp NW_Opener_LogoScan_9x16_alpha_v03, id 6236, on a copy of the logo source with "presents" turned off):
- Logo brightened with Levels (input white 0.6).
- The glow on the logo layer is set to threshold 45, radius 35, intensity 0.9, based on colour.
- A "Soft glow (white halo)" layer sits under it: Levels (keeps the bright letters only), alpha from luminance, white fill, blur 12 x3, at 55% of the logo's opacity.
- The cut-on strobe (0,100,25,100) is kept. The steady flicker after it is down from 0-18% to 0-6%, so it doesn't look like it's fading.
- Rendered to Openers/Neverywhere_Opener_9x16_v03_alpha_glow.mov (ProRes 4444 with alpha, 12 MB, 97.6% clear) on the G-DRIVE and in the repo.
- Known look: the logo's semi-clear plate picks up a little of the halo, so it reads slightly frosted.

**House look, calmer** (all 5 comps): Colour fringe 60→25%, Fringe offset 2→1 px, Wiggle 0.5→0.25 px. Grain unchanged at 8.
- Exported L3_9x16/16x9_v11, SongTitle_9x16/16x9_v05, FullSet_9x16_v03.
- Sheet: review/media/O1_opener_glow.jpg (O1/O2 opener, G1/G2 lower third).

Next action: Ty reviews O1 sheet; push when he says | Still unverified: in Premiere (UNTESTED, needs real press)

## 2026-12-17 Lower third v12: role 20% smaller
Ty: "We need the bottom word to be about 20% smaller." Role font size 82 → 65.6 in NW_L3_9x16 and NW_L3_16x9 (font size, not layer scale, so the role's mask box follows the text). Right edge still lines up with the name. Exported L3_9x16_v12 and L3_16x9_v12. Sheet: review/media/R1_role_smaller.jpg. UNTESTED, needs real press in Premiere.

## 2026-12-17 VHS look on every MOGRT: L3 v13, Song v06, Full Set v04
Ty: "make sure now that the song title and the full set also have this texturing that we have, that we locked in for the lower thirds. Apply it across, and then re-export these mogarts."
- The locked texture is Ty's "ADJ - VHS" adjustment layer (Noise HLS + Universe VHS + Universe RGB Separation), which he pasted into NW_L3_9x16. Copied it to NW_L3_16x9, both song titles and Full Set (1920x1080 solids in the 16x9 comps). "ADJ - scan lines 03" has no effects, so it wasn't copied.
- Found: Universe VHS fills the whole frame, so L3 9x16 v12 was fully opaque and would cover the footage in Premiere (sheet T1). Fixed in all five with a top layer "Restore transparency (after VHS)": Shift Channels (alpha from luminance) + Levels (alpha input black 0.05, white 0.45). Frames now 1-4% covered. Full Set: when its Black background box is ticked, the restore step switches off.
- Trade-offs: dark parts (drop shadows) go see-through; a few faint VHS tape lines show over footage.
- Needs Universe (Maxon) installed on any Mac that plays these in Premiere.
- Sheets: review/media/T1_vhs_transparency.jpg, T2_vhs_everywhere.jpg. UNTESTED, needs real press in Premiere.
- 2026-12-17 Ty on the work computer: v12 in Premiere showed footage through it ("I could see the transparency ... There was no black screen"). Two possible reasons, not checked: Premiere drew it differently from the AE render, or Universe isn't installed there so the VHS layer did not render.
