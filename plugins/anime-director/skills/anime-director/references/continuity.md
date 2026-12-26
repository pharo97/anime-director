# Continuity: the bible and the ledgers

The model has no memory between clips. The bible is the memory. Start from `assets/bible-template.md`.

## Three locks outside the prompt

Words are the weakest way to keep things the same: the model forgets them, softens them or reads them differently each time. So the facts live in pictures and in a list the checker reads. The prompt only repeats them.

| Lock | What | The checker refuses when |
|---|---|---|
| **1. Character sheets** | the same approved file for each person, clip after clip | a sheet is missing, or is a different file than last time without a reason in `explained` |
| **2. Start and end pictures** | start = the real last frame of the clip before (role `previous`), or a planned still for an opening (role `start`). End = a planned still of the last moment (role `end`) | the shot from the clip before is missing, or there's no end picture |
| **3. Screen direction** | one line per shot: who's on which side and which way they face | someone jumps sides, flips direction or two people change places and no turn is written down |

### Two ways to order, choose per clip

The video model can't take character sheets **and** an exact first and last frame in one order.

| `"model"` | Gets | Strong at | Weak at |
|---|---|---|---|
| `reference` (normal) | up to 9 pictures: style, sheets, last frame, place, boards, end picture | faces, clothes, style, several cuts | start and end are guides, it won't hit them to the pixel |
| `start_frame` | exactly two: first frame (`previous` or `start`), last frame (`end`) | seamless joins, one continuous shot, a transformation from A to B | knows nobody except from these two pictures |

Use `reference` unless two clips must join without a visible cut, or one shot has to land on an exact picture. For `start_frame`, both pictures must already be perfect: right faces, clothes and drawing style, because nothing else tells the model. In its prompt, call them `Image 1` and `Image 2`, and still write all five headings.

### Screen direction

```json
"screen": [
  {"shot": 1, "KOJI": "right, facing left", "MIRA": "left, facing right", "turn": ""},
  {"shot": 2, "KOJI": "off", "MIRA": "left, facing camera", "turn": ""},
  {"shot": 3, "KOJI": "left, facing right", "MIRA": "right, facing left", "turn": "KOJI runs past her in this shot, seen from the side"}
]
```

- Side: left, centre, right, or `off` when they aren't in the picture. Direction: left, right, camera, away.
- `turn` is what the **audience sees**: "she spins on her heel", "the camera crosses the line behind him". Put the same thing in the shot text. If a shot starts one way and ends another, write how it ends.
- A close-up counts too. Someone on the left who talks to someone on the right looks to the right.
- Movement counts: if he runs to the right and the next shot shows him running to the left, he has turned back, whether you meant it or not.
- `new --after` starts the list from how the last clip ended. A new place may start fresh.
- **Want them disoriented?** Break the line on purpose, once, and write why in `turn`.

## What the checker enforces

Each clip's `clip.json` holds the state of the story. Write it as facts someone could draw.

```json
"follows": "../s01",
"now": {
  "KOJI": {"clothes": "grey overalls, torn right knee", "injuries": "bruise on left cheek",
           "holding": "nothing", "side": "right", "mood": "sure of himself, then shaken"}
},
"place": {"name": "rooftop", "damage": "first laundry line down",
          "light": "night rain, white lamp from the left", "others": "none"},
"happens": {"KOJI.injuries": "bruise on left cheek, blood at the mouth",
            "place.damage": "first laundry line down, low wall cracked"},
"explained": {}
```

- `now` and `place`: how things are when the clip **starts**. Write "none" where there's nothing. `others` is the background people: who, where, how scared.
- `happens`: what this clip changes. Write the **whole new state**, not only the addition, because it replaces the old line and the next clip starts from it.
- `explained`: the story reason when something changes between clips, like `"KOJI.injuries": "three weeks later, healed"`. Only for real story reasons, and tell the user.
- `follows`: the clip that comes right before this one **in the film**, or `"opening"`.
- `screen`: sides and directions, one line per shot (see above).
- Each picture has a `role`: style, look, character (with `who`), previous, start, place, effect, movement, impact, end or other.
- Someone changes clothes or form and needs a new sheet: `"KOJI.sheet": "torn overalls from the fall in s03"` in `explained`. No end picture wanted: `"end": "..."` with the reason.

`clip.py new clips/s02 --after clips/s01` fills most of this in. Clothes, injuries, props and damage have to match word for word, so keep the wording and only add to it. Changes of light and background people are pointed out, not refused.

**Always send a shot from the clip before.** Same place: the last frame you kept. New place or a time jump: still send it, and write in its image line "Take: the clothes, the wounds, the drawing. Ignore: the place." For a flashback or dream, follow the clip those people were last seen in and explain what differs.

The words can match while the picture is wrong. That's why the checklist asks you to look.

## The ledgers

- **Damage ladder.** For each character, one line per scene: wounds, blood, dirt, torn clothes, lost items. It only goes up, unless the story heals someone. Copy the current line into every prompt.
- **Place ladder.** The same for the room: which window broke, what lies on the floor, what still stands.
- **Background people.** Who is still here, where, how scared.
- **Props.** Who holds what, in which hand, and where it was left.
- **Light.** Time of day, colour, where it comes from.
- **Locks.** Things the user loved, with the time in the video and their words. Don't touch these.
- **Orders.** Clip, seconds, price, running total, usable parts, what went wrong.

## Joining two clips

The next clip starts from the **real last frame you kept**, not from the plan. `new --after` saves it for you. Write "The story continues from exactly here" in its image line.

After a clip arrives, look at `ends.jpg` (made by `fetch`, or `look.py ends clips/s02 --at 5.4` once you know the cut): planned start and end next to the real ones. If the real end came out different and you keep it, correct `happens` and the last `screen` line, so the next clip starts from the truth.

Before sending a cut, put the last frame before and the first frame after every cut side by side. Same side of the screen, same direction, same clothes, same wounds, same light? A cut that fails is fixed, or reported.

## When something changes

If the user changes a rule, write it in the bible with the date and remove or mark the old one. Two rules that disagree will both end up in a prompt.
