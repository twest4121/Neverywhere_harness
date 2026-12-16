# Project scan: how the Neverywhere edits are set up (2026-12-16)

Read-only scan for the style guide. I did **not** open After Effects or Premiere. I copied each project to a temp folder and read the copy with scripts. No project on the G-DRIVE was opened, saved or relinked.

> **⚠ Assumptions need your eyes**
> 1. I used the newest real project for each show and skipped the Auto-Save copies: `Neverywhere_Telescreens_TW_1.prproj`, `Neverywhere_Coulou_TW_1.prproj` and `Neverywhere_Kevin Holliday 02_TW_1.prproj`. **Decision:** are those the right "master" projects?
> 2. Text sizes and colours in **After Effects** are now read (see "Type specs from After Effects" below). **Premiere** text sizes and colours are still unread: Premiere can't be scripted from here, and I didn't open it. **Decision:** is reading Premiere text from screenshots of the finals good enough?
> 3. ~~Is colour done in Resolve?~~ **Settled (Ty, 2026-12-16):** "I do grade in Resolve… It's on my work computer… That's where those files live."
> 4. The Coulou, Kevin Holliday and Syte `.aep` files are all exactly 8,409,401 bytes and contain the same 34 comps. They look like one shared starter template (from "RDT-Master-Editing Techniques") that was never changed for those shows. **Decision:** should this become the official Neverywhere AE starter?

## Fonts

| Font | Where it's used | Installed on the Mac | Source files |
|---|---|---|---|
| **Perandory** (Semi Condensed) | Main title and display type: Telescreens titles and lower thirds (7 text layers), Coulou title (2), the Title Card / End Card AE project | All three weights since 2026-12-16 (Ty's OK): `PerandorySemiCondensed.otf`, plus `Perandory-Regular.otf` and `Perandory-Condensed.otf`, copied into `~/Library/Fonts` | Neverywhere shared drive (Google Drive) → `Fonts/Perandory-Display-Type/`: Regular, Condensed, Semi-Condensed `.otf` files and web fonts. **Regular and Condensed are not installed.** |
| **Gilroy** (Light, ExtraBold, SemiBold) | Coulou: one text layer in Gilroy-Light | Yes: Light, ExtraBold, SemiBold | Shared drive → `Fonts/gilroy-font/Gilroy-FREE` |
| Helvetica and Helvetica-Bold | Telescreens credits roll (names and roles) | System font | n/a |
| Bodoni 72 Oldstyle (BodoniSvtyTwoOSITCTT-Book) | Telescreens: 2 text layers; also in End Card 01 | System font | n/a |
| Quotex | `Neverywhere_bby/.../Brand Assets/Quotex.otf`; mentioned in the Title Card / End Card AE files | Not installed | G-DRIVE (bby show only) |
| CircularSpotifyText, SpotifyMix | Only inside the Title Card / End Card AE files, which were copied over from Spotify templates | n/a | Not Neverywhere fonts. Clean these out. |

Example words on screen (Telescreens): "neverywhere.co", "acoustic set", "(Live Acoustic)", "from the loft", "How did Preacher come to be?". Credits: Director & Editor, Artist Relations & Programming, Creative Director & Producer, Photographer, Videographers. Coulou: "coulou", "Meditations".

## Premiere: sequences per show

None of the three projects uses multicam; every show is cut by hand on stacked tracks. Lumetri is used on clips, but no LUT or Look file is loaded in Lumetri (the LUT fields are empty).

**Telescreens** (`Neverywhere_Telescreens_TW_1.prproj`)

| Sequence | Size | fps | Length | Video / audio tracks |
|---|---|---|---|---|
| Telescreens_Full Show_Final | 1920×1080 | 23.976 | 33:00 | 6 / 4 |
| full show_opening / _openiong 02 | 1920×1080 | 23.976 | 0:08 / 0:12 | 4–6 / 1 |
| Telescreens_Nothing Cutdown_9x16 (+_02, Final 02/03 (Resolve)) | 1080×1920 | 30 | 4:49 → 0:58 | 4–6 / 4–7 |
| Telescreens_Baby Cutdown (+BACKUP, (Resolve)) | 1080×1920 | 30 | 0:33 | 4–5 / 4–6 |
| Telescreens_9x16_social | 1080×1920 | 23.976 | 0:18 | 3 / 4 |
| Telescreens_9x16_extras | 1920×1080 | 23.976 | 0:45 | 5 / 5 |
| Telescreens_Bruce Stringsteen | 1920×1080 | 23.976 | 1:26 | 3 / 4 |
| preacher final version | 720×1280 | 30 | 1:47 | 4 / 3 |
| interview (Resolve) / interview_telescreens | 1080×1920 / 2160×3840 | 30 / 23.976 | 20:34 / 0:36 | 2–3 / 1–3 |
| Graphics sequences: L3_Nothing title, L3_telescreens_, neverywhere presents, fullshow, acoustic set, image stack, photostack 03 | 1080×1920 | 30 | 1–11 s each | 2–6 / 1 |

**Coulou** (`Neverywhere_Coulou_TW_1.prproj`)

| Sequence | Size | fps | Length | Video / audio tracks |
|---|---|---|---|---|
| coulou_showtime 01 | 1920×1080 | 23.976 | 55:51 | 8 / 7 |
| coulou_showtime_test | 3840×2160 | 23.976 | 56:21 | 3 / 3 |
| coulou_social_01 / 02 / 03 | 1080×1920 | 30 | 1:27 / 1:20 / 1:31 | 6 / 3 / 9 video, 4–5 audio |
| interview_full | 2160×3840 | 23.976 | 18:33 | 3 / 3 |
| Nested Sequence 02 | 3840×2160 | 23.976 | 0:13 | 7 / 1 |

**Kevin Holliday** (`Neverywhere_Kevin Holliday 02_TW_1.prproj`): only "kevin showtime" (3840×2160, 23.976 fps, 30:32, 3 video / 3 audio tracks), with one video clip. This edit has barely started. A separate `KH interview.prproj` is 720×1280 and uses `Neverywehre_L3s.aegraphic`.

**The house pattern so far**
- Full show: 16:9 at 23.976 fps.
- Socials and cutdowns: 9:16 (1080×1920) at 30 fps.
- Interviews: shot vertical in 4K (2160×3840).
- Each project has a `_Sequences` bin, and proxies sit in `Proxies` folders next to the footage.
- Footage bins follow the camera operator: "Mara selects_horiz", "Nick selects_vert", "Talent Showtime", "Talent B-roll", "Crowd selects", "B roll Selects", "Opening".
- Adjustment layers are used on full shows and some socials (19 in Telescreens, 8 in Coulou).
- Telescreens links to its AE project through Dynamic Link ("Neverywhere_Telescreens_TW_1 Linked Comp 01–03").
- Sound effects come from `/Volumes/Working/Video Assets/Sound Effects` (Hits/Impacts, Whooshes, Camera clicks, Risers, Transitions) and from an old Wrapped 2024 SFX folder. These sit outside the Neverywhere drive, so the projects break without them.

**Effects in use (Premiere)**
- Lumetri, Warp Stabilizer, Gaussian Blur, Crop, Masks, Cross Dissolve, Custom Fade.
- Plugins:
  - Red Giant Universe: Stylize Analog, VHS, VHS Transition, Chromatic Aberration, Exposure Blur, Unmult
  - Sapphire: S_Flicker, S_Shake, S_FilmDamage
  - Magic Bullet Film
  - Impact: Dissolve, VHS Damage, Flash, Directional Blur
  - Twixtor Lite (Telescreens)

## After Effects

- **Show projects**
  - Telescreens has 83 comps: the template comps plus "Photo Grid_Loose", "Photo Rush", "gabbyPhotorush 01", "StarsSpin", "Env Layer_Stars", and Dynamic Link comps for Telescreens and Sylan Paul.
  - Coulou and Kevin Holliday each have the same 34 comps; see assumption 4.
- **Template comps** (in every project):
  - Textures: CRT (OceanSky, WaterUC, WaveCrash), Concrete, grids, Halftone, Marble, Splatter, Bigdot
  - Matte and mask comps: PaperSquare, Frame Down, ShapeMorph
  - "ADJ - Gradient Pulse", "BORDER GLOW", "PC - ELECTRIC_WAVEFORM"
  - Colour palette comps: "Ray - Costa Color Pallete" and "Ray - RedGreenBlack", driven by the "Ray Color 2.0" expression
  - "RDT - Editing Techniques", "Effect Stack Looks" and "Master Textures"
- **Title Card + End Card projects** (Brand Assets/Working Files): 80 comps, mostly 1080×1920 at 24 fps.
  - Intro and title: "MC - Neverywhere Intro", "neverywhere presents 2", "Full Set, Out Now", "acoustic set", "Neverywhere_L3s"
  - Lower thirds: "LowerThird_1/2", "LowerThird_wSubheader", "LowerThirds_All"
  - End cards: "Endcard", "EndCard_Flip Image_Cover", "CTA", "stay tuned for the next", "End Card_Bug", "Partnership Lockup Bugs"
  - Animated frames: "AnimaFrames" in 1×1 and 9×16
- **Comp sizes:** 1920×1080, 1080×1920, 1080×1080 and 1080×1350.
- **Frame rates:** a mix of 24, 23.976, 59.94 and 30. There's no single house rate in AE yet.
- **Expressions:** wiggle (camera-shake style), `loopOut()`, auto-fit-to-comp scaling (`thisComp.width/1920`), and colours driven from an "Expression Controls" layer.
- **Texture and footage library inside the AE projects:**
  - 16mm frame and perforation overlay, halftone and big-dot textures
  - Papers: Butchers-Paper, Fibre-Board, Wrinkled Brown/White Paper, PaperRip
  - Concrete, splatter, CRT shapes, ocean clips, DISP_MAP
- **Leftovers from Spotify work:** Spotify logo PNGs, "Spotify_Social_MotionLayout_9x16_v1.psd", "Spotify_Social25_Endcards.aep", "Spotify_Social_DynamicCaptions_01.aegraphic" (in Sylan Paul), Circular and SpotifyMix fonts, and "Ray - Spotify All Colors". **These must be removed before anything becomes an official Neverywhere template.**

## LUTs (12 `.cube` files)

- `Brand Assets/LUTs/`: Neverywhere_LogtoRec709_basic, _basic_02, and _interveiw…interview_test
- `Neverywhere_Coulou/04 Assets/Brand Assets/`: Neverywhere_LogtoRec709_Nick Cam, and Neverywhere_ty cam_2.test 01
- `Neverywhere/Neverywhere_Telescreens/04 Assets/LUTs/`: lut01_1.Telescreens_Full Show-01, lut01_29.showtime_telescreenes, lut01_5.jackson_slomo 06, and lut02_JackCam…jackson_slomo 04
- `Neverywhere/Neverywhere_bby/LUT/`: bby_main_01_1.C5854, bby_main_02_33.postshow_bandphotos, and bby_showtime_1.bby_Showtime02

The pattern: a basic Log→Rec709 LUT for each camera operator, plus a "showtime" grade for each show. The Premiere projects don't load any of these LUTs, which points to Resolve doing the grade (assumption 3).

## Brand Assets: names only

- **L3s:** Neverywehre_L3s.mogrt, TiaHo_L3s.mov, telescreens_L3s.mov. Note that "Neverywehre" is misspelled in the file name.
- **Title Card Anima:** Full Set, Out Now.mov; neverywhere presents_01–04.mov; neverywhere presents_final.mov; neverywhere presents_final 02.mov

## What this means for the style guide

1. **Type:** Perandory Semi Condensed is the headline font. Gilroy is the likely partner font (currently used once). Credits are set in Helvetica.
2. **Formats:** full show in 16:9 at 23.976 fps; socials and cutdowns in 9:16 at 30 fps.
3. **Look:** analog and tactile. Film damage, VHS, halftone, paper and CRT textures, flicker, a 16mm frame overlay, and wiggle shake. This fits "raw, intimate, homegrown, with a touch of polish".
4. **Graphics kit to formalise:**
   - Packaging: "neverywhere presents" open, "Full Set, Out Now" card, end card and CTA, partner lockup bug
   - Text: "acoustic set" and title cards, lower thirds (one .mogrt so far)
5. **To clean up:** the Spotify leftovers, the outside sound-effects paths, one Perandory version installed out of three, and colour work spread across Resolve with no `.drp` files on the drive.

## Post Haste folder template

- **Live template:** `~/Library/Application Support/Digital Rebellion/Post Haste/Templates/Neverywhere_PP_AE.pht`. It's selected as Post Haste's current template, and new project folders are named after the "Project Name" field.
- **Copy:** `~/Downloads/PostHaste_Transfer/Application Support - Post Haste/Templates/`, plus `PostHaste_Transfer.zip`. These hold the same templates.
- **Other custom templates:** Custom_PP_AE, Custom_PP and Custom_Footage. They use generic footage bins (City, Crowd, Establishing, Macros, Nature, Product, Talent). Post Haste's built-in Video Editing, Motion Graphics, VFX, Photography and Web Design templates are also there.
- **Last use** (from Post Haste's log, 2026-11-17): it created `Neverywhere_Syte`. Note the log path is `/Volumes/G-DRIVE PROJECT/Personal Projects/Neverywhere/…`, without the "Neverywhere Series" level. Either the folder was renamed since, or the template points at an old location.

Folder tree that `Neverywhere_PP_AE` creates (names only):

```
01 Project Files/
  01 Premiere Pro/  Template_TW_1.prproj (7 KB, empty)  + Adobe Premiere Pro Auto-Save/ (one old auto-save, 2026-01-28)
  02 After Effects/ [template]_TW.aep (8,409,401 bytes)
02 Footage/
  A-Cam  B-Roll  B-roll_selects  Crowd_selects  Fabi_camcorder  Mara Cam  Mara_selects
  Nick Cam  Nick_slects  Opening  Talent  Showtime  Talent_B-roll
03 Exports/  01 Tests  02 Finals
04 Assets/   Brand Assets  Photo_Video  Spotify Assets
05 Audio/
```

**This settles where the shared AE starter comes from (assumption 4):** the template's `[template]_TW.aep` is exactly 8,409,401 bytes. Coulou, Kevin Holliday and Syte were all built from it, which is why their AE projects are identical. The Premiere template is the same 7 KB empty project that Syte still has.

**Worth fixing in the template:**
1. It copies an old Premiere Auto-Save file into every new show.
2. Typos: "Nick_slects" and "Talent  Showtime" (with two spaces).
3. It has a "Spotify Assets" folder.
4. Mara, Nick, Fabi and A-Cam are named in the footage bins. Those names will change as the crew changes, so the bins may be better named by camera role.

## Type specs from After Effects (opened in the app, 2026-12-16)

How I did it: with Ty's OK, I opened the **scratch copies** of the projects in After Effects 2027, not the G-DRIVE files. Opening an older project makes AE treat it as a new, untitled one, so nothing could be saved over a real file. I closed each with "don't save". The originals on the drive kept their dates and sizes. I didn't relink anything.

- **Telescreens `.aep`**: 83 comps and 617 layers, but **no text layers at all**. It's all footage and shape layers: photo rush and grid, Super8 + footage, textures, stars. Its text lives in Premiere and in the Title Card / End Card project.
- **Coulou `.aep`**: no text layers; it's the untouched starter template.
- **Title Card + End Card `.aep`** (`Brand Assets/Working Files/Nevery_TT and Endcard.aep`): 20 text layers.

| Graphic (comp) | Comp | Font | Size | Tracking | Leading | Colour | Extras |
|---|---|---|---|---|---|---|---|
| **Neverywhere presents** | 1920×1080 @ 23.976 | Perandory-SemiCondensed, stacked over a Bodoni 72 copy of the same words | 78 | 0 | 208 | Off-white #E6E6E6 (Bodoni copy white) | 5–6 text animators; Deep Glow + S_Flicker on the Bodoni layer |
| **Full Set, Out Now** | 1080×1920 @ 30 | Perandory-SemiCondensed, one word per layer (FULL / SET, then OUT / NOW) | 43 and 49 | 0 | 33 | White | Words stacked tight and centred, all caps |
| **Lower third: Neverywhere_L3s** | 1080×1920 @ 23.976 | Name: Perandory-SemiCondensed, all caps. Role ("ARTIST"): Helvetica-Light | 140 / 82 | 20 / 0 | 33 | White | Drop shadow; thin rule under the name; role sits right-aligned under it; "Style Controls" layer |
| End card / CTA: "neverywhere.fm", "hang", "stay tuned for the next" | 1920×1080 @ 23.976 | Quotex | 72 / 320 / 74 | 0 | 59–354 | White | Plain cards |
| End card flip cover: "song title: sshhh", "Artists: bby" | 1920×1080 @ 24 | Quotex | 59 | -25 | 64 | White | 2 animators |
| Spotify leftovers: LowerThird_1/2, LowerThird_wSubheader ("Lola Brooke", "Baby Tate", "EQUAL AMBASSADOR"), "Now on Spotify", "Only on", Partnership Lockup | 1080×1080 and 1080×1920 @ 24 | CircularSpotifyText, SpotifyMix | 37–90 | -40 to 0 | 47–90 | White, Spotify mint #80D6C2 | **Not Neverywhere. Remove before this becomes a template.** |

What the look boils down to (frames at `scratchpad/frames/*_sheet.png`, not committed):
- White Perandory caps on black, centred and stacked. Small "presents" under a wide "NEVERYWHERE".
- Lower third: name over a hairline rule, with a small sans role tucked under its right end.
- Colour is almost only white or off-white. No brand colour shows up yet apart from the Spotify mint leftovers.
- Quotex shows up on the bby end cards and CTA ("neverywhere.fm"). Is it a second brand font, or a bby-show one-off? **Ty to say.**
- The site handle differs: "neverywhere.co" in the Telescreens credits vs "neverywhere.fm" on the CTA card. **Ty to say which is current.**

Premiere text (from the earlier file read; sizes and colours not read): Perandory-SemiCondensed titles, Gilroy-Light (Coulou), and Helvetica / Helvetica-Bold for the credits roll.
