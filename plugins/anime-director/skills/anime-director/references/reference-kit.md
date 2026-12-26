# The reference kit

The biggest lever on quality. The model takes up to 9 pictures. Spend them well.

## Contents
1. What goes in the kit
2. Character sheets and mock-ups
3. Places and damage
4. Style and look boards
5. Power and effect boards
6. Building boards
7. Rules that prevent bad pictures

## 1. What goes in the kit

| Slot | Picture | What the model takes from it |
|---|---|---|
| 1 | **Style board**: 4 to 8 frames of the kind of 2D drawing you want | line, shadow, colour, energy |
| 2 | **The look**: finished frames of your own approved shots | your exact finish. The strongest picture you have, once it exists |
| 3, 4 | **One sheet per character** in the scene | face, hair, body, clothes |
| 5 | **Last frame of the previous clip**. For the opening: a start picture | where the story continues from |
| 6 | **The place**, fully drawn, in its state right now | layout, light, damage |
| 7 | **Power, effect or movement board** for this scene | shape, colour, how it moves |
| 8 | **Impact board**, only if there is a heavy hit | hit drawings |
| last | **End picture**: a still of how this clip should end | sides, directions, wounds, damage, light at the end |

Keep this order: it follows the prompt (style, fighters and anchors, location, timed beats). With more or fewer characters the numbers move. Nine is the limit: with three characters, put movement and impact on one board.

**The end picture.** Make it before the order, with an image model, from things that are already approved: the character sheets, the place, and the last frame of the clip before. Same drawing style as the film, no sketch, no text. It costs cents and shows the user the result before the expensive step. Check it as strictly as a sheet: clothes, wounds, which hand, which side. Once you have a good one, it can become the start picture of the clip after, if the video really ended there.

Before you have approved frames, use one heavily inked action drawing of your own characters as slot 2.

Don't thin this out to make room for words. When we replaced the inked page with a weaker one, left out our own frames and used a dark blurry room, the result turned 3D at once. Putting them back fixed it.

## 2. Character sheets and mock-ups

Ask the user for a mock-up first. If they have one, it is the truth: hair, build, skin tone, clothes. Don't redesign it.

A good sheet has:
- **the full body**, front, side and back. Heads-only sheets make bodies drift and grow muscles
- the head from the front, side and three-quarter
- 3 or 4 heads with the expressions used most; the rest go on an expression sheet
- close-ups of things that must stay right: an earring, a tattoo, a watch and which wrist it's on
- plain light background, flat colours, the same drawing style as the film
- height next to the other characters
- as little text as possible

Write a short lock beside each sheet: "Short curly hair, never straight. Slim, not bulky. Two chains until scene 9, then one." The words and the sheet back each other up.

Make new versions when the character changes: torn shirt, wounded, powered up. An old sheet pulls the character back to clean clothes.

**Expression sheet.** One per main character: 6 to 9 heads, same angle and size, each labelled in your notes, not on the picture. Cover calm, amused, smug, angry, furious, shocked, hurt, exhausted, plus the one face that is only theirs. Ask how *this* person gets angry: does the jaw lock, or do the eyes go wide? How far may it go: subtle, or full comedy with blank eyes and a giant mouth? In an order, crop the two or three faces this scene needs next to the body sheet, so it still counts as one picture.

**When the mock-up is thin,** ask for what's missing instead of inventing it: back of the outfit, shoes, hair from the side, height next to the others, which side the watch or scar is on. If the user doesn't know, draft two options and let them pick.

To create either sheet, use any image model with the briefs in `assets/character-sheet-brief.md`. Show it and get a yes before it goes near a video order. Fix sheets while they cost cents.

## 3. Places and damage

- One **wide, fully drawn, well-lit** picture of the room, plus one or two other angles.
- A simple **map** from above: doors, windows, furniture, where each person stands, where the camera usually is. It settles who is on the left.
- A **damage picture** after each big event. Best source: frames from your own last clip.

Avoid empty, murky or blurred places. The model fills them with smooth 3D fog.

## 4. Style and look boards

**Style board:** 4 to 8 frames with bold ink, hard shadows, strong colour and clear action. Mix faces, bodies in motion and effects. Pick frames for how they are drawn, not for who is in them.

**Style notes.** Before the board, write down what you see in the user's favourites, so it isn't just "anime": how thick the line is, how many shadow steps, how big the blacks are, how eyes and hair are drawn, how backgrounds are painted, how bright or dusty the colours are. Show the user and ask what they love most.

**Colour and mood board.** One row per mood in the story, such as calm day, tension, fight, dream, aftermath: a frame or two, the main colours and the light. `look.py palette` pulls the colours with their codes. Put the codes and one line of feeling in the bible, and name the mood in each prompt: "cold blue shadows, one hot red light, everything else drained".

```bash
python scripts/look.py palette style/colours.jpg calm.jpg fight.jpg dream.jpg
```

**Movement board:** consecutive frames from a good fight, dance or run, in order. Helps with choreography.

**Look board:** your own best frames. Update it when the user loves something new, and drop frames that no longer match.

## 5. Power and effect boards

One board per power: how it starts, full strength, how it moves, how it ends. If the user sent a clip for a power, take the frames from that clip. Remove the original character, text and logos by cropping.

Write a line about what the power is and what it costs: "Heavy black smoke, violet edge, he comes apart into it, no spiral, no portal." Say what it must not look like if there's an obvious wrong version.

## 6. Building boards

```bash
python scripts/look.py board style/board.jpg a.jpg b.jpg c.jpg d.jpg --cols 2
```

Two columns, up to 8 pictures, thin gaps. In the prompt, call the pictures "1", "2", "3" from left to right, top to bottom.

## 7. Rules that prevent bad pictures

- **Pictures must agree with the words.** If the picture shows a clean shirt and the text says torn, the picture usually wins. Fix the picture.
- **Crop the wrong part out.** "Ignore the person on the right" is weak; a crop is certain.
- Remove captions, watermarks, logos and interface bits.
- Each picture: at least 300 pixels on the short side, width divided by height between 0.42 and 2.4, under 30 MB.
- Shaded or shiny pictures bring back the 3D look, even a small one of a prop.
- In the prompt, every picture gets one line: what it is, what to take, what to ignore.
