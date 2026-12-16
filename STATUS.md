# Neverywhere harness: status (2026-12-16)

## Where things stand
First batch of MOGRTs built in one After Effects home project, `Brand Assets/Neverywhere_Home/Neverywhere_Home_v01.aep` on the G-DRIVE. Ty reviews each block on the review page: https://claude.ai/artifact/S4udGs6xpLbtUBMfPD8EHE (source `review/index.html`; clips in `review/media/`, kept out of git).

| Block | Template files (G-DRIVE `Brand Assets/MOGRTs/`) | State |
|---|---|---|
| 1 Bug | `Neverywhere_Bug_16x9_v02`, `_9x16_v02` (adds Bug size) | Approved (v01); v02 adds size |
| 2 Lower third | `Neverywhere_L3_9x16_v05`, `_16x9_v05`: name, role and line share one right edge; fields open as "Artist Name" / "ROLE"; auto-fit; Texture switch | Waiting on Ty: test in Premiere (UNTESTED, needs real press) |
| 3 Song title | `Neverywhere_SongTitle_9x16_v01`, `_16x9_v01` | Waiting on Ty |
| 4 Full Set / Out Now | `Neverywhere_FullSet_9x16_v01` | Waiting on Ty |
| Texture looks | Texture switch (Clean, T1, T2) in L3 v05 and SongTitle v02 | Waiting on Ty |

Build details and every choice: `_00 Project Files_TW/MOGRT_BUILD_LOG.md`.

## Untested (UNTESTED, needs real press)
- None of the templates has been dragged into Premiere yet. Steps: open a 9:16 30 fps and a 16:9 23.976 sequence, drag each .mogrt in from the Essential Graphics panel, change every control (text fields, Scale at 70 and 140, Position, Bug size, Soft shadow, Black background), then play it through.
- The house texture files live on the Working drive, which wasn't mounted, so the texture test uses native AE effects.

## Next, in order (wait for Ty's go)
1. Ty's verdicts on Song title, Full Set and the texture pick, then apply the notes.
2. Add the picked texture as an on/off switch in the lower third.
3. Decide whether Full Set / Out Now needs a 16:9 version.
