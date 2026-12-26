# Writing the prompt

## Contents
1. The idea
2. The parts, in order
3. The fixed paragraphs, ready to paste
4. Full example: a fight
5. Full example: comedy
6. Checks before you order

## 1. The idea

You're writing a brief for a talented animator who has never seen the story. Be exact about facts (who, where, clothes, sides, damage, order of events, time). Be free about drawing: let the animator choose poses, in-betweens and the flashy bits.

"He punches him" gives a weak punch. A list of joint positions gives a stiff puppet. What works is weight, cause and result: "All his weight goes into it. The fist sinks into the stomach, his body folds round it, feet leave the floor, he flies back and takes the bench with him."

Prompts that worked ran 5,000 to 10,000 characters. Very short ones lost the look. Every line should still earn its place: a pile of rules that contradict each other is worse than none.

## 2. The parts, in order

Every prompt has five headings, always in this order, each on its own line:

**STYLE → FIGHTERS / ANCHORS → LOCATION → TIMED BEATS → AUDIO**

| Heading | What goes under it |
|---|---|
| **STYLE** | YOUR JOB, DRAWING STYLE, MOTION and FRAME (fixed text), colours and mood, the image lines for the style and look pictures |
| **FIGHTERS / ANCHORS** | one image line per character sheet, the image line for the last frame of the clip before, WHO IS WHERE, CONTINUITY (copied from `now` in `clip.json`), HANDS AND BODIES, PEOPLE (the headcount) |
| **LOCATION** | the image line for the place, PLACE: where exactly, light, damage right now |
| **TIMED BEATS** | STORY in 2 or 3 sentences with the feeling, image lines for movement, power and impact boards and the end picture, SHOTS with times |
| **AUDIO** | fixed text plus the natural sounds |

Anchors are the things that must not change: faces, clothes, wounds, props, sides, and the last frame. For a calm scene, write `CHARACTERS / ANCHORS`.

Number the pictures in the same order, so the prompt reads 1, 2, 3 from top to bottom: style, look, characters, previous shot, place, then movement, power or impact, and the end picture last. An image line looks like this: `Image 3 = MIRA, her sheet. Take: face, hair, body, clothes. Ignore: the text.`

### Adding a technique

The technique skills give lines marked with these same headings. Lines that say "add" join the fixed paragraph with that name. POWER or SPELL lines go under TIMED BEATS, before SHOTS, next to the image line for their board. Then read the whole prompt once: if two lines disagree (arms never stretch, but this form stretches), say who is the exception.

### Writing shots

Each shot: `SHOT 2, hard cut on the kick, 1.8-3.4s. Low, close to the floor, looking up.` Then who does what, why, and how it ends.

- 4 to 6 shots for 8 to 10 seconds. About 1.5 seconds or more each, so there's a wind-up, an action and a follow-through.
- Times follow on without gaps and add up to the clip length.
- Change distance and angle on every cut. Cut on a movement that carries on in the next shot.
- Start from the last frame of the previous clip. End on the end picture, and make that something that leads into the next one, not two people standing.
- Say the side and direction in the shot whenever it matters: "KOJI on the right, facing left". It has to match the `screen` list in `clip.json`.
- One place and one time of day per clip.
- Add about half a second at the front: the picture grid can flash up there and gets trimmed.

## 3. The fixed paragraphs, ready to paste

Change the image number to match your style picture.

```
STYLE
2D animation, 30 frames per second. YOUR JOB: you are the animation director and lead key animator of a top Japanese action TV series. We are the writers: the images and notes only tell you who the people are, where they stand, what they wear, the light and what happens. Do not copy, trace, pan over or move our images. Redraw everything from zero in your own full anime style, choose the poses, the in-betweens and the most exciting way to draw each moment.

DRAWING STYLE, same from first frame to last: exactly the drawing of Image 1. Crisp tapered black ink lines, thick outside and thin inside; flat colour; ONE hard-edged shadow shape cut across face and arms; big solid blacks; angular faces, sharp expressive eyes; hand-painted soft backgrounds. No 3D, no CG models, no soft gradients or shine on skin. Every single drawing has the quality of a poster frame.

MOTION: fluid, full, expressive animation. Nobody slides or glides: weight shifts, anticipation, a fast stretched smear, overshoot, settle. Hair, cloth and smoke never stop moving. Faces act.

FRAME: full screen film from the first frame. Never show the reference images, panels, grids or captions. No writing anywhere.

FIGHTERS / ANCHORS
(image lines, WHO IS WHERE, CONTINUITY)
HANDS AND BODIES: every character has exactly two arms and two hands with five fingers. An arm stays joined to its own shoulder and never swaps side, stretches or passes through a body. When two people touch, both keep their full shape and size and nothing melts together.

LOCATION
(image line, PLACE)

TIMED BEATS
(STORY, image lines, SHOTS)

AUDIO
No music, no spoken words. Only natural sounds:
```

## 4. Full example: a fight

Original characters, 8 seconds, 9 pictures. With the pictures and the state filled in, this text passes the checker.

```
STYLE
2D animation, 30 frames per second. YOUR JOB: you are the animation director and lead key animator of a top Japanese action TV series. We are the writers: the images and notes only tell you who the people are, where they stand, what they wear, the light and what happens. Do not copy, trace, pan over or move our images. Redraw everything from zero in your own full anime style, choose the poses, the in-betweens and the most exciting way to draw each moment.
DRAWING STYLE, same from first frame to last: exactly the drawing of Image 1 and Image 2. Crisp tapered black ink lines, thick outside and thin inside; flat colour; ONE hard-edged shadow shape cut across face and arms; big solid blacks; angular faces, sharp expressive eyes; hand-painted soft backgrounds. No 3D, no CG models, no soft gradients or shine on skin. Every single drawing has the quality of a poster frame.
MOTION: one unbroken chain. Every dodge is already the start of the counter. Weight shifts, anticipation, a fast stretched smear, overshoot, settle. Hair, coat and dust never stop moving. The pace climbs until the last hit.
FRAME: full screen film from the first frame. Never show the reference images, panels, grids or captions. No writing anywhere.
COLOURS AND MOOD: cold blue night, hard white light, everything else drained; the only warm thing is the skin.
Image 1 = STYLE BOARD, frames of hand-drawn action animation. Take: line, hard shadow, colour, energy. Ignore: the people, the clothes, the grid.
Image 2 = OUR LOOK, finished frames of our own film. Take: exactly this line, shadow and colour. Ignore: the grid.

FIGHTERS / ANCHORS
Image 3 = MIRA, her sheet. Take: face, short white hair, slim build, long green coat, bandaged left hand. Ignore: the text, the lines.
Image 4 = KOJI, his sheet. Take: face, shaved head, broad build, grey work overalls, steel toolbox gloves. Ignore: the text, the lines.
Image 5 = the last frame of the previous scene. The story continues from exactly here.
WHO IS WHERE: MIRA on the left with the water tank behind her, KOJI on the right in front of the low wall, three steps apart, facing each other. They keep these sides until the last shot. Nobody else is on the roof.
CONTINUITY: MIRA: green coat wet, bandage on the left hand, no wounds. KOJI: overalls torn at the right knee, a bruise on the left cheek from the scene before, both gloves on. Nothing heals, nothing is repaired.
HANDS AND BODIES: every character has exactly two arms and two hands with five fingers. An arm stays joined to its own shoulder and never swaps side, stretches or passes through a body. MIRA strikes with her bandaged LEFT hand. When they touch, both keep their full shape and size and nothing melts together.
PEOPLE: exactly two people in every shot, MIRA and KOJI.

LOCATION
Image 6 = THE ROOFTOP, our place. Take: the water tank left, the laundry lines, the low wall right, the wet floor. Ignore: nothing.
PLACE: the rooftop of Image 6, night, light rain, one hard white lamp from the left, blue city glow behind. The first laundry line is already torn down and lies in the puddle.

TIMED BEATS
STORY: KOJI has chased MIRA up to the roof and thinks she has nowhere left to go. She stops running. For the first time he sees that she was never scared of him. The feeling is a trap closing.
Image 7 = HOW THEY FIGHT, six moments in order. Take: low stances, circling hands, how one move flows into the next. Ignore: the people, the clothes, the grid.
Image 8 = IMPACT DRAWINGS. Take: dense ink, hatching, colour flips. Ignore: the grid.
Image 9 = HOW THIS CLIP ENDS. Take: where both are, which way they face, the damage, the light. The last shot arrives there. Ignore: it for every shot before the last, never show it early.
SHOTS, 8 seconds in total
SHOT 1, 0.0-1.7s. Very low, right behind KOJI's boots, wide lens. He charges, every step throws up water. Far ahead, small, MIRA stands still and slowly turns her head.
SHOT 2, hard cut on his swing, 1.7-3.3s. Close, over MIRA's shoulder. His huge right fist fills the picture. She drops under it, her coat still where her head was, and her bandaged left hand is already travelling to his elbow.
SHOT 3, cut on the same movement, 3.3-5.0s. From above, wet sheets blurred close to the lens. She turns his own weight round, two short strikes to the ribs, he stumbles, swings back wildly, tears a sheet down between them.
SHOT 4, hard cut, 5.0-6.6s. Side of the face, extreme close up through the torn sheet: MIRA's eye. Then the heel of her hand goes through the cloth into KOJI's chest. For four frames the picture turns into four different ink drawings like Image 8, dense and detailed, the hit stays at the same spot.
SHOT 5, hard cut, 6.6-8.0s. Wide and high. KOJI folds round the hit, leaves the ground and flies back to the right, water ripped off the floor behind him, the low wall cracks as he lands against it. MIRA, on the left, is already walking towards him.

AUDIO
No music, no spoken words. Only natural sounds: rain, boots in water, cloth, breath, one deep hit, cracking concrete.
```

## 5. Full example: comedy

What changes for a funny scene: the actors' faces carry it, timing beats camera tricks, and the drawing is allowed to break.

```
TIMED BEATS
STORY: KOJI has spent all day repairing the vending machine. MIRA buys one drink and it falls apart. He isn't angry, he is destroyed. This is FUNNY.
SHOTS, 8 seconds in total
SHOT 1, 0.0-2.0s. Wide, flat and calm like a postcard. KOJI wipes his forehead, proud. MIRA steps in from the left and presses one button. A can drops. Clunk.
SHOT 2, hard cut, 2.0-3.6s. Extreme close up on KOJI's proud smile. Behind him, out of focus, the machine leans slowly out of the picture. His smile stays. One eye begins to twitch.
SHOT 3, hard cut on the crash, 3.6-6.0s. Low angle, his face blows up huge into the lens: blank white eyes, giant mouth, every tooth drawn, his hands claw at his head. For a blink he is a tiny simple doodle.
SHOT 4, hard cut, 6.0-8.0s. Back to the same calm wide picture. He is on his knees in the parts. MIRA opens her can, takes a sip, and pats his head once.
```

Put the other four headings round it, with the same fixed paragraphs and image lines. Useful extras: an "acting" picture showing how far the faces may go, a sudden change of drawing style for one beat, a calm shot straight after a loud one.

## 6. Checks before you order

`python scripts/clip.py check` catches headings or parts that are missing or out of order, wrong picture counts, bad times and words that tend to cause a 3D look. It can't judge taste. Ask yourself:

- Would an animator who only has this brief draw the right scene?
- Do the pictures and the words agree on every coat, wound, side and light?
- Does every shot give a feeling, not only an action?
- Is anything in here only because a previous clip went wrong, and no longer needed?
