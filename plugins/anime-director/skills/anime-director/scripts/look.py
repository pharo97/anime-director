#!/usr/bin/env python3
"""Look at clips and build picture boards. Needs ffmpeg, Pillow and numpy.

  look.py sheet  clip.mp4 [--step 3] [--out s.jpg] [--start 0] [--end 4]   numbered frames
  look.py motion clip.mp4 [--skip 0.5]       new drawings per second
  look.py last   clip.mp4 [--at 5.4] [--out last.png]     one frame, full size
  look.py joins  final.mp4 1.7 3.3 5.0       frame before and after each cut
  look.py ends   clips/s02 [--at 5.4]        planned start and end next to the real first and last frame (--at: where you cut)
  look.py board  out.jpg a.jpg b.jpg ... [--cols 2]
  look.py palette out.jpg a.jpg b.jpg ... [--colors 8]    the main colours of each picture, with their codes
"""
import argparse, json, subprocess, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont


def probe(p):
    o = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height,r_frame_rate:format=duration", "-of", "default=nk=1:nw=1", str(p)], capture_output=True, text=True)
    if o.returncode:
        sys.exit("can't read " + str(p) + ": " + o.stderr.strip())
    w, h, r, d = o.stdout.split()[:4]
    a, b = r.split("/")
    return int(w), int(h), int(a) / int(b), float(d)


def frames(p, w, h, gray=False, start=0.0, end=None):
    c = ["ffmpeg", "-v", "error", "-ss", str(start), "-i", str(p)] + (["-t", str(end - start)] if end else [])
    c += ["-vf", f"scale={w}:{h}", "-f", "rawvideo", "-pix_fmt", "gray" if gray else "rgb24", "-"]
    a = np.frombuffer(subprocess.run(c, stdout=subprocess.PIPE, check=True).stdout, np.uint8)
    return a.reshape((-1, h, w) if gray else (-1, h, w, 3))


def font(n):
    try:
        return ImageFont.load_default(size=n)
    except TypeError:
        return ImageFont.load_default()


def grid(pics, cols, out, gap=4):
    w, h = max(i.width for i, _ in pics), max(i.height for i, _ in pics)
    s = Image.new("RGB", (cols * (w + gap), -(-len(pics) // cols) * (h + gap)), "#111")
    d = ImageDraw.Draw(s)
    for n, (im, t) in enumerate(pics):
        x, y = n % cols * (w + gap), n // cols * (h + gap)
        s.paste(im, (x + (w - im.width) // 2, y + (h - im.height) // 2))
        if t:
            d.rectangle((x, y, x + 13 * len(t) + 8, y + 24), fill="#000")
            d.text((x + 4, y + 2), t, fill="#fff", font=font(18))
    s.save(out, quality=88)
    print("wrote", out)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="c", required=True)
    s = sub.add_parser("sheet"); s.add_argument("clip"); s.add_argument("--step", type=int, default=3); s.add_argument("--out"); s.add_argument("--start", type=float, default=0); s.add_argument("--end", type=float); s.add_argument("--width", type=int, default=400)
    s = sub.add_parser("motion"); s.add_argument("clip"); s.add_argument("--skip", type=float, default=0.5)
    s = sub.add_parser("last"); s.add_argument("clip"); s.add_argument("--at", type=float); s.add_argument("--out")
    s = sub.add_parser("joins"); s.add_argument("clip"); s.add_argument("times", nargs="+", type=float); s.add_argument("--out")
    s = sub.add_parser("ends"); s.add_argument("folder"); s.add_argument("--at", type=float); s.add_argument("--skip", type=float, default=0.5)
    s = sub.add_parser("board"); s.add_argument("out"); s.add_argument("pics", nargs="+"); s.add_argument("--cols", type=int, default=2); s.add_argument("--width", type=int, default=900)
    s = sub.add_parser("palette"); s.add_argument("out"); s.add_argument("pics", nargs="+"); s.add_argument("--colors", type=int, default=8)
    a = ap.parse_args()

    if a.c == "board":
        L = []
        for p in a.pics:
            im = Image.open(p).convert("RGB")
            L.append((im.resize((a.width, round(im.height * a.width / im.width)), Image.LANCZOS), None))
        grid(L, a.cols, a.out)
        w, h = Image.open(a.out).size
        if not 0.42 <= w / h <= 2.4:
            print(f"careful: {w}x{h} is too long and thin for an order; change --cols")
        return
    if a.c == "palette":
        L = []
        for p in a.pics:
            im = Image.open(p).convert("RGB"); im.thumbnail((420, 240))
            q = im.quantize(96, method=Image.Quantize.MAXCOVERAGE); pal = q.getpalette()
            al = [(n, np.array(pal[3 * i:3 * i + 3], float)) for n, i in q.getcolors() if n > im.width * im.height / 2000]
            pick = [max(al, key=lambda x: x[0])[1]]           # most common first, then colours that stand apart
            while len(pick) < min(a.colors, len(al)):
                pick.append(max(al, key=lambda x: x[0] ** 0.25 * min(np.linalg.norm(x[1] - y) for y in pick))[1])
            cols = [tuple(int(v) for v in c) for c in pick]
            row = Image.new("RGB", (420 + 110 * a.colors, 240), "#111"); row.paste(im, (0, 0)); d = ImageDraw.Draw(row)
            for n, c in enumerate(cols):
                x = 424 + 110 * n
                d.rectangle((x, 0, x + 104, 205), fill=c)
                d.text((x + 6, 210), "#%02x%02x%02x" % c, fill="#fff", font=font(18))
            L.append((row, None))
            print(Path(p).name, *("#%02x%02x%02x" % c for c in cols))
        grid(L, 1, a.out)
        return
    if a.c == "ends":
        d = Path(a.folder); clip = d / "clip.mp4"
        c = json.loads((d / "clip.json").read_text(encoding="utf-8"))
        W, H, fps, dur = probe(clip); h = round(H * 640 / W / 2) * 2; L = []
        def still(t):
            return Image.fromarray(frames(clip, 640, h, start=max(0, t), end=max(0, t) + 2 / fps)[0])
        def plan(*roles):
            for i in c["images"]:
                if i.get("role") in roles:
                    im = Image.open(d / i["file"]).convert("RGB"); im.thumbnail((640, h)); return im
            return Image.new("RGB", (640, h), "#333")
        L += [(plan("previous", "start"), "planned start"), (still(min(a.skip, dur / 2)), "real start")]
        L += [(plan("end"), "planned end"), (still(a.at if a.at is not None else dur - 1.5 / fps), "real end")]
        grid(L, 2, d / "ends.jpg")
        print("Compare faces, clothes, wounds, sides and directions. The next clip starts from the REAL end, not the planned one.")
        return
    W, H, fps, dur = probe(a.clip)
    base = Path(a.clip)
    if a.c == "sheet":
        w = a.width; h = round(H * w / W / 2) * 2
        f = frames(a.clip, w, h, start=a.start, end=a.end)
        L = [(Image.fromarray(f[i]), f"{a.start + i / fps:.2f}s") for i in range(0, len(f), a.step)]
        per = 36
        for k in range(0, len(L), per):
            stem = Path(a.out) if a.out else base.with_name(base.stem + "_sheet.jpg")
            grid(L[k:k + per], 4, stem if len(L) <= per else stem.with_name(f"{stem.stem}_{k // per + 1}{stem.suffix}"))
    elif a.c == "motion":
        f = frames(a.clip, 424, 240, True, a.skip).astype(np.int16)
        if len(f) < 3:
            sys.exit("the clip is too short to measure")
        d = np.abs(f[1:] - f[:-1]).mean((1, 2)); new = d >= 0.25
        print(f"{fps * new.mean():.1f} new drawings per second out of {fps:g}; {100 * (1 - new.mean()):.0f}% of frames repeat the one before; typical change {np.median(d):.2f}")
        print("Action scenes that felt fluid had about 20 or more. Calm scenes can have fewer.")
    elif a.c == "last":
        t = a.at if a.at is not None else max(0, dur - 1.5 / fps)
        if not 0 <= t < dur:
            sys.exit(f"no frame at {t:.2f}s; the clip is {dur:.2f}s long")
        out = a.out or str(base.with_name(base.stem + "_last.png"))
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{t:.4f}", "-i", a.clip, "-frames:v", "1", out], check=True)
        print("wrote", out)
    elif a.c == "joins":
        h = round(H * 560 / W / 2) * 2
        f = frames(a.clip, 560, h); L = []
        for t in a.times:
            k = round(t * fps)
            if not 0 < k < len(f):
                sys.exit(f"{t}s is outside the video")
            L += [(Image.fromarray(f[k - 1]), f"before {t:g}s"), (Image.fromarray(f[k]), f"after {t:g}s")]
        grid(L, 2, a.out or str(base.with_name(base.stem + "_joins.jpg")))


if __name__ == "__main__":
    main()
