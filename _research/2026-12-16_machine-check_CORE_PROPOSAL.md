# Proposal: move the which-computer check into harness-core (not done yet)

Ty, 2026-12-16: "These types of global control, like which computer we're on, I would love that to be pushed up to the Harness core once we fully set it up, because that could start to become messy, and it could cause conflicts and duplicates."

**Built here first** (prove one small piece): `_machine/machines.json` + `_tools/which_machine.py` + two hooks. Once Ty has used it on both Macs:
1. Move the script to harness-core `scripts/which_machine.py` (`hc-machine`), its hooks into the core's `hooks.json`, reading `machines` and `job_words` from each project's `.claude/harness.json` (one `machines` list could live in the core, since every harness runs on the same two Macs; job words stay per project).
2. Fold in the Motion Library's own check (`_machine/spotify_sort.py` `is_work_machine()` reads `page_links.local.json` "_label") so there is one way to know the machine.
3. The `send-to-other-mac` skill and the top question ("Mac Studio job or work computer job?") then come from the core for every harness.
4. Remove the local copies here in the same change (no duplicates).
