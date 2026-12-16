#!/usr/bin/env python3
"""Which computer am I on, and is this the right one for the job? (Ty, 2026-12-16)

Ty: "if I'm on my work computer and I do a wrong command, we flag that we're on the work computer.
We should not be doing this job here." Flags, never blocks. Rules: _machine/machines.json.

  python3 _tools/which_machine.py              this machine and its jobs
  python3 _tools/which_machine.py check "<job>" exit 0 right machine / unclear, 2 wrong machine (prints the flag)
  python3 _tools/which_machine.py hook-start   SessionStart hook: tells Claude which machine this is
  python3 _tools/which_machine.py hook-prompt  UserPromptSubmit hook: flags a prompt that names the other machine's job
Env NEVERYWHERE_MACHINE=<id> overrides detection (tests). Standard library only.
"""
import getpass, json, os, re, socket, subprocess, sys
from pathlib import Path

ROOT = Path(os.environ.get("CLAUDE_PROJECT_DIR") or Path(__file__).resolve().parent.parent)
CFG = ROOT / "_machine" / "machines.json"


def load():
    return json.loads(CFG.read_text())


def names():
    host = socket.gethostname().split(".")[0]
    try:
        cn = subprocess.run(["scutil", "--get", "ComputerName"], capture_output=True, text=True, timeout=3).stdout.strip()
    except Exception:
        cn = ""
    return getpass.getuser(), {host.lower(), cn.lower().replace(" ", "-"), cn.lower()} - {""}


def detect(cfg):
    forced = os.environ.get("NEVERYWHERE_MACHINE")
    if forced:
        return forced if forced in cfg["machines"] or forced == "cloud" else None
    if os.environ.get("CLAUDE_CODE_REMOTE_ENVIRONMENT_TYPE", "").startswith("cloud"):
        return "cloud"
    user, hosts = names()
    for mid, m in cfg["machines"].items():
        if user in m["match"].get("users", []) or hosts & {h.lower() for h in m["match"].get("hosts", [])}:
            return mid
    return None


def wrong_for(cfg, here, text):
    """Return (other machine id, matched word) if text names a job that belongs on the other machine."""
    t = text.lower()
    for mid, words in cfg["job_words"].items():
        if mid == here:
            continue
        for w in words:
            if re.search(r"(?<![a-z])" + re.escape(w) + r"(?![a-z])", t):
                return mid, w
    return None


def flag(cfg, here, other, word):
    h, o = cfg["machines"][here]["label"], cfg["machines"][other]["label"]
    return (f"⚠ WRONG COMPUTER? You're on the {h}, and \"{word}\" is a {o} job "
            f"({cfg['machines'][other]['jobs']}) Ask Ty: \"Should this be a {cfg['machines']['mac-studio']['label']} job "
            f"or a {cfg['machines']['work']['label']} job?\" before doing it here.")


def main():
    cfg = load()
    here = detect(cfg)
    cmd = sys.argv[1] if len(sys.argv) > 1 else "show"
    if cmd == "hook-prompt":
        try:
            prompt = json.load(sys.stdin).get("prompt", "")
        except Exception:
            prompt = ""
        if here and here != "cloud" and (w := wrong_for(cfg, here, prompt)):
            print(json.dumps({"hookSpecificOutput": {"hookEventName": "UserPromptSubmit", "additionalContext": flag(cfg, here, *w)}}))
        return 0
    if cmd == "hook-start":
        if here == "cloud":
            msg = ("This session is in the cloud, not on either Mac. Before any job that needs After Effects, Premiere or Resolve, ask Ty: "
                   "\"Should this be a Mac Studio job or a work computer job?\" and run it there (Remote Control on that Mac).")
        elif here:
            m = cfg["machines"][here]
            msg = f"This session is on the {m['label']}. Jobs here: {m['jobs']}"
        else:
            u, hs = names()
            msg = f"Unknown computer (user {u}, host {', '.join(sorted(hs))}): not in _machine/machines.json. Ask Ty which computer this is before any build, edit or colour job."
        print(json.dumps({"hookSpecificOutput": {"hookEventName": "SessionStart", "additionalContext": msg}}))
        return 0
    if cmd == "check":
        job = " ".join(sys.argv[2:])
        if not here or here == "cloud":
            print("Not on either Mac: ask Ty \"Should this be a Mac Studio job or a work computer job?\"")
            return 0
        w = wrong_for(cfg, here, job)
        if w:
            print(flag(cfg, here, *w))
            return 2
        print(f"OK on the {cfg['machines'][here]['label']}.")
        return 0
    if here == "cloud":
        print("Cloud session (not on either Mac).")
    elif here:
        m = cfg["machines"][here]
        print(f"{m['label']} ({here}). Jobs here: {m['jobs']}")
    else:
        print("Unknown computer:", names())
    return 0


if __name__ == "__main__":
    sys.exit(main())
