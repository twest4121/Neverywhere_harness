# Neverywhere style guide · draft 1 (2026-12-16)

Page (for Ty, Fabi, Tia): https://claude.ai/artifact/4MMothKB8wqcu6xbASQT9h
Read from: the Telescreens and Coulou finals, G-DRIVE `Brand Assets/`, the project scan (`_research/2026-12-16_project-scan.md`) and the interview. Nothing on the G-DRIVE was changed. Page source and frames: project files `neverywhere-harness/style-guide/` (frames stay out of git).

> **⚠ Assumptions need your eyes**
> 1. **The signature.** Proposed: "the room, re-lit for each artist, with the boxed bug in every frame" is the one thing Neverywhere owns. Decide: yes, or name another.
> 2. **Show titles.** Telescreens used Helvetica ("Telescreens / Live Acoustic"); Coulou used Perandory ("COULOU / MEDITATIONS"). Set: Perandory for show titles, Helvetica for song titles. Decide.
> 3. **Bug position.** Top right in every 9:16 and the Telescreens full show; bottom right and bigger in the Coulou full show. Set: top right everywhere. Decide.
> 4. **"Neverywhere presents"** uses a Bodoni 72 copy under Perandory. Kept as the one place a second serif appears. Decide: keep, or Perandory only.
> 5. **Texture.** The finals keep performance footage clean; textures live on the packaging. Written as the rule. Decide.
> 6. **Swatches** are sampled by script from frames, not from a grade. They describe each show's light; they are not brand colours.

## Signature: the room is the brand
Feel (R4.2): raw, intimate, homegrown, a touch of polish, personal. Same Brooklyn loft every show (shelves, framed posters, neon zigzag, plasma ball, audience on the floor), dressed and lit in one colour per artist. Change the light and the set dressing; keep the room's objects in shot.

## Logo
| File (G-DRIVE `Brand Assets/`) | Use |
|---|---|
| `nevery logo_02.png` | Boxed wordmark, white: the bug on picture or black |
| `nevery logo_03.png` | Wordmark, dark: light paper, flyers, merch |
| `nevery logo_04.png` | Hand-drawn N monogram: avatars, stamps, end of credits |
| `nevery logo.png`, `Neverywhere_bug.ai` | Square version and the source |

- The first N is always reversed (И). Never "fix" it.
- The bug sits top right inside the 9:16 safe area on every frame of socials, short edits and full sets: about 25% of frame width on 9:16, 12% on 16:9.
- White only on picture. Never recolour, never fill the box, no shadow heavier than the lower thirds'.
- End cards and "Coming soon" may run the wordmark large, unboxed, centred.

## Type
- **Perandory Semi Condensed** (say it big): all caps, centred, one or two words a line, tight leading, white or #E6E6E6. Show titles, artist names, Full Set / Out Now / Coming Soon, lower-third names. Files: shared Google Drive `Fonts/Perandory-Display-Type/`. Installed on the Mac Studio; the work computer needs it too.
- **Helvetica** (say it plainly): song titles (artist Bold over song Light, centred), lower-third roles (Light, caps), captions (Regular, sentence case, white, no box, two lines max), credits roll.
- Not ours: CircularSpotifyText, SpotifyMix (remove from the AE files). Quotex and Gilroy are open.

| Use | Font | Size (1080 wide) | Tracking / leading | Colour |
|---|---|---|---|---|
| Lower third name | Perandory Semi Condensed, caps | 140 | 20 / 33, hairline rule under | White, soft drop shadow |
| Lower third role | Helvetica Light, caps | 82 | 0, right-aligned under the rule's end | White |
| Full Set / Out Now | Perandory Semi Condensed, one word per line | 43-49 (scaled in comp) | 0 / 33 | White |
| Neverywhere presents | Perandory over a Bodoni 72 copy | 78 | 0 / 208 | #E6E6E6, flicker + glow |
| Song title, captions | Helvetica | not read yet (Premiere) | centred | White |

## Colour
- Graphics: black #000000, off-white #E6E6E6, white. No brand colour in graphics.
- Each show owns its light. Telescreens: #3B1C1A, #754433, #A78A7F (red neon, amber). Coulou: #1D4239, #65867B, #90BCB6 (teal, candles).
- Grade: Log→Rec709 LUT per camera, then one "showtime" grade per show, in Resolve on the work computer. Skin stays natural under any wash.

## Graphics kit (built in AE on the Mac Studio, handed to Premiere as MOGRTs)
| Graphic | Now | Next |
|---|---|---|
| The bug | PNG + .ai | MOGRT with 16:9 and 9:16 positions |
| Neverywhere presents | Rendered .mov | Keep; AE comp "neverywhere presents 2" |
| Show title (artist + subtitle) | Built by hand | Template with artist and subtitle fields |
| Song title | Built by hand in Premiere | MOGRT: artist, song, version |
| Lower third | `Neverywehre_L3s.mogrt` | Rename (typo) |
| Captions | By hand | Premiere caption style |
| Full Set / Out Now / Coming Soon | Rendered .mov | MOGRT with a word list |
| End card | By hand | Template once the site handle is settled; remove the Spotify CTA comps |
| Picture in picture | By hand | Template |
| Three-up stack (9:16) | By hand (Coulou) | Split template |

## Camera and framing
Locked wide from the audience floor with the room in shot; close handheld with shallow focus and the mic in frame; phones in the crowd as part of the story; room details (plasma ball, candles, posters) as cutaways; shoot through plants and candles; whip pans and blur on the hits; interviews with the band on the couch, vertical 4K, shelves behind.

## Texture
Analog and tactile on packaging only (opens, title cards, transitions, end cards, photo rushes): flicker, soft glow, VHS and film damage, Super 8 perforations, halftone, paper, CRT. One texture at a time; flicker + glow is the house pair. Sources: the AE texture comps and `Brand Assets/Film Artifacts`. Plugins: Red Giant Universe, Sapphire, Magic Bullet Film, Impact (the work computer needs the same set).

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
3. The signature (assumption 1).
4. Show titles Perandory, song titles Helvetica (assumption 2)?
5. Bug top right everywhere (assumption 3)?
6. Which "never" looks are right?
7. Is one LUT "the Neverywhere grade", or one per show?
8. Which three graphics become MOGRTs first? Proposed: the bug, the song title, the Full Set / Out Now card.
