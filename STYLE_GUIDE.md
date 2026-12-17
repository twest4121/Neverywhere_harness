# Neverywhere style guide · draft 1.2 (2026-12-16, Ty's answers folded in)

Page (for Ty, Fabi, Tia): https://claude.ai/artifact/4MMothKB8wqcu6xbASQT9h
Read from: the Telescreens and Coulou finals, G-DRIVE `Brand Assets/`, the project scan (`_research/2026-12-16_project-scan.md`) and the interview. Nothing on the G-DRIVE was changed. Page source and frames: project files `neverywhere-harness/style-guide/` (frames stay out of git).

## Settled (Ty, 2026-12-16)
1. **Signature:** the room, re-lit for each artist, with the bug in every frame. Ty: "yes, that is the first signature that we are having here."
2. **Show titles** in Perandory, song titles in Helvetica: yes.
3. **Bug:** top right. Ty: "For the full shows, I like it in the top right. I think sometimes for the full shows, we may move it, but if we move it, it would be in the position of the [Coulou] show" (bottom right, larger).
4. **"Neverywhere presents":** Ty: "I would like that to be in the Perandori font." The Bodoni layer is retired.
5. **Texture:** Ty: "we can have textures on performance as well... we want performance footage from the A camera to feel clean most of the time, but we would like to be able to cut around and add texture to our other cameras and to even the A camera at times if needed."
7. **First MOGRTs:** Ty: "I want to start with the bug, the lower thirds... and the song title, artist, song title. It'd be cool to also do the full set out now card."
8. **LUTs:** Ty: "I have a couple of LUTs that I use that are the base for the A camera, which I will record and send through... I would hope to ultimately lock in a LUT and a style that we're liking for each of our cameras from all of our different shooters."
6. **Colour:** Ty: "we don't really have any color swatches yet, so we're kind of looking at what the frame looks like... all of our text has been white."

## Signature: the room is the brand (settled)
Feel (R4.2): raw, intimate, homegrown, a touch of polish, personal. Same Brooklyn loft every show (shelves, framed posters, neon zigzag, plasma ball, audience on the floor), dressed and lit in one colour per artist. Change the light and the set dressing; keep the room's objects in shot.

## Logo
| File (G-DRIVE `Brand Assets/`) | Use |
|---|---|
| `nevery logo_02.png` | Boxed wordmark, white: the bug on picture or black |
| `nevery logo_03.png` | Wordmark, dark: light paper, flyers, merch |
| `nevery logo_04.png` | Hand-drawn N monogram: avatars, stamps, end of credits |
| `nevery logo.png`, `Neverywhere_bug.ai` | Square version and the source |

- The first N is always reversed (И). Never "fix" it.
- The bug sits top right inside the 9:16 safe area on every frame of socials, short edits and full sets: about 15% of frame width on 16:9 (copied from the Telescreens edit; the MOGRT has a size slider).
- Full sets only: it may move to the Coulou position (bottom right, larger). No other position.
- White only on picture. Never recolour, never fill the box, no shadow heavier than the lower thirds'.
- End cards and "Coming soon" may run the wordmark large, unboxed, centred.

## Type
- **Perandory Semi Condensed** (say it big): all caps, centred, one or two words a line, tight leading, white. "Neverywhere presents", show titles, artist names, Full Set / Out Now / Coming Soon, lower-third names. Files: shared Google Drive `Fonts/Perandory-Display-Type/`. Installed on the Mac Studio; the work computer needs it too.
- **Helvetica** (say it plainly): song titles (artist Bold over song Light, centred), lower-third roles (Light, caps), captions (Regular, sentence case, white, no box, two lines max), credits roll.
- Not ours: CircularSpotifyText, SpotifyMix (remove from the AE files). Quotex and Gilroy are open.

| Use | Font | Size (1080 wide) | Tracking / leading | Colour |
|---|---|---|---|---|
| Lower third name | Perandory Semi Condensed, caps | 140 | 20 / 33, hairline rule under | White, soft drop shadow |
| Lower third role | Helvetica Light, caps | 82 | 0, right-aligned under the rule's end | White |
| Full Set / Out Now | Perandory Semi Condensed, one word per line | 43-49 (scaled in comp) | 0 / 33 | White |
| Neverywhere presents | Perandory Semi Condensed (Bodoni layer retired) | 78 | 0 / 208 | White, flicker + glow |
| Song title, captions | Helvetica | not read yet (Premiere) | centred | White |

## Colour
- No brand swatches. All text is white; black only as a ground for cards.
- The colour is whatever the frame looks like that night: each show's light (Telescreens red and amber, Coulou teal and candles), judged by eye.
<<<<<<< HEAD
- **LUT source of truth** (Ty, 2026-12-16): the organised LUT folder used in the Premiere edit, `/Users/twest/Documents/ty_claude_workspace/Neverywhere_harness/_00 Project Files_TW/LUTS` on the work computer. Not in git yet.
- A camera: hero LUT `Neverywhere_LogtoRec709_basic_02.cube` (Ty, 2026-12-16: "one of the hero [LUTs] I've been using for the Neverywhere show frames"). Resolve 33-point. Lives in `/Library/Application Support/Blackmagic Design/DaVinci Resolve/LUT/TLW_CustomLUTS/` on the work computer; a copy is in G-DRIVE `Brand Assets/LUTs/` (not compared byte for byte). More A-camera LUTs to come. Other cameras: several LUTs in testing; goal is one locked LUT and look per shooter's camera, once every shooter's camera is known.
=======
- A camera: hero LUT `Neverywhere_LogtoRec709_basic_02.cube` (Ty, 2026-12-16: "one of the hero [LUTs] I've been using for the Neverywhere show frames"). Resolve 33-point. Lives in `/Library/Application Support/Blackmagic Design/DaVinci Resolve/LUT/TLW_CustomLUTS/` on the work computer; a copy is in G-DRIVE `Brand Assets/LUTs/` (not compared byte for byte). Ty's organized LUT folder, the LUTs used in the Premiere edit (Ty, 2026-12-16): `_00 Project Files_TW/LUTS` in this repo folder on the work computer (`/Users/twest/Documents/ty_claude_workspace/Neverywhere_harness/_00 Project Files_TW/LUTS`); not in git. More A-camera LUTs to come. Other cameras: several LUTs in testing; goal is one locked LUT and look per shooter's camera, once every shooter's camera is known.
>>>>>>> origin/main
- Per show: a "showtime" grade sets that night's light. All grading in Resolve on the work computer. Skin stays natural.

## Graphics kit (built in AE on the Mac Studio, handed to Premiere as MOGRTs)
First batch built 2026-12-16 in thread "Build first Neverywhere MOGRTs", from `Brand Assets/Neverywhere_Home/Neverywhere_Home_v01.aep`; files in `Brand Assets/MOGRTs/`; review page https://claude.ai/artifact/S4udGs6xpLbtUBMfPD8EHE.

| Graphic | Now | Next |
|---|---|---|
| The bug | **Built, approved:** `Neverywhere_Bug_16x9_v02` (Position: top right or Coulou spot), `Neverywhere_Bug_9x16_v02`; opacity + size sliders | |
| Neverywhere presents | Rendered .mov (has a Bodoni layer) | Rebuild in Perandory only; AE comp "neverywhere presents 2" |
| Show title (artist + subtitle) | Built by hand | Template with artist and subtitle fields |
| Song title | **Built:** `Neverywhere_SongTitle_9x16_v02` (30), `_16x9_v02` (23.976); artist, song, position, Scale, shadow, Texture | |
| Lower third | **Built:** `Neverywhere_L3_9x16_v04`, `_16x9_v04` (23.976); name, role, positions, rule length, Scale, Texture | Replaces `Neverywehre_L3s.mogrt` |
| Captions | By hand | Premiere caption style |
| Full Set / Out Now / Coming Soon | **Built:** `Neverywhere_FullSet_9x16_v01`; four word fields, Scale, black background switch | 16:9 if full shows need it |
| End card | By hand | Template once the site handle is settled; remove the Spotify CTA comps |
| Picture in picture | By hand | Template |
| Three-up stack (9:16) | By hand (Coulou) | Split template |

## Camera and framing
Locked wide from the audience floor with the room in shot; close handheld with shallow focus and the mic in frame; phones in the crowd as part of the story; room details (plasma ball, candles, posters) as cutaways; shoot through plants and candles; whip pans and blur on the hits; interviews with the band on the couch, vertical 4K, shelves behind.

## Camera treatment (draft, from the Syte edit; Ty to approve)
Each camera has its own job and look: A stays clean, the others carry the texture.

| Camera | Treatment | Used for |
|---|---|---|
| A cam, main (Sony FX3) | Clean, on the light. Hero LUT `Neverywhere_LogtoRec709_basic_02.cube`, then the show's grade. Texture only now and then. | Most of the cut |
| B cam | Own nest: Red Giant Universe (VHS, AV Club) + Sapphire (e.g. BlurChroma). **Exact stack and camera to confirm.** | Cutaways |
| Mobile cam (phone, 4K H.264, "Fabi Cam") | "Mobile Super 8 (grain gate)": grain, gate, slight handheld shake, native effects only. Light leak on Multiply + film leader on Overlay over every clip, in the "mobile cam" nest (the full show uses "mobile cam", not "mobile cam Copy 01"). Replaces the 90s VHS / scanline look. | Crowd, POV |

- One nest per camera, so one change reaches every clip from it.
- Export finals from Premiere's Export tab, not Media Encoder (it renders Universe and Sapphire darker and purple).
- Universe and Sapphire are welcome in Premiere looks; they don't travel in MOGRTs or to a Mac without them.

## Texture
Analog and tactile: flicker, soft glow, VHS and film damage, Super 8 perforations, halftone, paper, CRT. On packaging (opens, title cards, transitions, end cards, photo rushes) and on performance: the A camera stays clean most of the time; other cameras, and the A camera when needed, can take texture (started on the most recent edit). The lower third and song title MOGRTs carry a Texture switch (Clean default, T1 VHS, T2 Scanlines; graphic only). One texture at a time on a graphic; flicker + glow is the house pair. Sources: the AE texture comps and `Brand Assets/Film Artifacts`. Plugins: Red Giant Universe, Sapphire, Magic Bullet Film, Impact (the work computer needs the same set).

## Formats
| Output | Size | fps | Length | Sequence name |
|---|---|---|---|---|
| Full set (YouTube) | 1920×1080 | 23.976 | whole show | `<Artist>_Full Show_Final` |
| Hero short edit | 1080×1920 | 30 | 30-45 s | `<Artist>_<Song> Cutdown_9x16` |
| Other short edits (2-3) | 1080×1920 | 30 | up to 90 s | `<Artist>_social_01` |
| Interview | 2160×3840 shot, 1080×1920 out | 23.976 | sound bites | `<Artist>_interview` |
| Trailer / flyer | 1080×1920 | 30 | short | `<Artist>_trailer` |

Build AE graphics at 23.976 for full sets and 30 for socials (today the comps mix 24, 23.976, 30 and 59.94).

## Hero short edit
0 s: the music, no sting, no black. By 2 s: song title on the artist's face shot; bug from frame one. Middle: close, handheld, phones, one wide of the room. Last 3 s: Full Set / Out Now / Coming Soon in Perandory, then the end card.

## It never looks like (unconfirmed, from the competitor research)
A corporate studio, a club livestream, an empty colour box, a hype reel, visible ads or sponsor walls, bad phone audio, a generic sessions template.

## Which computer
Top question and the table: `WORKFLOW.md`. Graphics, MOGRTs, this guide: Mac Studio. Edit, grade, final exports: work computer.

## Open questions
1. Site handle: neverywhere.co (Telescreens credits, "Coming soon") or neverywhere.fm (Instagram, bby CTA)?
2. Quotex: second brand font, or a bby one-off?
3. Which "never" looks are right?
4. Every shooter's camera (make and model), and any other A-camera LUTs.
