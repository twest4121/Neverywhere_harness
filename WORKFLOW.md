# Neverywhere workflow: two computers (Ty, 2026-12-16)

## Top question for every playbook step
**"Should this be a Mac Studio job, or should we do this on the work computer?"**
Ty: "When we're getting ready to do certain steps, we should be baking in our playbooks for this project to have a top question." Every playbook, skill or checklist in this harness opens with it. Answer it from the table below; if a step fits neither row, ask Ty.

## Who does what
| Mac Studio (home; user `tyw`) | Work computer (user `twest`) |
|---|---|
| Build templates and repeated graphics in After Effects: title cards, lower thirds, end cards, "neverywhere presents", "Full Set, Out Now" | Final editing in Premiere |
| Turn them into MOGRTs and graphics for Premiere | Colour in DaVinci Resolve (Resolve is only on the work computer; its project files live there) |
| Style guide, planning, Post Haste template | Final exports |

Ty: "building templates and all here from After Effects. Then we set up all of that stuff, all the repeated graphics and title card moments, and make them into templates that I can use as mogarts and graphics in Premiere Pro… then I will do all the final editing and coloring on my work computer."

Git carries the harness between them (`/send-to-other-mac` in harness-core). Footage stays on the G-DRIVE.

## The wrong-computer flag
- At session start, Claude is told which computer it is on (`_tools/which_machine.py hook-start`).
- On every message, if it names the other computer's job (for example "grade" on the Mac Studio, or "make a template" on the work computer), Claude gets a ⚠ WRONG COMPUTER? flag and asks the top question before doing anything. It flags, it never blocks.
- Check by hand: `python3 _tools/which_machine.py check "<job>"` (exit 2 = wrong computer).
- The machines and job words are in `_machine/machines.json`; add a word there when a job slips past.
- Cloud threads are on neither Mac: they ask the top question and run app work through Remote Control on the right Mac.

UNTESTED, needs real press: the hooks fire in a real session on each Mac.
