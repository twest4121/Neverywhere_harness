# Texture wall: pull one still from each texture asset on the G-DRIVE, sorted into four families
# (F film leaders, L light, P paint, N natural), and lay them out as tagged contact sheets.
# No AI, nothing uploaded. Stills are small (480 px) and stay on the G-DRIVE.
# Run: python3 _tools/texture_wall.py [--cap 8] [--out DIR]
import os, sys, json, subprocess, argparse, re
from concurrent.futures import ThreadPoolExecutor
from PIL import Image, ImageDraw, ImageFont

ROOT = "/Volumes/G-DRIVE PROJECT/Video Assets/_ALL assets "
OUT = "/Volumes/G-DRIVE PROJECT/Personal Projects/Neverywhere Series/Tests/texture_wall"
VID = {".mov", ".mp4", ".avi", ".m4v"}
IMG = {".png", ".jpg", ".jpeg", ".tif", ".tiff"}
# family -> folders under ROOT (each first-level subfolder is sampled up to --cap files)
FAMILIES = {
    "F": ("Film leaders", ["Leaders"]),
    "L": ("Light", ["Light Leaks", "Online Free/light", "Online Free/aurora-sun", "Dust"]),
    "P": ("Paint", ["Digital Paints:Brushes", "Online Free/ink", "_Textures/Canvases", "Lights, Water&Ink/Exercise Files/BG Source"]),
    "N": ("Natural", ["AI-Gen Assets", "Online Free/smoke", "Online Free/schlieren", "_Textures/BG Textures",
                      "_Textures/TGTS-Cracked-And-Decayed-V1.0"]),
    "W": ("Watercolor", ["_Textures/Watercolor-Texture-Vol3"]),  # Ty added 2026-12-17
    "Q": ("Liquid Dream", ["_Textures/TGTS-Liquid-Dream-V2.0/02 Bitmap Textures"]),  # Ty added 2026-12-17
}

def files_in(folder, cap):
    groups = {}
    for dp, _, fs in os.walk(folder):
        for f in sorted(fs):
            ext = os.path.splitext(f)[1].lower()
            if f.startswith(".") or "proxy" in f.lower() or "(converted)" in f.lower(): continue
            if ext in VID or ext in IMG:
                rel = os.path.relpath(dp, folder).split(os.sep)[0]
                groups.setdefault(rel, []).append(os.path.join(dp, f))
    picked = []
    for g in sorted(groups):
        fs = groups[g]
        n = min(cap, len(fs))
        picked += [fs[round(i * (len(fs) - 1) / max(1, n - 1))] for i in range(n)] if n > 1 else fs[:1]
    return list(dict.fromkeys(picked))

def duration(p):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p],
                       capture_output=True, text=True)
    try: return float(r.stdout.strip())
    except ValueError: return 0.0

def grab(job):
    tag, src, dst = job
    if os.path.exists(dst): return tag, True
    cmd = ["ffmpeg", "-v", "error", "-y"]
    if os.path.splitext(src)[1].lower() in VID:
        cmd += ["-ss", f"{duration(src) * 0.4:.2f}"]
    cmd += ["-i", src, "-frames:v", "1", "-vf", "scale=480:-2", dst]
    ok = subprocess.run(cmd, capture_output=True).returncode == 0 and os.path.exists(dst)
    return tag, ok

def font(size):
    for f in ["/System/Library/Fonts/Supplemental/Arial Bold.ttf", "/System/Library/Fonts/Helvetica.ttc"]:
        if os.path.exists(f): return ImageFont.truetype(f, size)
    return ImageFont.load_default()

def wall(items, path, title, cols=8, tw=240, th=240):
    rows = (len(items) + cols - 1) // cols
    head = 56
    im = Image.new("RGB", (cols * tw, head + rows * th), (18, 18, 18))
    d = ImageDraw.Draw(im); d.text((12, 12), title, fill=(230, 230, 230), font=font(28))
    ft = font(22)
    for i, it in enumerate(items):
        x, y = (i % cols) * tw, head + (i // cols) * th
        t = Image.open(it["still"]).convert("RGB"); t.thumbnail((tw - 6, th - 6))
        im.paste(t, (x + (tw - t.width) // 2, y + (th - t.height) // 2))
        d.rectangle([x + 4, y + 4, x + 70, y + 34], fill=(0, 0, 0)); d.text((x + 9, y + 6), it["tag"], fill=(255, 220, 0), font=ft)
    im.save(path, quality=88)

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--cap", type=int, default=8); ap.add_argument("--cap-w", type=int, default=40); ap.add_argument("--out", default=OUT)
    a = ap.parse_args()
    os.makedirs(f"{a.out}/stills", exist_ok=True)
    items, jobs = [], []
    for fam, (name, folders) in FAMILIES.items():
        n = 0
        for fo in folders:
            for src in files_in(os.path.join(ROOT, fo), a.cap_w if fam in ("W", "Q") else a.cap):
                n += 1; tag = f"{fam}{n:02d}"
                dst = f"{a.out}/stills/{tag}.jpg"
                items.append({"tag": tag, "family": name, "src": os.path.relpath(src, ROOT), "still": dst})
                jobs.append((tag, src, dst))
    with ThreadPoolExecutor(6) as ex:
        ok = dict(ex.map(grab, jobs))
    items = [it for it in items if ok.get(it["tag"])]
    json.dump(items, open(f"{a.out}/wall.json", "w"), indent=1)
    for fam, (name, _) in FAMILIES.items():
        fi = [it for it in items if it["tag"].startswith(fam)]
        if fi: wall(fi, f"{a.out}/wall_{fam}_{name.replace(' ', '-').lower()}.jpg", f"{fam} · {name} · {len(fi)}")
    print(f"{len(items)} stills ({len(jobs) - len(items)} failed) -> {a.out}")

if __name__ == "__main__":
    main()
