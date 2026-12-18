# Texture combos: layer picks from the texture wall into 9:16 mood plates (film leader base + canvas + paint +
# natural + light leak + optional hand scribble), a nod to RUFFMERCY's mix of Super 8, scribbles and paint.
# No AI. Reads wall.json from texture_wall.py; pulls full-size frames from the G-DRIVE originals.
# Run: python3 _tools/texture_combos.py [--n 24] [--seed 7] [--out DIR]
import os, json, random, subprocess, argparse
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageOps, ImageFont

ROOT = "/Volumes/G-DRIVE PROJECT/Video Assets/_ALL assets "
WALL = "/Volumes/G-DRIVE PROJECT/Personal Projects/Neverywhere Series/Tests/texture_wall"
W, H = 1080, 1920
# hand-picked from the wall (2026-12-17): the warm, tactile ones; junk, masks and repeats left out
PICKS = {
    "base":    ["F42", "F43", "F44", "F46", "F48", "F17", "F54", "F55", "F12", "F30", "F31", "F10"],
    "canvas":  ["P20", "P23", "P24", "P25", "P26"],
    "paint":   ["P01", "P02", "P14", "P15", "P16", "P17", "P18", "P19", "P35"],
    "natural": ["N01", "N03", "N06", "N09", "N12", "N22", "N23", "N34", "N38", "N40", "N42", "N41"],
    "water":   [f"W{i:02d}" for i in range(1, 36) if i != 2],   # Watercolor-Texture-Vol3 (Ty added 2026-12-17)
    "light":   ["L13", "L50", "L52", "L54", "L56", "L44", "L45", "L28", "L24", "L62", "L11", "L30"],
}

def load(item, cache):
    p = f"{cache}/{item['tag']}.png"
    if not os.path.exists(p):
        src = os.path.join(ROOT, item["src"]); cmd = ["ffmpeg", "-v", "error", "-y"]
        if os.path.splitext(src)[1].lower() in {".mov", ".mp4", ".avi", ".m4v"}:
            d = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", src],
                               capture_output=True, text=True).stdout.strip()
            cmd += ["-ss", f"{float(d or 0) * 0.4:.2f}"]
        subprocess.run(cmd + ["-i", src, "-frames:v", "1", "-vf", "scale=1920:-2", p], check=True)
    im = Image.open(p)
    if im.mode in ("RGBA", "LA", "P"):  # alpha brushes: put on white so they read as paint marks
        im = im.convert("RGBA"); bg = Image.new("RGBA", im.size, (255, 255, 255, 255)); im = Image.alpha_composite(bg, im)
    return np.asarray(ImageOps.fit(im.convert("RGB"), (W, H), Image.LANCZOS), np.float32) / 255

def screen(a, b, o): return a + (1 - (1 - a) * (1 - b) - a) * o
def multiply(a, b, o): return a + (a * b - a) * o
def soft(a, b, o): return a + (((1 - 2 * b) * a * a + 2 * b * a) - a) * o

def scribble(rng, seed):
    im = Image.new("L", (W, H), 0); d = ImageDraw.Draw(im)
    for _ in range(rng.randint(1, 3)):
        x, y = rng.uniform(100, W - 100), rng.uniform(200, H - 200); pts = []
        vx, vy = rng.gauss(0, 20), rng.gauss(0, 20)   # loose hand loops: momentum, not jitter
        for i in range(rng.randint(80, 160)):
            vx = vx * 0.92 + rng.gauss(0, 6); vy = vy * 0.92 + rng.gauss(0, 6)
            x = min(max(x + vx, 40), W - 40); y = min(max(y + vy, 80), H - 80); pts.append((x, y))
        d.line(pts, fill=255, width=rng.randint(8, 18), joint="curve")
    return np.asarray(im.filter(ImageFilter.GaussianBlur(1.2)), np.float32)[..., None] / 255

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--n", type=int, default=24); ap.add_argument("--seed", type=int, default=7)
    ap.add_argument("--water", type=float, default=0.0, help="share of plates with a watercolor layer (0-1)")
    ap.add_argument("--prefix", default="C")
    ap.add_argument("--out", default=f"{WALL}/combos"); a = ap.parse_args()
    wall = {it["tag"]: it for it in json.load(open(f"{WALL}/wall.json"))}
    cache = f"{WALL}/_full"; os.makedirs(cache, exist_ok=True); os.makedirs(a.out, exist_ok=True)
    rng = random.Random(a.seed); recipes = []
    for i in range(1, a.n + 1):
        r = {k: rng.choice(v) for k, v in PICKS.items()}
        r["scribble"] = rng.random() < 0.5
        if rng.random() >= a.water: r["water"] = None
        img = load(wall[r["base"]], cache)
        img = soft(img, load(wall[r["canvas"]], cache), 0.55)                       # canvas tooth
        p = load(wall[r["paint"]], cache)
        img = multiply(img, p, 0.7) if p.mean() > 0.5 else screen(img, p, 0.6)   # dark marks multiply, bright ink screens
        if r["water"]: img = multiply(img, load(wall[r["water"]], cache), 0.85)   # watercolor wash, multiplied like real pigment
        n = load(wall[r["natural"]], cache)
        img = screen(img, n, 0.45) if n.mean() < 0.35 else soft(img, n, 0.5)     # dust/scratches screen, photos soft-light
        img = screen(img, load(wall[r["light"]], cache), 0.4)                    # light leak on top
        lo, hi = np.percentile(img, 2), np.percentile(img, 98)                  # pull the levels back from wash-out
        img = np.clip((img - lo) / max(1e-3, hi - lo), 0, 1) ** 1.15
        if r["scribble"]:
            col = np.array(rng.choice([(0.95, 0.93, 0.88), (0.85, 0.15, 0.12), (0.1, 0.1, 0.1)]), np.float32)
            m = scribble(rng, i); img = img * (1 - m * 0.9) + col * m * 0.9
        tag = f"{a.prefix}{i:02d}"; r["tag"] = tag
        Image.fromarray((np.clip(img, 0, 1) * 255).astype(np.uint8)).save(f"{a.out}/{tag}.jpg", quality=92)
        recipes.append(r)
    json.dump(recipes, open(f"{a.out}/recipes.json", "w"), indent=1)
    # tagged sheet, recipe under each tile
    cols, tw, th = 6, 300, 560; sheet = Image.new("RGB", (cols * tw, 60 + ((a.n + cols - 1) // cols) * th), (18, 18, 18))
    d = ImageDraw.Draw(sheet)
    try: f, fs = ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial Bold.ttf", 22), ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial.ttf", 15)
    except OSError: f = fs = ImageFont.load_default()
    d.text((12, 14), f"Texture combos {a.prefix} · {a.n} plates · leader + canvas + paint + watercolor + natural + light (+ scribble)", fill=(230, 230, 230), font=f)
    for k, r in enumerate(recipes):
        x, y = (k % cols) * tw, 60 + (k // cols) * th
        t = Image.open(f"{a.out}/{r['tag']}.jpg"); t.thumbnail((tw - 10, th - 40)); sheet.paste(t, (x + 5, y))
        d.rectangle([x + 9, y + 4, x + 64, y + 32], fill=(0, 0, 0)); d.text((x + 13, y + 6), r["tag"], fill=(255, 220, 0), font=f)
        d.text((x + 6, y + t.height + 4), f"{r['base']} {r['canvas']} {r['paint']} {r['natural']} {r['light']}{(' ' + r['water']) if r['water'] else ''}{' +scr' if r['scribble'] else ''}", fill=(170, 170, 170), font=fs)
    sheet.save(f"{a.out}/_combos_sheet.jpg", quality=88)
    print(f"{a.n} plates -> {a.out}")

if __name__ == "__main__":
    main()
