# _tools

Local tools and scripts.

## mogrt_gate.py
Export gate for MOGRTs (retro 2026-12-17): blank text defaults, frame coverage (with `--frame`), plugin effects, control count, Position/Scale, notes field. `python3 _tools/mogrt_gate.py <file.mogrt> --frame <file.mogrt>=<frame.png>`. Exit 1 on a FAIL. Run by the `mogrt-build` skill on every export.
