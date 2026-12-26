---
name: animation-styles
description: Choose the kind of 2D animation for a scene or a single beat - snappy or fluid timing, on ones twos and threes, held drawings, smears, rough sketchy lines, watercolour or painted stills, flat graphic colour, thick ink, chibi comedy, retro cel look. Use it for animation style, 2D style, sakuga, frame rate feel, timing, "make it smoother", "make it more anime", mixed styles in one film, dream or memory looks, or when motion looks floaty, stiff, too smooth or 3D.
---

# 2D animation styles

**What makes it work:** the way a thing is *moved* tells as much as what it does. Choose one house style, then break it on purpose for single beats, and come back.

The finished file always plays at 30 frames per second. What changes is **how many new drawings** there are in a second. That is what gives the feeling.

## Timing

| Feel | New drawings | Use for |
|---|---|---|
| **Full** | nearly every frame | the hero moment, water, cloth in a storm, one lavish turn |
| **Snappy** (standard for action) | about every second frame, with sudden jumps in distance | fights, runs, jumps |
| **Crisp** (standard for acting) | about every third frame | talk, walking, gestures |
| **Held** | one drawing stands, only hair, eyes, breath or mouth move | tension, authority, calm |
| **Freeze** | nothing | the instant to remember |

Even spacing looks like a computer. Good movement is **slow, slow, gone, overshoot, settle**: long hold in the wind-up, one or two stretched drawings for the action, then a soft end. Mixing speeds inside a shot is good: her coat full, her body snappy, the background still.

Video models tend to come out too smooth and floaty. Ask for *poses that hold and then snap*, and measure the result: `look.py motion` in the main skill counts new drawings per second. You can't set the exact number in the prompt.

## Looks

| Look | How it's drawn | Good for |
|---|---|---|
| **Clean TV action** | tapered ink line, flat colour, one hard shadow, painted background | the base for most things |
| **Heavy ink** | brush lines, big blacks, white flashes, hatching | duels, death, impact |
| **Rough and loose** | outline breaks up, double lines, colour spills over, body stretches | rage, panic, letting go |
| **Nearly no inner lines** | flat shapes, simple bodies, all in the movement | very fast, wide fights |
| **Graphic** | two or three flat poster colours, silhouettes, patterns | power-ups, introductions, dreams |
| **Watercolour or pastel** | pale washes, white paper at the edges, thin line | memory, childhood, afterlife |
| **Pencil** | bare grey sketch lines that tremble | fear, things not finished, a mind breaking |
| **Painted still** | one rich gouache or crayon painting, no movement | the instant before or after |
| **Paper and stencil** | cut-outs, texture, jerky movement | legends, backstory |
| **Simple comedy** | dot eyes, blob body, thick wobbly outline | a joke, half a second to two |
| **Older cel look** | slight grain, muted paint colours, strong black shade, soft halo round lamps | nostalgia, city nights |

## Changing style without a mess

- **One base, one guest** per scene. Two at the very most.
- The change happens on a **cause**: a blow, a word, closed eyes.
- Something stays the same across the change: pose, colour of the coat, place in the frame. Otherwise it looks like another film.
- Come back with a hard cut to normal, usually wide and quiet.
- A guest look lasts as long as its feeling. A joke is short, a memory may run a whole clip.

## Moving things well

- **Weight:** heavy bodies start late and stop late. Light ones hang at the top.
- **Lead and follow:** eyes, head, shoulders, hand. Hair and cloth come last and overshoot.
- **Smear:** one long stretched drawing between two clear poses. Never on a held pose.
- **Silhouette test:** if the pose filled with black doesn't read, choose another pose.
- **Loops** for hair, rain and flags are fine. Redraw face and hands instead.
- **Effects have their own rhythm:** fire quick and irregular, smoke slow, sparks gone at once.

## Paste into the prompt

House style for acting:

```
STYLE
MOTION: hand-drawn TV timing. Clear key poses that hold for a moment, then snap to the next one with a single stretched smear drawing, a small overshoot, and settle. While a pose holds, only hair, eyes, breath and cloth keep moving. Never evenly smooth, never floating, nobody drifts.
```

Breaking into rough:

```
STYLE
DRAWING STYLE, add: when KOJI loses control, and only then, the drawing changes with him: his outline breaks into several rough trembling pencil and brush lines, colour spills over the edges, his arms stretch in the smears. Everything returns to clean ink on the last cut.
TIMED BEATS
SHOT: close, clean and still. KOJI's jaw tightens. A single line of his cheek starts to tremble.
SHOT: on his shout the whole drawing turns rough: thick broken lines, scribbled shade, his body leaning so far that it almost falls out of the picture.
SHOT: hard cut, wide, clean ink again, quiet painted roof. He stands there breathing, small.
AUDIO
A breath held, a rough shout without words, then wind.
```

A memory in watercolour:

```
STYLE
DRAWING STYLE, add: the second shot alone is a memory in pale watercolour: thin broken pencil line, two or three washed colours, edges fading into white paper, no hard shade. All other shots stay in the normal style.
TIMED BEATS
SHOT: close on MIRA's bandaged hand. She turns it over. Her eyes close.
SHOT: memory. The same hand, small, a child's hand in exactly the same place in the picture, held by a bigger one. Only their sleeves and the grass move.
SHOT: hard cut back, the same framing, her hand alone. She closes it.
AUDIO
Rain, then nothing but soft wind, then rain again.
```

A painted freeze:

```
TIMED BEATS
SHOT: MIRA leaps from the tank, coat wide open, sun behind her. At the highest point all movement stops and the picture becomes one rich hand-painted still with thick visible brush strokes and rough paper edges, deep orange and blue. It stays, completely still.
SHOT: hard cut back to normal animation. She has already landed, dust round her feet.
AUDIO
Wind that cuts off, silence during the still, then the landing.
```

## Make it your own

Tie a look to a person or a truth: "only MIRA's memories are watercolour", "whoever lies is drawn too cleanly". Write it in the bible.

## Pictures to prepare

The style board for the house look, plus **one** picture of the guest look showing your own character. Say in its image line which shot it's for. Without that sentence it leaks into the entire clip.

## What goes wrong

| You see | Change |
|---|---|
| Floaty, too smooth | "key poses that hold, then snap", shorter shots, one clear action each |
| Slideshow | too many holds: name what keeps moving |
| Guest look spreads everywhere | "the second shot alone", name the others as normal |
| Turns 3D in a fast turn | cut on the turn, or a smear, no camera move |
| Face changes in the rough part | keep hair shape and coat colour in the line |

*From: stills of the clips named in the other skills, breakdowns by animators, and an article on Osamu Dezaki, who made the painted freeze famous. Stills show the look, not the timing: the table of new drawings is common animation practice, and our own measurements of a finished episode.*
