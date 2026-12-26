# Anime Director

![A fighter swings a giant red scythe across a frozen hall, in 2D anime style](images/hero.jpg)

**You write and direct. The AI animates.** This plugin turns Claude or Codex into your co-director for 2D anime videos: character sheets, shot plans, prompts, checks, editing and sound.

It comes from making a real seven-minute episode, *Killing the Vibe*. The picture above is a frame from it.

**Install it:** [Claude](#install-in-claude) · [Codex](#install-in-codex) · [First scene](#make-your-first-scene)

## Install in Claude

**Claude app or website**

1. Download [`anime-director.zip`](https://github.com/pharo97/anime-director/raw/main/download/anime-director.zip). Don't unzip it.
2. Open [claude.ai/customize/plugins](https://claude.ai/customize/plugins).
3. Choose **Add** (or **New**), then **Upload plugin**, and pick the zip.

**Claude Code**

```
/plugin marketplace add pharo97/anime-director
/plugin install anime-director@anime-director
```

## Install in Codex

1. In a terminal, add the plugin:

   ```
   codex plugin marketplace add pharo97/anime-director
   codex plugin add anime-director@anime-director
   ```

2. Start a new session with **GPT-6.3 Astra**, the model we suggest:

   ```
   codex -m gpt-6.3-astra
   ```

Already in Codex? Type `/model` and pick **GPT-6.3 Astra**. It's OpenAI's newest Astra model as of December 2026. OpenAI calls it its most capable model yet for visual design. If it isn't in your list, update Codex, or use GPT-6.2 Sol. Which models you get depends on your plan.

## Make your first scene

Start a new chat and say:

> I'm new. Help me make my first anime scene.

It asks for your story, characters and style, then walks you through one short clip. New to this? Read the [five-minute tutorial](plugins/anime-director/TUTORIAL.md) ([PDF](download/ANIME_DIRECTOR_TUTORIAL.pdf)).

## How it works

1. You tell the scene.
2. It asks for mock-ups, faces, drawing style, colours and moods. What you don't have, it researches.
3. It builds character sheets, expression sheets and style boards. You approve them.
4. It runs the checklist below.
5. You see the shots, the sheets and the price. **You say yes.** Nothing is ordered before that.
6. One clip comes back. It checks the frames, and you give notes.
7. What you love gets locked. Then sound, music and the final cut.

## The checklist before every order

The order is refused until all of this is right:

- A shot from the scene before is in the order, so the story carries on
- Clothes, injuries, props and room damage match how the last scene ended, unless the story explains the change
- Everyone has a character sheet, and there's a style picture
- Your assistant has looked at every picture and ticked off faces, wound sides, expressions, mood, colours and background people
- You've said yes to this exact version. Change anything, and it asks again

## What you need

- **Claude or Codex**
- **A [fal](https://fal.ai) account** with some credit, to order clips. Or use Kling's own app and paste in the prompts.
- **For the editing tools:** Python 3.8+, ffmpeg, and `pip install pillow numpy opencv-python-headless`
- **Optional:** Firecrawl for research, ElevenLabs for voices and sound

An 8 second draft cost about $0.53 on fal in December 2026. Prices change, so check first.

No keys are included. Never paste a key into a chat.

## Play fair

Use your own characters, ask friends before you base one on them, and use stock voices. Check the rights to songs and logos before you post.
