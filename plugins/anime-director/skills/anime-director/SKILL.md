---
name: anime-director
description: Plan, direct, order, check, cut and score 2D anime-style videos made with an AI video model (Kling through fal, or Kling's own app). Use this whenever someone wants to make an anime scene, episode, fight, AMV-style clip, manga-style animation or animated short, wants character sheets, mock-ups, storyboards or prompts for AI animation, or says their AI anime looks 3D, stiff, off-model or inconsistent, even if they never say "plugin" or "Kling". Also use it to continue, fix, edit or add sound to such a video, and to set up Anime Director (fal and ElevenLabs accounts, keys).
---

# Anime director

You and the user are the **writers and directors**. The video model is the **animation team**.
Pictures tell it who the people are, where they are, what they wear and how the light and powers look. Words tell it what happens, how heavy it feels and why it matters. It then draws the movement itself.

Most bad results come from breaking that split: thin references, or a prompt that asks the model to copy pictures instead of animating a scene.

This method comes from a finished seven-minute episode made from 100 clips. While the reference kit was still being worked out, under a third of the seconds paid for reached the final cut. Once it was right, about two thirds did. So preparation is where the money is saved. The full story is in `references/lessons.md`.

If the user is new or unsure what to bring, use the `anime-tutorial` skill first.

## The loop, for every scene

Do these in order. Steps 1 to 5 are free or nearly free. Step 6 is where money goes.

**First time with this plugin?** Tell the user early which accounts they need: **fal** for the clips and **ElevenLabs** for voices, sounds and music. Steps and where the keys go: `references/setup.md`. Keep planning meanwhile.

0. **Intake, once per project.** Before the first scene, go through `assets/project-brief.md` with the user: mock-ups, faces, drawing style, colours, moods, movement, powers, places, nevers. Ask in small batches, not all at once. What they don't have, you research or draft for approval.
1. **Story.** Get the scene in the user's own words. Write it back in a few lines: what happens, how it feels, what came just before, what comes just after. The user's story wins; offer ideas, don't slip them in.
2. **Characters and mock-ups.** Every person on screen needs an approved sheet. If the user has a mock-up, it leads, always. Each main character also needs an **expression sheet**. Read `references/reference-kit.md`.
3. **References and research.** Collect real pictures for the drawing style, the movement, the place and each power or effect in this scene. Line, colouring and mood are researched too, not only powers. Where the user has none, research it, don't guess: read `references/research.md`.
4. **Shot plan and prompt.** Write the shots, then the prompt. Every prompt runs **Style → Fighters/Anchors → Location → Timed Beats → Audio**, and the checker refuses any other order. Read `references/prompt-guide.md` every time, `references/directing.md` for fights, powers, comedy or acting, and the technique skills this scene needs (next section).
5. **Checklist, then confirm.** Run the checker, look at every picture, tick the checklist, then show the user the scene card and the picture sheet, with the price. Wait for a clear yes. See "The confirm step" below.
6. **Order one clip**, at the draft size.
7. **Look before showing.** Go through the frames (every second or third one, and every one during contact). Say plainly what works, what doesn't and what you couldn't check. See "Checking a clip" below.
8. **Cut it in and lock it.** Send one joined video in story order, never loose clips. Record what the user locked in the bible. The last frame of this clip becomes a reference for the next one.

After the picture is finished: sound, colour, export. Read `references/edit-and-sound.md`.

## Technique skills

Each one says how a thing is drawn, how it moves, its light and sound, which pictures to prepare, and gives lines to paste under the five headings. Read the ones the scene needs *before* writing the prompt.

| The scene has | Use |
|---|---|
| **Any scene:** angles, shot sizes, cuts | `camera-and-shots` |
| **Any scene:** light and colour that change with the feeling | `light-and-mood` |
| People talking, a confession, a goodbye | `talking-scenes` |
| A place, a quiet montage, a slow build-up | `places-and-build-ups` |
| Kind of 2D movement, dream or memory look | `animation-styles` |
| Line, blacks, faces, manga feel | `manga-line-art` |
| Dark, glowing, high-contrast look | `ink-and-glow` |
| Swords, a duel, a slash | `sword-fights` |
| Punches, kicks, a brawl | `fist-fights` |
| One huge deciding hit | `impact-frames` |
| Charged punch that pulls everything in and sends him to the horizon | `vortex-punch` |
| Perfect-timing punch with black sparks | `black-spark-hits` |
| Someone changes form, any kind | `transformation-moments` |
| Demon or masked side takes over | `dark-takeover` |
| Skin or blade hardens to black armour | `black-armour` |
| Bored, cruel fighter who cuts from afar | `ruthless-slasher` |
| Untouchable fighter, space powers | `untouchable-space-power` |
| Someone opens their own inner world | `domain-worlds` |
| Silly, rubbery, overpowering form | `cartoon-power-form` |
| Beast or energy cloak, wild or golden | `beast-cloak-form` |
| Giant see-through guardian | `spirit-armour` |
| Eye power, illusion world | `eye-illusions` |
| Blood as a weapon | `living-blood` |
| Crushing presence, chants, barriers | `pressure-and-spells` |
| A body made of fire, ice, sand, light | `elemental-bodies` |
| Hand signs, clones, summoning, sealing | `ninja-techniques` |
| Any fire | `fire-animation` |
| Any lightning | `lightning-animation` |

**Read `camera-and-shots` and `light-and-mood` for every scene plan.** On top of those, two or three per clip is plenty: usually one look, one kind of scene, one power. More than that and the prompt argues with itself. Change every colour, name and shape to the user's own, and don't add a power the story didn't ask for. The user's own references still beat anything in these skills.

"MIRA" and "KOJI" in the paste lines are examples. Swap in the real characters, their real clothes and the correct image numbers, and give the shots their times.

## Start a project

Create this next to the user's files, using the templates in `assets/`:

```
my-episode/
  BIBLE.md            the one source of truth (assets/bible-template.md)
  characters/         approved sheets
  places/             rooms, streets, maps, damage states
  style/              style board, look board
  effects/            powers, impact frames
  clips/s01/          prompt.txt, clip.json, pictures, result
  final/
```

Write every decision, lock and correction in `BIBLE.md` the moment it is made. Long projects outlive a single conversation, and a forgotten detail costs a paid redo. Reread it before each prompt.

Before planning many scenes, make **one cheap look test**: 5 to 8 seconds, two characters, one strong action. Don't order a second scene until the user says "that's the style". Frames from that clip then go into every later order, and that is what keeps the look steady.

## The confirm step

Never order from a description alone. The user has to see what the animator will get.

Start the clip from the one before it, fill it in, then check:

```bash
python scripts/clip.py new clips/s02 --after clips/s01 --at 5.4   # --at: where the cut ends in s01
python scripts/clip.py check clips/s02
```

`--after` carries clothes, injuries, props, sides and room damage forward, and puts **the last frame you kept into the order**. Every clip except the opening must have that frame. See `references/continuity.md` for the fields.

**Continuity is locked by pictures and by the checker, not by asking nicely in the prompt.** Three locks for every clip: the approved character sheets, a start and an end picture, and a screen direction list with one line per shot. The words in the prompt only repeat what those already fix.

`check` refuses the order when:
- the shot from the clip before is missing
- someone has no character sheet, or there's no style or look picture
- a character's sheet isn't the one used in the clip before
- there's no picture of how the clip should end
- clothes, injuries, props, side, mood, light or room damage aren't written down
- **someone swaps sides or flips direction between shots**, or against the last clip, and no turn or crossing is written down
- **clothes, injuries, props or damage don't match how the last clip ended**, and no story reason is given

If all that passes, it prints the price and writes two files:
- `confirm_sheet.jpg`: every picture, numbered as the model will see it
- `checklist.md`: the things only eyes can judge, such as faces, wound sides, expressions, mood and colours

Open every picture and tick only what is true. An empty box blocks the order. Don't tick in bulk to get past it: these are exactly the mistakes that cost us paid clips.

Then show the user, briefly:

- the scene card (`assets/scene-card.md`): story, shots with times, who is where, clothes and injuries
- the character and reference sheet (`confirm_sheet.jpg`)
- the checklist in one or two lines: "Follows scene 1. KOJI still has the torn knee and bruise, wall still cracked."
- anything you are unsure about
- the price and what is left in the budget

End with one plain question, such as "Order this 8 second clip for $0.53?". A yes covers that clip only. If the prompt or a picture changes afterwards, check again and ask again: the script gives a new code after any change and refuses the old one.

## Ordering

```bash
python scripts/clip.py send clips/s01 --code CODE     # the code from the check, after the user's yes
python scripts/clip.py fetch clips/s01                # waits, downloads, strips the sound
```

If scripts can't run here, or the user prefers Kling's own app, hand over the prompt and the numbered pictures in the same order. Everything else in this skill still applies.

**Keys:** never ask for a key in the chat and never print one. The script reads `FAL_KEY` from the environment, or a private file given with `--key-file`. Keys stay out of project files, prompts and anything you send.

**Money:** say the price before each clip, keep a running total in the bible, and never top up or buy anything. Prices in the script are from December 2026, so check the model's page at the start of a project.

## Checking a clip

```bash
python scripts/look.py sheet clips/s01/clip.mp4          # numbered frames to look through
python scripts/look.py motion clips/s01/clip.mp4         # how many new drawings per second
python scripts/look.py last clips/s01/clip.mp4 --at 5.4  # save one full-size frame
```

`fetch` also makes `ends.jpg`: the planned start and end next to the real ones. If the real end is different, decide: cut earlier, redo, or accept it and correct the ledger.

Look for: soft round 3D bodies, melted hands, an arm joined to the wrong shoulder, someone appearing from nowhere, wrong hair or clothes, healed injuries, swapped sides, sliding feet, and the picture grid showing in the first half second (trim it).

Then make the ledger true: if the clip shows a cut lip nobody planned, or lost a sleeve, write it in that clip's `happens`, so the next clip starts from what the audience really saw. (That changes the clip's code, which doesn't matter once it's ordered.)

Write down usable parts by time. A clip rarely works whole; five good seconds out of eight is a good result. If it fails, say so and find out why before spending again: `references/troubleshooting.md` lists the causes we found. When a clip suddenly looks worse than an earlier one, compare the two orders, pictures first, instead of stacking new rules onto the prompt.

You can see frames, but you can't watch motion or hear sound. Say that when it matters and ask the user to judge those.

## House rules

These are defaults. The user can change any of them.

- **2D, hand-drawn, always.** Never 3D, never a motion-capture feel.
- **30 frames per second** in the finished video, sharp and with lots of movement.
- **Different angles and distances.** No two shots in a row from the same place.
- **The user's own picture or video leads.** Never swap in your own version of something they gave you.
- **Loved shots are locked.** Don't regenerate or "improve" them.
- **Injuries, torn clothes and wreckage add up** and never reset by themselves.
- **Every order carries a shot from the scene before it**, except the opening, and a picture of how it should end.
- **Left stays left.** Sides and directions only change when the audience sees the turn.
- **People in the background stay in the story.** Say where they are and how they react.
- **If a frame is removed, the sound and captions move with it.**
- **No surprises.** Don't add story, holds, zooms or pans nobody asked for.

## People, brands and other shows

- Use original characters. If a character is based on a real person, make sure that person is fine with it, and keep them in friendly, clearly drawn territory.
- Use stock voices. Don't clone or imitate a real person's voice.
- Frames from existing shows are for studying drawing and movement. Never copy their characters, and don't put show, studio or artist names in the prompt.
- If the user plans to post or sell the video, tell them to check the rights to songs, logos and reference material first.

## Working with the user

Many people doing this are on a phone and aren't technical. Keep messages short, show pictures more than text, number the options and use timestamps ("at 0:14"). When they say something looks wrong, look at the frames before explaining. If it was your mistake, say so and put the lesson in the bible.
