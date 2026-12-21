# Handoff checklist: sending the Syte project to Fabi (2026-12-21, approved with the retro)

Draft from the retro. Nothing here has been run. Work computer job (the Premiere project and footage live there).
Fabi's job: find 9x16 social cutdowns. Ty: Fabi needs a clean slate, "no supers to select from".

## 0. Decide what Fabi gets
- [ ] **The clean export** (v3 duplicated, song titles and opening title off, exported from Premiere's Export tab). Easiest way to pick moments: one file, plays anywhere. Being made in the Syte thread.
- [ ] **The Premiere project too?** Only if Fabi will cut from the multicam angles. Then do steps 1-8.
- Open question for Ty: in the clean version, do the two lower thirds (0:11, 0:26) and the bug (top right, whole show) also come off? The Syte thread asked; Ty named only the song titles and the opening title.

## 1. Media and drives
- [ ] Run `Handoff Check PP.jsx` (harness-core Premiere module) on the sequences being sent, and send its report with the project.
- [ ] The Syte footage is on the **Working** drive (`/Volumes/Working/Personal Projects/Neverywhere Series/SYTE/...`), not the G-DRIVE. Either Fabi mounts a drive with the same name and folders, or use Premiere's File > Project Manager > "Collect Files and Copy to New Location" for the sequences Fabi needs only (exclude unused clips).
- [ ] Offline check: in the Project panel, look for any offline item. "Clip #80.mp4" pointed at Fabi's Downloads on 12-16 (20 uses on V2) and showed online on 12-17. Check again before sending.
- [ ] Light leak and leader files (4K ProRes, used in the mobile cam nests) come from the video asset bank, not the show folder: make sure they're collected.
- [ ] Proxies: Excalibur proxies sit in `_Proxies` next to `_Footage`. Send them so 4K plays smoothly on Fabi's Mac; Fabi toggles proxies on in the Program monitor.

## 2. Which sequence
- [ ] Send "Neverywhere_syte_full show v3 artist notes" (and Fabi's clean copy). v3 uses its own nests "mobile cam v3 sync" and "mobile cam Copy 01 v3 sync"; the original sequence uses the old nests. Tell Fabi which is which.
- [ ] Each cutdown gets its own sequence: 9x16, 30 fps (style guide), named `Syte_9x16_<song or moment>_v01`.

## 3. Plugins
- [ ] The B cam and mobile cam nests use **Red Giant Universe** (AV Club, VHS) and **Sapphire** (Scan Lines, Blur Chroma); about 90 of each. Without them on Fabi's Mac those shots look different or show missing-effect warnings.
- [ ] The final MOGRTs (L3 v13, Song v06, Full Set v04) carry the Universe VHS texture, so they need Universe too.
- [ ] If Fabi doesn't have both: flatten the two nests to ProRes first (retro P4), or Fabi cuts from the clean export only.

## 4. Fonts
- [ ] **Perandory Semi Condensed** (opener, Full Set card) and **Helvetica** Bold + Light (song titles, credits). Perandory is on the Neverywhere shared Google Drive; check the licence covers Fabi's Mac.

## 5. MOGRTs (only if Fabi adds supers)
- [ ] Install only the finals, 9x16 versions: Bug v02, Lower third v13, Song title v06, Full Set v04, plus opener v03 (alpha .mov). Repo: `Neverywhere_harness/_00 Project Files_TW/MOGRTs` and `/Openers`. Drag each .mogrt onto Essential Graphics > Browse.
- [ ] Don't send older versions.

## 6. LUTs
- [ ] The A cam hero LUT is `Neverywhere_LogtoRec709_basic_02.cube`, from `_00 Project Files_TW/LUTS` on the work computer (not in git). Send the LUTS folder. After Fabi opens the project, check a Lumetri on an A cam clip still shows the LUT (UNTESTED whether Premiere keeps it when the file path is missing).

## 7. Premiere version
- [ ] Fabi's Premiere must be the same version or newer, or the project won't open.

## 8. Rules to pass on
- [ ] Export from Premiere's Export tab, not Media Encoder or Queue (Media Encoder turned the B cam and mobile cam shots dark and purple).
- [ ] Style guide for socials: bug top right, all text from the final MOGRTs, hero short edit 30-45 s that starts straight into the music, high energy.
- [ ] Nothing gets posted to the Neverywhere Instagram or YouTube unless Ty says so for that post.

## 9. Fabi's receipt check
- [ ] Fabi opens the project, confirms no offline media, plays one B cam and one mobile cam stretch, and sends Ty a screenshot.
