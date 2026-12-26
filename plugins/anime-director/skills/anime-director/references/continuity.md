# Continuity: the bible and the ledgers

The model has no memory between clips. The bible is the memory. Start from `assets/bible-template.md`.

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
- Each picture has a `role`: style, look, character (with `who`), place, effect, movement, impact, previous or other.

`clip.py new clips/s02 --after clips/s01` fills most of this in. Clothes, injuries, props and damage have to match word for word, so keep the wording and only add to it. Changes of side, light and background people are pointed out, not refused.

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

The next clip starts from the **real last frame you kept**, not from the plan. Save it, use it as the last picture, and write "The story continues from exactly here".

Before sending a cut, put the last frame before and the first frame after every cut side by side. Same side of the screen, same direction, same clothes, same wounds, same light? A cut that fails is fixed, or reported.

## When something changes

If the user changes a rule, write it in the bible with the date and remove or mark the old one. Two rules that disagree will both end up in a prompt.
