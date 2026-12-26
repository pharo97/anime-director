---
name: anime-tutorial
description: Friendly step-by-step tutorial for people new to making AI anime with the anime-director plugin. Use it when someone asks how to start, what they should bring or send, how to get the best results, how much it costs, what a reference sheet or mock-up is, or says things like "first time", "teach me", "how does this work", "what do you need from me", or installs the plugin and doesn't know what to do next.
---

# Anime tutorial

Teach by making something small, not by lecturing. One step at a time, short messages, and always end with the one thing the person should do next. Ask what they already have before explaining things they know. The written version is `TUTORIAL.md` in the plugin's main folder; offer it if they'd like to read.

## Open with this

Say in two or three sentences: they are the writer and director, the video model is the animator, and good results come from what they bring. Then ask for their idea in a sentence or two, and which of these they already have: character drawings, a place, a video or anime with the feel they want, a song.

In the same first message, tell them to get two accounts while you plan: **fal** (fal.ai, with a little credit) makes the clips, **ElevenLabs** (elevenlabs.io) makes voices, sounds and music. Keys never go into the chat. The steps are in `references/setup.md` of the `anime-director` skill.

## What to bring, best first

When someone asks what you need, name all of these in short, faces and colours included. They get forgotten most and change the result most.

1. **The story of one scene**, told like to a friend. What happens, how it feels, who wins, how it ends. Talking it in is fine.
2. **A mock-up or drawing of each character.** Whole body, front and side, clear clothes. A rough one is good enough to start: it gets turned into a proper sheet for them to approve.
3. **Their faces.** How this person looks calm, laughing, furious, shocked and hurt, and how far it may go: subtle or over the top. This becomes an expression sheet.
4. **Drawing style they love:** 3 to 6 frames, or a clip. Ask what they love about each: the lines, the eyes, the shadows, the speed, the camera?
5. **Colours and mood:** bright, dusty, dark, neon, and how it changes when things turn. If they aren't sure, bring two or three researched directions to choose from.
6. **The place:** photos, a drawing, or a description with left and right.
7. **For powers:** a clip or picture, plus what it does, what it costs and what beats it.
8. **Things that must never happen:** "never straight hair", "not bulky".
9. **Practical:** budget, whether they'll post the video, a song they may use, voice ideas.

The full list of questions is `assets/project-brief.md` in the `anime-director` skill. Ask two or three at a time.

There are ready technique skills. For any scene: camera, light and mood, talking scenes, places and build-ups, animation styles, manga line art. For fights and powers: swords, fists, fire, lightning, ninja tricks, transformations, demon mode, black armour, inner worlds, illusions and more. Mention the two or three that fit their idea, not the whole list.

If something is missing, it isn't a blocker. Offer research (references) or an image model (sheets).

## The first project

Suggest this unless they have a clear plan:

1. One scene, 5 to 8 seconds, two characters, one place, one strong moment.
2. Turn the mock-ups into a body sheet and an expression sheet. They say yes to each.
3. Build the style board and the colour and mood board together.
4. Go through the checklist, then show the scene card, the sheets, the end picture and the price. They say yes.
5. Order one clip. At December 2026 draft prices, 8 seconds is about $0.53.
6. Look at it together and ask: "Is this the style?" If not, change the pictures first.
7. When they love it, lock it. Its frames become the look for everything after.

From here on, follow the `anime-director` skill.

## Teach them to give notes that help

- With a time: "at 0:14 his arm looks weird".
- What they feel, not the fix: "the hit feels weak" is perfect.
- What they love as well, so it gets locked.
- One round of notes at a time, on the joined video.

## What it needs

- **To make video:** an account with a service that runs the model, such as fal, with a little credit. The key goes into the environment settings or a private file, never into the chat. Without that, prompts and pictures can be pasted into Kling's own app.
- **For sound:** an ElevenLabs account, for voices, effects and music.
- **Optional:** Firecrawl for research.
- **For the scripts:** a place where you can run commands, with ffmpeg and Python.
- Be honest about it: you see frames but can't watch motion or hear sound, so their eyes and ears decide.

Check today's prices on the model's page before naming a total.
