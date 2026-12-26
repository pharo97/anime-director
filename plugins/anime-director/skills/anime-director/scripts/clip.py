#!/usr/bin/env python3
"""Check, order and fetch one video clip.

  clip.py new   clips/s01                 make an empty clip folder (the opening)
  clip.py new   clips/s02 --after clips/s01 [--at 5.4]
                                          start the next clip: carries over clothes, injuries, props and damage,
                                          and saves the last frame you kept as previous.png
  clip.py check clips/s02                 check everything, make confirm_sheet.jpg and checklist.md, print price + code (free)
  clip.py send  clips/s02 --code ABC123   place the order (costs money; only after every box is ticked and the user said yes)
  clip.py fetch clips/s01                 wait, download, remove the sound -> clip.mp4

Key: environment variable FAL_KEY, or --key-file FILE (first line = the key). --no-key if your network adds the key itself.
"""
import argparse, base64, hashlib, json, os, re, subprocess, sys, time, urllib.error, urllib.request
from pathlib import Path

QUEUE = os.environ.get("CLIP_QUEUE_URL", "https://queue.fal.run")
MODELS = {"reference": "kling/v4.5-preview/reference-to-video", "start_frame": "kling/v4.5-preview/image-to-video"}
PRICE = {"480p": 0.066, "1080p": 0.246}          # US dollars per second, December 2026. Check the model page.
PARTS = ["YOUR JOB", "DRAWING STYLE", "MOTION", "STORY", "WHO IS WHERE", "PLACE", "SHOTS", "HANDS AND BODIES", "CONTINUITY", "PEOPLE", "FRAME", "AUDIO"]
HEADINGS = [("STYLE", r"STYLE"), ("FIGHTERS / ANCHORS", r"(?:FIGHTERS|CHARACTERS)(?: ?/ ?ANCHORS)?"), ("LOCATION", r"LOCATION"), ("TIMED BEATS", r"TIMED BEATS"), ("AUDIO", r"AUDIO")]
UNDER = {"YOUR JOB": 0, "DRAWING STYLE": 0, "MOTION": 0, "FRAME": 0, "WHO IS WHERE": 1, "CONTINUITY": 1, "HANDS AND BODIES": 1, "PEOPLE": 1, "PLACE": 2, "STORY": 3, "SHOTS": 3}
RISKY = ["photoreal", "realistic", "3d render", "cgi", "glossy", "volumetric", "subsurface", "gradient", "unreal engine", "cinematic"]
ROLES = ("style", "look", "character", "previous", "start", "place", "effect", "movement", "impact", "end", "other")
CARRIED = ("clothes", "injuries", "holding")      # must match the clip before, unless the story changed them
PERSON = CARRIED + ("side", "mood")
SIDES = {"left": "left", "right": "right", "centre": "centre", "center": "centre", "middle": "centre"}
LOOKS = {**SIDES, "camera": "camera", "away": "away"}   # which way someone faces or moves on the screen
PLACE = ("name", "damage", "light", "others")     # others = background people: who, where, how scared
TEMPLATE = {"scene": "", "seconds": 8, "model": "reference", "resolution": "480p", "aspect_ratio": "16:9",
            "follows": "opening", "people": ["NAME"],
            "images": [{"file": "../../style/board.jpg", "role": "style", "what": "style board"},
                       {"file": "../../characters/name.jpg", "role": "character", "who": "NAME", "what": "NAME, sheet"}],
            "now": {"NAME": dict.fromkeys(PERSON, "")}, "place": dict.fromkeys(PLACE, ""),
            "screen": [{"shot": 1, "NAME": "left, facing right", "turn": ""}],
            "happens": {}, "explained": {}}
EYES = ["Faces, hair and build match the sheets, and the user approved every sheet",
        "Clothes in the pictures match the list above, down to tears and dirt",
        "Injuries and blood are on the correct side, and none have healed",
        "Props are in the correct hand",
        "The room shows the damage listed above, and the light fits",
        "The first shot carries on from the clip before: same sides, same direction, same moment (or this is the opening)",
        "The sheets are the approved ones, and the start and end pictures show the same clothes, wounds, sides and place as the words",
        "Sides and directions in the shot list are what the shots say, and every turn or crossing is really shown",
        "Everyone who should be here is here, background people included, and nobody extra",
        "The expressions and the mood fit this moment of the story",
        "Drawing style and colours match the approved look; nothing looks 3D",
        "The pictures and the words agree everywhere"]


def die(msg):
    sys.exit("STOP: " + msg)


def load(folder):
    folder = Path(folder)
    try:
        c = json.loads((folder / "clip.json").read_text(encoding="utf-8"))
        p = (folder / "prompt.txt").read_text(encoding="utf-8").strip()
    except FileNotFoundError as e:
        die(f"{e.filename} is missing. Run: clip.py new {folder}")
    except json.JSONDecodeError as e:
        die(f"clip.json is not valid: {e}")
    c = {**TEMPLATE, "follows": "", "now": {}, "place": {}, "screen": [], **c}
    if c["model"] not in MODELS:
        die("model in clip.json must be 'reference' or 'start_frame'")
    if c["resolution"] not in PRICE:
        die("resolution in clip.json must be 480p or 1080p")
    files = [(folder / i["file"]).resolve() for i in c["images"]]
    for f in files:
        if not f.is_file():
            die(f"picture not found: {f}")
    return folder, c, p, files


def code(c, p, files):
    h = hashlib.sha256((json.dumps(c, sort_keys=True) + p).encode())
    for f in files:
        h.update(f.read_bytes())
    return h.hexdigest()[:6].upper()


def price(c):
    return c["seconds"] * PRICE[c["resolution"]]


def same(a, b):
    return " ".join(str(a).lower().split()).strip(" .") == " ".join(str(b).lower().split()).strip(" .")


def on_screen(v):
    """'left, facing right' -> ('left', 'right'); 'off' -> ('off', ''); None if it can't be read."""
    w = re.findall(r"[a-z]+", str(v).lower())
    if w == ["off"]:
        return "off", ""
    w = [x for x in w if x in LOOKS]
    return (SIDES[w[0]], LOOKS[w[1]]) if len(w) == 2 and w[0] in SIDES else None


def ends(screen, who):
    """Last (side, direction) of someone, as far as the shots show it."""
    side = look = ""
    for s in screen:
        x = on_screen(s.get(who, ""))
        if x and x[0] != "off":
            side, look = x[0], x[1] if x[1] in ("left", "right") else look
    return side, look


def sheets(folder, c):
    """Fingerprint of each person's sheets, so a swapped sheet is noticed."""
    out = {}
    for i in c.get("images", []):
        f = Path(folder) / i.get("file", "")
        if i.get("role") == "character" and i.get("who") and f.is_file():
            out.setdefault(i["who"], set()).add(hashlib.sha256(f.read_bytes()).hexdigest())
    return out


def check_screen(c, p, old=None):
    """Screen direction: nobody swaps sides or flips direction between shots unless a turn is shown."""
    bad, warn = [], []
    n = len(re.findall(r"(?m)^SHOT \d+", p))
    if len(c["screen"]) != n or [s.get("shot") for s in c["screen"]] != list(range(1, n + 1)):
        return [f"'screen' needs one line per shot, 1 to {n}, like {{\"shot\": 1, \"NAME\": \"left, facing right\", \"turn\": \"\"}}"], warn
    last = {w: (((on_screen(f"{c['now'].get(w, {}).get('side', '')} camera") or ("",))[0]), "") for w in c["people"]}
    if old:
        for w in c["people"]:
            s, look = old["people"].get(w, {}).get("side", ""), old["looks"].get(w, "")
            last[w] = ((on_screen(f"{s} camera") or (last[w][0],))[0], look)
    order = {}
    for s in c["screen"]:
        turn, here = str(s.get("turn", "")).strip(), {}
        for w in c["people"]:
            x = on_screen(s.get(w, ""))
            if not x:
                bad.append(f"screen, shot {s['shot']}, {w}: write side and direction, like 'left, facing right' (left, centre, right; facing left, right, camera, away), or 'off'")
                continue
            if x[0] == "off":
                continue
            here[w] = x[0]
            side, look = last[w]
            start = (on_screen(f"{c['now'].get(w, {}).get('side', '')} camera") or ("",))[0]
            if s["shot"] == 1 and not turn and {start, x[0]} == {"left", "right"} and side != start:
                bad.append(f"now.{w}.side says {start}, but shot 1 has {w} on the {x[0]}")
            if not turn:
                if {side, x[0]} == {"left", "right"}:
                    bad.append(f"shot {s['shot']}: {w} jumps from {side} to {x[0]}. Keep the side, or show the crossing and write it in 'turn'")
                if {look, x[1]} == {"left", "right"}:
                    bad.append(f"shot {s['shot']}: {w} faced {look} and now faces {x[1]}. Keep the direction, or show the turn and write it in 'turn'")
            last[w] = (x[0], x[1] if x[1] in ("left", "right") else look)
        rank = {"left": 0, "centre": 1, "right": 2}
        for a in here:
            for b in here:
                if a < b and here[a] != here[b]:
                    now = rank[here[a]] < rank[here[b]]
                    if order.get((a, b), now) != now and not turn and not any(f"shot {s['shot']}:" in x for x in bad):
                        bad.append(f"shot {s['shot']}: {a} and {b} changed places. Keep the order, or show the crossing and write it in 'turn'")
                    order[a, b] = now
    return bad, warn


def after(folder, seen=()):
    """How everyone and every place looks when this clip ends: {"people", "places", "last" place, "looks", "sheets"}."""
    folder = Path(folder).resolve()
    if folder in seen:
        die("the clips follow each other in a circle; check 'follows' in " + str(folder / "clip.json"))
    f = folder / "clip.json"
    if not f.is_file():
        die(f"'follows' points to {folder}, but there is no clip.json there")
    try:
        c = json.loads(f.read_text(encoding="utf-8"))
    except json.JSONDecodeError as e:
        die(f"{f} is not valid: {e}")
    st = {"people": {}, "places": {}, "last": "", "looks": {}, "sheets": {}}
    if c.get("follows") not in (None, "", "opening"):
        st = after(folder / c["follows"], seen + (folder,))
    for who, v in c.get("now", {}).items():
        st["people"][who] = {**st["people"].get(who, {}), **v}
    pl = c.get("place", {})
    st["last"] = pl.get("name", "")
    st["places"][st["last"].lower()] = dict(pl)
    for k, v in c.get("happens", {}).items():
        who, _, what = k.rpartition(".")
        (st["places"][st["last"].lower()] if who == "place" else st["people"].setdefault(who, {}))[what] = v
    for who in c.get("people", []):                      # the shots know best where everyone ended up
        side, look = ends(c.get("screen", []), who)
        if side:
            st["people"].setdefault(who, {})["side"] = side
        if look:
            st["looks"][who] = look
    st["sheets"].update(sheets(folder, c))
    return st


def check_story(folder, c, p):
    """Continuity: is the state filled in, and does it follow from the clip before?"""
    bad, warn, ok = [], [], []
    roles = [i.get("role", "") for i in c["images"]]
    for n, i in enumerate(c["images"], 1):
        if i.get("role") not in ROLES:
            bad.append(f"Image {n} needs a role: {', '.join(ROLES)}")
        if i.get("role") == "character" and i.get("who") not in c["people"]:
            bad.append(f"Image {n} is a character sheet; 'who' must be one of the people in this clip")
    if c["model"] == "reference":
        if not {"style", "look"} & set(roles):
            bad.append("no style or look picture; without one the drawing drifts to 3D")
        for who in c["people"]:
            if not any(i.get("role") == "character" and i.get("who") == who for i in c["images"]):
                bad.append(f"{who} has no character sheet in this order")
        if "place" not in roles:
            warn.append("no picture of the place; the model will invent the room")
        if "end" not in roles and not c["explained"].get("end"):
            bad.append("no end picture; add a still of how this clip should end with role 'end' (or give the reason in explained: \"end\")")
        if c["follows"] == "opening" and not {"start", "previous"} & set(roles):
            warn.append("no start picture; for an opening, a still of the first moment (role 'start') fixes sides, clothes and light")
    else:
        if not roles or roles[0] not in ("previous", "start"):
            bad.append("in start_frame mode Image 1 is the exact first frame; its role must be 'previous' or 'start'")
        if len(roles) > 1 and roles[1] != "end":
            bad.append("in start_frame mode Image 2 is the exact last frame; its role must be 'end'")
        if len(roles) < 2 and not c["explained"].get("end"):
            bad.append("no end picture; add the last frame with role 'end' (or give the reason in explained: \"end\")")
        warn.append("this mode can't take character sheets, so the faces come only from the start and end pictures; compare both with the sheets")
    for who in c["people"]:
        for k in PERSON:
            if not str(c["now"].get(who, {}).get(k, "")).strip():
                bad.append(f"now.{who}.{k} is empty; write how it is at the start of this clip ('none' is fine)")
    for k in PLACE:
        if not str(c["place"].get(k, "")).strip():
            bad.append(f"place.{k} is empty ('none' is fine)")
    for k in c["happens"]:
        who, _, what = k.rpartition(".")
        if not (who == "place" and what in PLACE[1:] or who in c["people"] and what in PERSON):
            bad.append(f"happens: '{k}' should look like NAME.injuries or place.damage")
    m = re.search(r"(?ms)^CONTINUITY\b(.*?)(?=^(?:PEOPLE|FRAME|AUDIO|SHOTS|HANDS AND BODIES|WHO IS WHERE|LOCATION|PLACE|TIMED BEATS|STORY)\b|\Z)", p)
    if not m:
        bad.append("the part 'CONTINUITY' is missing")
    else:
        for who in c["people"]:
            if not re.search(rf"\b{re.escape(who)}\b", m[1]):
                bad.append(f"CONTINUITY says nothing about {who}'s clothes and injuries")
    if not bad:
        ok.append("Every person has a sheet, and clothes, injuries, props, side and mood are written down")

    old = None
    if c["follows"] not in (None, "", "opening"):
        old = after(Path(folder) / c["follows"], (Path(folder).resolve(),))
    moved = bool(old) and not same(old["last"], c["place"].get("name", ""))   # new place: sides may start fresh
    n1 = len(bad)
    b, w = check_screen(c, p, None if moved else old)
    bad += b
    warn += w
    if len(bad) == n1:
        ok.append("Sides and directions hold from shot to shot" + (", and carry on from the clip before" if old and not moved else ""))
    if c["follows"] in (None, ""):
        bad.append("'follows' is empty; write the clip before this one, like \"../s01\", or \"opening\"")
    elif c["follows"] == "opening":
        me = Path(folder).resolve()
        others = [o.parent.name for o in me.parent.glob("*/clip.json") if o.parent.name < me.name]
        if others:
            warn.append(f"this is marked as the opening, but there are earlier clips ({', '.join(sorted(others)[:4])}); does it follow one of them?")
        ok.append("Opening scene, so there is no clip before it")
    else:
        if "previous" not in roles:
            bad.append("no picture from the clip before; add its last frame with role 'previous' (clip.py new ... --after does it)")
        else:
            ok.append("A shot from the clip before is in the order")
        st, n0, mine = old, len(bad), sheets(folder, c)
        for who in c["people"]:
            old = st["people"].get(who)
            if st["sheets"].get(who) and mine.get(who) and not st["sheets"][who] & mine[who] and not c["explained"].get(f"{who}.sheet"):
                bad.append(f"{who} has a different character sheet than in the clip before. Use the approved one, or give the story reason in explained: \"{who}.sheet\"")
            if not old:
                warn.append(f"{who} is new here; does the story bring them in?")
                continue
            for k in CARRIED:
                if old.get(k) and not same(old[k], c["now"].get(who, {}).get(k, "")) and not c["explained"].get(f"{who}.{k}"):
                    bad.append(f"{who}'s {k} changed: '{old[k]}' before, '{c['now'].get(who, {}).get(k, '')}' now. Fix it, or give the story reason in explained")
            if moved and old.get("side") and not same(old["side"], c["now"].get(who, {}).get("side", "")):
                warn.append(f"{who} was on the {old['side']}, now {c['now'].get(who, {}).get('side', '')}; fine in a new place, if the first shot makes it clear")
        old = st["places"].get(str(c["place"].get("name", "")).lower())
        if old:
            if old.get("damage") and not same(old["damage"], c["place"].get("damage", "")) and not c["explained"].get("place.damage"):
                bad.append(f"the damage in {c['place']['name']} changed: '{old['damage']}' before, '{c['place'].get('damage', '')}' now. Fix it, or give the story reason in explained")
            for k in ("light", "others"):
                if old.get(k) and not same(old[k], c["place"].get(k, "")):
                    warn.append(f"{k} in {c['place']['name']}: '{old[k]}' before, '{c['place'].get(k, '')}' now")
        else:
            warn.append(f"new place: from {st['last'] or 'nowhere'} to {c['place'].get('name', '')}; does the story show how they got there?")
        gone = [w for w in st["people"] if w not in c["people"]]
        if gone:
            warn.append(f"not in this clip: {', '.join(gone)}. Say in WHO IS WHERE where they are")
        if len(bad) == n0:
            ok.append("Clothes, injuries, props and damage follow from the clip before")
    return bad, warn, ok


def checklist(folder, c, k, ok, warn):
    f = folder / "checklist.md"
    if f.exists() and f"code {k}" in f.read_text(encoding="utf-8"):
        return f                                   # nothing changed since: keep the ticks
    L = [f"# Checklist for {folder.name}, code {k}", "", "## Checked by the tool", ""] + [f"- [x] {o}" for o in ok]
    L += ["", "## How things are when this clip starts", ""]
    L += [f"- **{w}:** " + "; ".join(f"{x}: {c['now'][w][x]}" for x in PERSON) for w in c["people"]]
    L += ["- **Place:** " + "; ".join(f"{x}: {c['place'][x]}" for x in PLACE)]
    L += ["", "| Shot | " + " | ".join(c["people"]) + " | Turn or crossing |", "|---" * (len(c["people"]) + 2) + "|"]
    L += [f"| {s['shot']} | " + " | ".join(str(s.get(w, "")) for w in c["people"]) + f" | {s.get('turn', '')} |" for s in c["screen"]] + [""]
    L += [f"- **Changed on purpose, {a}:** {b}" for a, b in c["explained"].items()]
    L += [f"- **During this clip, {a}:** {b}" for a, b in c["happens"].items()]
    if warn:
        L += ["", "## Worth a look", ""] + [f"- {w}" for w in warn]
    L += ["", "## Look at the pictures and the words, then tick", "", "Leave a box empty if it isn't true, fix it, and check again.", ""]
    L += [f"- [ ] {e}" for e in EYES]
    f.write_text("\n".join(L) + "\n", encoding="utf-8")
    return f


def unticked(folder, k):
    f = folder / "checklist.md"
    t = f.read_text(encoding="utf-8") if f.exists() else ""
    if f"code {k}" not in t:
        return EYES
    return [e for e in EYES if not re.search(r"(?mi)^- \[x\] " + re.escape(e) + r"\s*$", t)]


def check_pictures(c, files):
    from PIL import Image
    bad, warn = [], []
    top = 9 if c["model"] == "reference" else 2
    if not 1 <= len(files) <= top:
        bad.append(f"{len(files)} pictures; this kind of order takes 1 to {top}")
    for n, f in enumerate(files, 1):
        with Image.open(f) as im:
            w, h = im.size
        if min(w, h) < 300:
            bad.append(f"Image {n} ({f.name}) is {w}x{h}; the short side must be at least 300")
        if not 0.42 <= w / h <= 2.4:
            bad.append(f"Image {n} ({f.name}) is too long and thin ({w}x{h}); crop it or put it on a board")
        if f.stat().st_size > 30e6:
            bad.append(f"Image {n} ({f.name}) is over 30 MB")
        if re.fullmatch(r"(image|img|screenshot|untitled).*", f.stem, re.I):
            warn.append(f"Image {n} is called {f.name}; a clear name avoids mix-ups")
    return bad, warn


def check_prompt(c, p):
    bad, warn = [], []
    s = c["seconds"]
    if not isinstance(s, int) or not 3 <= s <= 45:
        bad.append("seconds must be a whole number from 3 to 45")
        return bad, warn
    if len(p) > 52000:
        bad.append("the prompt is longer than 52,000 characters")
    if len(p) < 2500:
        warn.append(f"the prompt is short ({len(p)} characters); the ones that worked had about 5,000 to 10,000")
    for part in PARTS:
        n = len(re.findall(rf"(?m)^[^\n]{{0,60}}?\b{part}\b[^:\n]{{0,60}}(?::|$|, \d)", p))
        if n == 0:
            (bad if part in ("YOUR JOB", "WHO IS WHERE", "SHOTS", "FRAME") else warn).append(f"the part '{part}' is missing")
    at = [m.start() if (m := re.search(rf"(?m)^{rx}[ \t]*:?[ \t]*$", p)) else -1 for _, rx in HEADINGS]
    if -1 in at or at != sorted(at):
        miss = [n for (n, _), x in zip(HEADINGS, at) if x < 0]
        bad.append(("missing heading: " + ", ".join(miss) if miss else "the headings are out of order") + ". Use STYLE, FIGHTERS / ANCHORS, LOCATION, TIMED BEATS, AUDIO, each on its own line")
    else:
        for part, n in UNDER.items():
            m = re.search(rf"(?m)^[^\n]{{0,60}}?\b{part}\b[^:\n]{{0,60}}(?::|$|, \d)", p)
            if m and not at[n] <= m.start() < at[n + 1]:
                bad.append(f"'{part}' belongs under {HEADINGS[n][0]}")
    if c["model"] == "reference":
        lines = [int(x) for x in re.findall(r"(?m)^Image (\d+) =", p)]
        if lines != list(range(1, len(c["images"]) + 1)):
            bad.append(f"there are {len(c['images'])} pictures but the image lines are {lines or 'missing'}; write one 'Image N = ...' line for each, in order")
        for n in sorted({int(x) for x in re.findall(r"\bImage (\d+)\b", p)}):
            if n > len(c["images"]):
                bad.append(f"the text mentions Image {n}, which doesn't exist")
    shots = re.findall(r"(?m)^SHOT (\d+)[^\n]*?(\d+(?:\.\d+)?)\s*-\s*(\d+(?:\.\d+)?)\s*s", p)
    if not shots:
        bad.append("no shots found; write lines like 'SHOT 1, 0.0-1.7s. ...'")
    else:
        if [int(a) for a, _, _ in shots] != list(range(1, len(shots) + 1)):
            bad.append("the shot numbers don't count up 1, 2, 3")
        end = 0.0
        for a, x, y in shots:
            if abs(float(x) - end) > 0.05:
                bad.append(f"SHOT {a} starts at {x}s but the one before ends at {end:g}s")
            if float(y) - float(x) < 1.0:
                warn.append(f"SHOT {a} is only {float(y) - float(x):.1f}s; about 1.5s or more gives the movement room")
            end = float(y)
        if abs(end - s) > 0.05:
            bad.append(f"the shots end at {end:g}s but the clip is {s}s")
        if len(shots) > max(3, round(s * 0.75)):
            warn.append(f"{len(shots)} shots in {s}s is a lot")
    for who in c["people"]:
        if not re.search(rf"\b{re.escape(who)}\b", p):
            bad.append(f"{who} is in clip.json but not in the prompt")
    low = p.lower()
    for w in RISKY:
        for m in re.finditer(re.escape(w), low):
            if not re.search(r"\b(no|not|never|without|avoid)\b[^.;:]*$", low[max(0, m.start() - 90):m.start()]):
                warn.append(f"'{w}' tends to bring a 3D look")
                break
    for m in re.finditer(r"\b(orbit\w*|circl\w+|rotat\w+|spins? round)\b", low):
        near = low[max(0, m.start() - 60):m.end() + 40]
        if "camera" in near and not re.search(r"\b(no|not|never|without)\b", near):
            warn.append(f"a camera that '{m.group()}' round a person tends to look 3D; use hard cuts")
            break
    if "30 frames per second" not in low:
        warn.append("'30 frames per second' is not in the prompt")
    return bad, warn


def confirm_sheet(folder, c, files):
    from PIL import Image, ImageDraw, ImageFont
    W, H, T, cols = 520, 340, 34, 3
    try:
        font = ImageFont.load_default(size=20)
    except TypeError:
        font = ImageFont.load_default()
    rows = -(-len(files) // cols)
    sheet = Image.new("RGB", (W * cols, (H + T) * rows), "#181818")
    d = ImageDraw.Draw(sheet)
    for i, f in enumerate(files):
        im = Image.open(f).convert("RGB")
        im.thumbnail((W - 10, H - 6))
        x, y = i % cols * W, i // cols * (H + T)
        d.text((x + 8, y + 6), f"{i + 1}. {c['images'][i].get('what', f.stem)}"[:44], fill="white", font=font)
        sheet.paste(im, (x + (W - im.width) // 2, y + T))
    out = folder / "confirm_sheet.jpg"
    sheet.save(out, quality=88)
    return out


def carry_over(a, f):
    """clip.json for the clip that follows another one."""
    prev = Path(a.after)
    st, old = after(prev), json.loads((prev / "clip.json").read_text(encoding="utf-8"))
    rel = lambda x: Path(os.path.relpath((prev / x).resolve(), f.resolve())).as_posix()
    c = {**TEMPLATE, **{k: old[k] for k in ("model", "resolution", "aspect_ratio", "people") if k in old}}
    c["follows"] = Path(os.path.relpath(prev.resolve(), f.resolve())).as_posix()
    c["now"] = {w: {**dict.fromkeys(PERSON, ""), **st["people"].get(w, {}), "mood": ""} for w in c["people"]}
    c["place"] = {**dict.fromkeys(PLACE, ""), **st["places"].get(st["last"].lower(), {})}
    c["screen"] = [{"shot": 1, **{w: f"{c['now'][w]['side']}, facing {st['looks'].get(w, 'camera')}" for w in c["people"]}, "turn": ""}]
    c["images"] = [{**i, "file": rel(i["file"])} for i in old["images"] if i.get("role") in ("style", "look", "character", "place")]
    pic, clip = f / "previous.png", prev / "clip.mp4"
    if clip.is_file():
        cmd = [sys.executable, str(Path(__file__).with_name("look.py")), "last", str(clip), "--out", str(pic)]
        if subprocess.run(cmd + (["--at", str(a.at)] if a.at is not None else [])).returncode:
            die("couldn't save the last frame of " + str(clip))
    else:
        print(f"no {clip} yet: save the last frame you kept as {pic} yourself")
    c["images"].append({"file": "previous.png", "role": "previous", "what": "last frame of " + prev.name})
    c["images"].sort(key=lambda i: ("style", "look", "character", "previous", "place").index(i["role"]))   # same order as the prompt
    if c["model"] == "start_frame":
        c["images"] = [i for i in c["images"] if i["role"] == "previous"]
    return c


def cmd_new(a):
    f = Path(a.folder)
    if a.after and (f / "clip.json").exists():
        die(f"{f} already has a clip.json; nothing was changed")
    f.mkdir(parents=True, exist_ok=True)
    c = carry_over(a, f) if a.after else TEMPLATE
    for name, text in (("clip.json", json.dumps(c, indent=2, ensure_ascii=False)), ("prompt.txt", "")):
        if not (f / name).exists():
            (f / name).write_text(text, encoding="utf-8")
    print("made", f, "- fill in clip.json and prompt.txt")
    print("Still needed: a picture of how this clip ends (role 'end', last in the list), and one 'screen' line per shot.")
    if a.after:
        print("carried over:", "; ".join(f"{w}: {v['clothes']} / {v['injuries']} / holding {v['holding']}" for w, v in c["now"].items()))
        print("place:", c["place"]["name"], "/", c["place"]["damage"])
        print("Compare this with the frames that really came back, and correct 'happens' in the clip before if the drawing went another way.")


def cmd_check(a):
    folder, c, p, files = load(a.folder)
    b1, w1 = check_prompt(c, p)
    b2, w2 = check_pictures(c, files)
    b3, w3, ok = check_story(folder, c, p)
    for w in w1 + w2 + w3:
        print("look at:", w)
    for b in b1 + b2 + b3:
        print("FIX:", b)
    if b1 or b2 or b3:
        sys.exit(1)
    k = code(c, p, files)
    ok += ["Prompt parts, shot times, picture lines and picture sizes are right"]
    for o in ok:
        print("OK:", o)
    print("picture sheet:", confirm_sheet(folder, c, files))
    print("checklist:", checklist(folder, c, k, ok, w1 + w2 + w3))
    left = unticked(folder, k)
    for e in left:
        print("[ ]", e)
    print(f"{c['seconds']} seconds at {c['resolution']} = ${price(c):.2f}")
    if left:
        print("Look at every picture, tick each box in checklist.md that is true, and fix the rest. The order is refused while a box is empty.")
    print("Then show the user the scene card, the picture sheet, the checklist in short and the price. After a clear yes:")
    print(f"code {k}")


def key(a):
    if a.no_key:
        return None
    k = Path(a.key_file).read_text().strip() if a.key_file else os.environ.get("FAL_KEY", "").strip()
    if not k:
        die("no key. Set FAL_KEY or use --key-file. Never type the key in the chat.")
    return k


def call(url, k, body=None):
    if not re.match(r"https://([a-z0-9-]+\.)*fal\.run/|http://127\.0\.0\.1:\d+/", url):
        die("unexpected address, key not sent")
    h = {"Content-Type": "application/json"}
    if k:
        h["Authorization"] = "Key " + k
    req = urllib.request.Request(url, data=json.dumps(body).encode() if body else None, headers=h)
    try:
        with urllib.request.urlopen(req, timeout=120) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        t = e.read().decode(errors="replace")[:600]
        hint = {401: "The key is wrong or missing.", 403: "The key has no access, or the balance is empty.", 422: "The service refused this order. See references/troubleshooting.md."}.get(e.code, "")
        die(f"{e.code} {hint} {t}")
    except urllib.error.URLError as e:
        die(f"can't reach {url.split('/')[2]}: {e.reason}. In a cloud session this address may need to be allowed in the environment's network settings.")


def cmd_send(a):
    folder, c, p, files = load(a.folder)
    b1, _ = check_prompt(c, p)
    b2, _ = check_pictures(c, files)
    b3, _, _ = check_story(folder, c, p)
    if b1 or b2 or b3:
        die("the check fails. Run: clip.py check " + str(folder))
    if a.code.upper() != code(c, p, files):
        die("wrong code. Something changed since the check, or it was never run. Check again and ask the user again.")
    left = unticked(folder, code(c, p, files))
    if left:
        die("the checklist isn't finished:\n  [ ] " + "\n  [ ] ".join(left))
    if (folder / "order.json").exists() and not a.again:
        die("this clip was already ordered. Use fetch, or make a new clip folder. (--again orders and pays a second time)")
    k = key(a)
    uri = ["data:image/%s;base64,%s" % ({".png": "png", ".webp": "webp"}.get(f.suffix.lower(), "jpeg"), base64.b64encode(f.read_bytes()).decode()) for f in files]
    body = {"prompt": p, "duration": c["seconds"], "resolution": c["resolution"]}
    if c["model"] == "reference":
        body.update(image_urls=uri, aspect_ratio=c["aspect_ratio"])
    else:
        body["start_image_url"] = uri[0]
        if len(uri) > 1:
            body["end_image_url"] = uri[1]
    r = call(f"{QUEUE}/{MODELS[c['model']]}", k, body)
    if "status_url" not in r or "response_url" not in r:
        die("unexpected answer: " + json.dumps(r)[:400])
    r = {x: r.get(x) for x in ("request_id", "status_url", "response_url")}
    (folder / "order.json").write_text(json.dumps({**r, "price": round(price(c), 2)}, indent=2))
    print(f"ordered, ${price(c):.2f}. Next: clip.py fetch {folder}")


def cmd_fetch(a):
    folder = Path(a.folder)
    if not (folder / "order.json").exists():
        die("nothing ordered in this folder yet")
    o, k, t0 = json.loads((folder / "order.json").read_text()), key(a), time.time()
    while True:
        s = call(o["status_url"], k)
        if s.get("status") == "COMPLETED":
            break
        if s.get("status") not in ("IN_QUEUE", "IN_PROGRESS"):
            die("the order failed: " + json.dumps(s)[:500])
        if time.time() - t0 > a.minutes * 60:
            print(f"still {s['status']}. Run fetch again later; the order keeps going.")
            return
        time.sleep(a.every)
    if s.get("error"):
        die("the order failed: " + str(s["error"])[:500])
    r = call(o["response_url"], k)
    v = (r.get("video") or {}).get("url")
    if not v:
        die("no video in the answer: " + json.dumps(r)[:500])
    raw = folder / "clip_with_sound.mp4"
    with urllib.request.urlopen(v, timeout=300) as i, open(raw, "wb") as f:     # no key here
        while b := i.read(1 << 20):
            f.write(b)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(raw), "-an", "-c:v", "copy", str(folder / "clip.mp4")], check=True)
    if r.get("draft_id"):
        o.update(draft_id=r["draft_id"], draft_expires_at=r.get("draft_expires_at"))
        (folder / "order.json").write_text(json.dumps(o, indent=2))
        print("draft: the same take can be bought in 1080p for a short time (see draft_expires_at in order.json)")
    print("got", folder / "clip.mp4")
    look = Path(__file__).with_name("look.py")
    subprocess.run([sys.executable, str(look), "ends", str(folder)])         # planned and real first and last frames, side by side


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    for n, f in (("new", cmd_new), ("check", cmd_check), ("send", cmd_send), ("fetch", cmd_fetch)):
        s = sub.add_parser(n)
        s.add_argument("folder")
        s.set_defaults(f=f)
        if n == "new":
            s.add_argument("--after", help="the clip this one follows")
            s.add_argument("--at", type=float, help="second in that clip where the cut ends")
        if n in ("send", "fetch"):
            s.add_argument("--key-file")
            s.add_argument("--no-key", action="store_true")
        if n == "send":
            s.add_argument("--code", required=True)
            s.add_argument("--again", action="store_true")
        if n == "fetch":
            s.add_argument("--minutes", type=float, default=9)
            s.add_argument("--every", type=float, default=8)
    a = ap.parse_args()
    a.f(a)


if __name__ == "__main__":
    main()
