#!/usr/bin/env python3
"""MOGRT export gate (retro 2026-12-17, P3; Ty asked for a self-improving MOGRT loop).

Reads each .mogrt's definition.json (no After Effects needed) and, when given, a
rendered frame with alpha. Exit 1 if any check fails.

  python3 _tools/mogrt_gate.py <file.mogrt> [more.mogrt] [--frame file.mogrt=frame.png]

Checks
  FAIL  blank text default        a text field whose default is empty (Premiere shows nothing)
  FAIL  covered frame             --frame PNG more than 15% non-transparent (a texture filled the frame)
  WARN  plugin effect             usedEffects outside After Effects' own (needs that plugin on every Mac)
  WARN  too many controls         more than 8 editable controls (Ty's MOGRTs have 3 to 6)
  WARN  no Position / no Scale    Ty, 2026-12-17: Position and Scale from the middle on every MOGRT
  WARN  no notes field            Ty's MOGRTs end with a Notes field saying how to use them
Each new failure seen in a real build becomes a new check here (see .claude/skills/mogrt-build).
"""
import json, sys, zipfile

TYPES = {1: "checkbox", 2: "slider", 4: "colour", 5: "point", 6: "text", 8: "note",
         9: "scale", 10: "group", 13: "menu", 14: "media"}
COVER_MAX = 0.15


def name_of(c):
    ui = c.get("uiName", {})
    if isinstance(ui, dict):
        db = ui.get("strDB") or [{}]
        return db[0].get("str", "")
    return str(ui or "")


def text_of(v):
    if isinstance(v, dict) and "strDB" in v:
        return (v["strDB"] or [{}])[0].get("str", "")
    return v


def coverage(png):
    from PIL import Image
    im = Image.open(png)
    if im.mode != "RGBA":
        return None
    h = im.split()[-1].histogram()
    return 1 - h[0] / float(sum(h))


def check(path, frame=None):
    out = []
    with zipfile.ZipFile(path) as z:
        d = json.loads(z.read("definition.json"))
    ctrls = d.get("clientControls", [])
    edit = [c for c in ctrls if c.get("type") not in (8, 10)]
    names = [name_of(c).lower() for c in ctrls]
    for c in ctrls:
        if c.get("type") == 6 and not str(text_of(c.get("value"))).strip():
            out.append(("FAIL", "blank text default: '%s'" % name_of(c)))
    plugins = [e for e in d.get("usedEffects", []) if not e.startswith("ADBE ")]
    if plugins:
        out.append(("WARN", "plugin effects: " + ", ".join(plugins)))
    if len(edit) > 8:
        out.append(("WARN", "%d controls (Ty's MOGRTs have 3 to 6)" % len(edit)))
    if not any("position" in n for n in names):
        out.append(("WARN", "no Position control"))
    if not any("scale" in n or "size" in n for n in names):
        out.append(("WARN", "no Scale control"))
    if not any(c.get("type") == 8 or "note" in name_of(c).lower() for c in ctrls):
        out.append(("WARN", "no notes field"))
    if frame:
        cov = coverage(frame)
        if cov is None:
            out.append(("FAIL", "frame has no alpha channel: %s" % frame))
        elif cov > COVER_MAX:
            out.append(("FAIL", "frame %.0f%% covered (max %d%%): a texture may be filling the frame"
                        % (cov * 100, COVER_MAX * 100)))
        else:
            out.append(("PASS", "frame %.1f%% covered" % (cov * 100)))
    listing = ", ".join("%s (%s)" % (name_of(c), TYPES.get(c.get("type"), c.get("type"))) for c in ctrls)
    return out, listing


def main(argv):
    frames, files = {}, []
    i = 0
    while i < len(argv):
        if argv[i] == "--frame":
            k, v = argv[i + 1].split("=", 1)
            frames[k] = v
            i += 2
        else:
            files.append(argv[i])
            i += 1
    if not files:
        print(__doc__)
        return 2
    bad = False
    for f in files:
        res, listing = check(f, frames.get(f))
        print("\n" + f.split("/")[-1])
        print("  controls: " + listing)
        for level, msg in res or [("PASS", "all checks")]:
            print("  %-4s %s" % (level, msg))
            bad = bad or level == "FAIL"
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
