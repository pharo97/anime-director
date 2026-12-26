#!/usr/bin/env python3
"""Join, convert and export. Needs ffmpeg; fps30 also needs numpy and opencv-python-headless.

  finish.py cut   list.txt out.mp4     join pieces; each line: file start end   (seconds, silent)
  finish.py fps30 in.mp4 out.mp4       24 -> 30 frames per second without blending drawings
  finish.py phone in.mp4 out.mp4       plays on any phone, starts quickly
"""
import subprocess, sys, tempfile
from pathlib import Path


def run(*c):
    subprocess.run(["ffmpeg", "-v", "error", "-y", *map(str, c)], check=True)


def size(p):
    o = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height,r_frame_rate", "-of", "csv=p=0", str(p)], capture_output=True, text=True, check=True).stdout.strip().split(",")
    a, b = o[2].split("/")
    return int(o[0]), int(o[1]), int(a) / int(b)


def cut(lst, out):
    base = Path(lst).parent
    rows = [l.rsplit(None, 2) for l in Path(lst).read_text(encoding="utf-8").splitlines() if l.strip() and not l.startswith("#")]
    if not rows or any(len(r) != 3 for r in rows):
        sys.exit("each line needs: file start end")
    W, H, fps = size(base / rows[0][0])
    with tempfile.TemporaryDirectory() as t:
        names, total = [], 0
        for n, (f, a, b) in enumerate(rows):
            k = round((float(b) - float(a)) * fps)
            if k < 1:
                sys.exit(f"line {n + 1}: the end must be after the start")
            p = Path(t) / f"{n:04d}.mp4"
            run("-ss", a, "-i", base / f, "-an", "-frames:v", k, "-vf", f"scale={W}:{H}:force_original_aspect_ratio=decrease,pad={W}:{H}:(ow-iw)/2:(oh-ih)/2,setsar=1,fps={fps}", "-c:v", "libx264", "-crf", 14, "-preset", "fast", "-pix_fmt", "yuv420p", p)
            names.append(f"file '{p}'")
            print(f"{total / fps:7.2f}s  {f}  {a}-{b}")
            total += k
        (Path(t) / "l.txt").write_text("\n".join(names))
        run("-f", "concat", "-safe", 0, "-i", Path(t) / "l.txt", "-c", "copy", out)
    print(f"{total / fps:7.2f}s  end -> {out}")


def fps30(src, out):
    import cv2, numpy as np
    W, H, fps = size(src)
    if abs(fps - 24) > 0.1:
        sys.exit(f"this is {fps:g} frames per second; fps30 expects 24")
    r = subprocess.Popen(["ffmpeg", "-v", "error", "-i", str(src), "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    w = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", "30", "-i", "-", "-i", str(src), "-map", "0:v", "-map", "1:a?", "-c:a", "copy", "-c:v", "libx264", "-crf", "16", "-preset", "fast", "-pix_fmt", "yuv420p", "-movflags", "+faststart", str(out)], stdin=subprocess.PIPE)
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    small = lambda q: cv2.cvtColor(cv2.resize(q, (W // 2, H // 2)), cv2.COLOR_RGB2GRAY)
    flow = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM)

    def between(x, y):
        """A sharp in-between made from one drawing only, or None where the movement can't be trusted."""
        a, b = small(x), small(y)
        if np.abs(a.astype(int) - b).mean() > 9:
            return None
        f, g = flow.calc(a, b, None), flow.calc(b, a, None)
        gy, gx = np.mgrid[0:a.shape[0], 0:a.shape[1]].astype(np.float32)
        back = cv2.remap(g, gx + f[..., 0], gy + f[..., 1], cv2.INTER_LINEAR)
        if (np.hypot(*(f + back).transpose(2, 0, 1)) > 1.5).mean() > 0.05:
            return None
        f = cv2.resize(f, (W, H)) * 2
        return cv2.remap(x, xx - 0.5 * f[..., 0], yy - 0.5 * f[..., 1], cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)

    n = W * H * 3
    get = lambda: (lambda d: np.frombuffer(d, np.uint8).reshape(H, W, 3) if len(d) == n else None)(r.stdout.read(n))
    cur, i, extra, drawn = get(), 0, 0, 0
    while cur is not None:
        nxt = get()
        w.stdin.write(cur.tobytes())
        if i % 4 == 3:
            m = between(cur, nxt) if nxt is not None else None
            w.stdin.write((cur if m is None else m).tobytes())
            extra += 1
            drawn += m is not None
        cur, i = nxt, i + 1
    w.stdin.close()
    if w.wait() or r.wait():
        sys.exit("ffmpeg failed")
    print(f"{i} -> {i + extra} frames; {drawn} in-betweens drawn, {extra - drawn} drawings repeated -> {out}")


def phone(src, out):
    run("-i", src, "-c:v", "libx264", "-profile:v", "main", "-crf", 20, "-maxrate", "5M", "-bufsize", "8M", "-preset", "fast", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", out)
    print("wrote", out, f"{Path(out).stat().st_size / 1e6:.1f} MB")


if __name__ == "__main__":
    f = {"cut": cut, "fps30": fps30, "phone": phone}.get(sys.argv[1] if len(sys.argv) > 1 else "")
    if not f or len(sys.argv) != 4:
        sys.exit(__doc__)
    f(sys.argv[2], sys.argv[3])
