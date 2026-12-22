# SYTE v3 final: retro (2026-12-22)

Builds on `2026-12-21_project_retro.md` (P1–P13). Live doc: https://claude.ai/artifact/46Cu8GD3Kp3RqbLFF9jS6Y

## What we delivered

The final show is `_Output/Finals/Neverywhere_syte_full show_v3_FINAL.mp4`: 48:16, all supers on, the artist's cut made, -14 LUFS audio. Ty uploaded it.

| Item | Where | Notes |
| --- | --- | --- |
| Final show | `_Output/Finals/…v3_FINAL.mp4` | Backing-tracks talk cut, 13 song titles, Yours For Life sync fix, 3 stray-frame gaps and the logo tail fixed |
| Fabi's six clean clips | `_Output/Fabi Clean Selects/Audio -14 LUFS/` | 33–44 s each, no text or logo, -14 LUFS |
| Premiere sequences | `syte full cutdown.prproj` | Original kept untouched as the backup; v3 is the working copy; CLEAN copy for Fabi |
| Superseded files | `_Output/Finals/` | `v3.mp4` (loud, old picture), `v3_audio -14 LUFS.mp4` (old picture), `v3_FINAL_cancelled partial render.mp4` (3 min) |

## What went well

- **Backup first.** Every change went into a copy (v3, its own nest copies, the CLEAN copy). The original sequence was never touched.
- **Patching beat re-rendering.** The full Premiere re-export was at about 4% after 25 minutes. Swapping only the changed frames into the earlier export took about 25 minutes total, and a frame-by-frame comparison proved nothing else moved: 69,454 frames, same audio length.
- **Audio without a re-export.** The mix (-8 LUFS, true peaks +1.7 dB) was lowered to -14 LUFS by rewriting only the sound (ffmpeg two-pass linear loudnorm, video stream copied).
- **Short test renders as proof.** One-second renders around each fix showed the change before anything was called done, and one of them caught the hidden titles.

## What went wrong and why

| Problem | Why it happened | Cost |
| --- | --- | --- |
| The first v3 review passed it; the style guide thread found 3 stray-frame gaps and a short logo | Claude sampled 14 frames instead of scanning every cut | A second review and a re-export |
| Ty's messages waited while exports ran, including two asking whether it was still working | A long render held Claude's turn; no status was posted before starting it | Ty was left guessing for about 30 minutes |
| Song titles and the opener were hidden in v3 without anyone choosing that | Hiding tracks for Fabi's CLEAN copy leaked back into v3 | Caught by a test render; a re-export would have shipped with no titles |
| The full re-export crawled | Unknown. Heavy effects in the nests are likely; Ty suspected the cache | Cancelled after 27 minutes |
| Ty nearly uploaded the wrong file | Four similar names in `Finals` | Caught just before the upload |
| The 6 clips first went out with loud audio | Claude missed Ty's audio message while exporting | A second pass on all six |
| The template swap was blocked twice on the work computer | Auto mode, then the sandbox | Waited for a third approval |

## Proposals (Ty approved all six, 2026-12-22; applied in WORKFLOW.md)

- [x] **P14 Review every cut, not samples.** Scan the export for every cut, grab frames on both sides of each, and flag any frame from a camera that shouldn't show there. Check that every graphic runs its full length.
- [x] **P15 Never block on a long render.** Start long exports in the background, post status first, and answer messages while they run.
- [x] **P16 Check track visibility before every export.** Read the hide state of every track in the sequence being exported, and test-render one title, because hiding tracks in a copy can leak back.
- [x] **P17 Fixes after a long export: patch, don't re-render.** Render only the changed seconds and swap them in by frame number, then verify the frame count and audio against the earlier export.
- [x] **P18 Set loudness in the timeline.** Target -14 LUFS / -1 dBTP on the mix in Premiere so every export comes out right without an extra pass.
- [x] **P19 One FINAL file, the rest archived.** When a final is made, move superseded versions into `Finals/_superseded` so only one candidate is left to upload.
