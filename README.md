# Anime Director

![A fighter swings a giant red scythe across a frozen hall, in 2D anime style](images/hero.jpg)

**You write and direct. The AI animates.** This plugin turns Claude or Codex into your co-director for 2D anime videos: character sheets, shot plans, prompts, checks, editing and sound.

It comes from making a real seven-minute episode, *Killing the Vibe*. The picture above is a frame from it.

**Install it:** [Claude](#install-in-claude) · [Codex](#install-in-codex) · [Accounts you need](#get-these-two-accounts) · [First scene](#make-your-first-scene)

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

Codex may ask you to review the plugin's start-up hook. It only shows the setup message below, once. It reads no keys and sends nothing.

Already in Codex? Type `/model` and pick **GPT-6.3 Astra**. It's OpenAI's newest Astra model as of December 2026. OpenAI calls it its most capable model yet for visual design. If it isn't in your list, update Codex, or use GPT-6.2 Sol. Which models you get depends on your plan.

## Get these two accounts

1. **fal** makes the video clips. Sign up at [fal.ai](https://fal.ai), add a little credit, then create a key at [fal.ai/dashboard/keys](https://fal.ai/dashboard/keys).
2. **ElevenLabs** makes voices, sound effects and music. Sign up at [elevenlabs.io](https://elevenlabs.io), then create a key at [elevenlabs.io/app/developers/api-keys](https://elevenlabs.io/app/developers/api-keys).

**Never paste a key into the chat.** Say "Help me set up Anime Director" and it shows you where the keys go. You can start planning before you have them.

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

## How every prompt is written

**Style → Fighters/Anchors → Location → Timed Beats → Audio**

Always these five parts, in this order. Anchors are what must stay the same: faces, clothes, wounds, sides and the last shot of the scene before.

## Camera, light, fights and powers

28 technique skills. Each covers how it's drawn, how it moves, its light and sound, and gives lines ready for the prompt. Just describe the scene; the right ones are picked up.

**For any scene**

| Ask for | Skill |
|---|---|
| Camera work, angles, shots | `camera-and-shots` |
| Light, shading and colour that carry the mood | `light-and-mood` |
| Conversations, confessions, awkward silence | `talking-scenes` |
| Settings, quiet montages, build-ups | `places-and-build-ups` |
| Kinds of 2D animation, memory and dream looks | `animation-styles` |
| Line art in the spirit of Kubo and Kishimoto | `manga-line-art` |

**Fights and powers**

| Ask for | Skill |
|---|---|
| Thousand-Year Blood War light and shading | `ink-and-glow` |
| Bleach and Zoro sword fights | `sword-fights` |
| Naruto and One Piece fights | `fist-fights` |
| Wano-style impact frames | `impact-frames` |
| Black Flash | `black-spark-hits` |
| Thragg's charged punch (Invincible) | `vortex-punch` |
| Sukuna-style fighting | `ruthless-slasher` |
| Gojo-style fighting, Limitless | `untouchable-space-power` |
| Domain Expansion | `domain-worlds` |
| Any transformation or power-up | `transformation-moments` |
| Demon mode, hollow Ichigo | `dark-takeover` |
| Armour haki, Gear 4 | `black-armour` |
| Gear 5 energy | `cartoon-power-form` |
| Nine-Tails modes | `beast-cloak-form` |
| Susanoo | `spirit-armour` |
| Itachi-style genjutsu | `eye-illusions` |
| Deadman Wonderland blood | `living-blood` |
| Spiritual pressure and kido | `pressure-and-spells` |
| Logia bodies: fire, ice, sand, light and more | `elemental-bodies` |
| Hand seals, clones, substitution, summoning, sealing, reanimation | `ninja-techniques` |
| Fire Force and fire style | `fire-animation` |
| Lightning bending, Chidori, Enel | `lightning-animation` |

They teach the technique for *your* characters. No show's characters, names or pictures are included, and none go into the prompts. This is a fan-made tool with no link to those shows or their makers.

## The checklist before every order

The order is refused until all of this is right:

- A shot from the scene before is in the order, so the story carries on
- Clothes, injuries, props and room damage match how the last scene ended, unless the story explains the change
- Everyone has a character sheet, the same approved one as last time, and there's a style picture
- There's a picture of how the clip should end
- Nobody swaps sides or turns round between shots unless you see it happen
- Your assistant has looked at every picture and ticked off faces, wound sides, expressions, mood, colours and background people
- You've said yes to this exact version. Change anything, and it asks again

## What you need

- **Claude or Codex**
- **A [fal](https://fal.ai) account** with some credit, to order clips. Or use Kling's own app and paste in the prompts.
- **For the editing tools:** Python 3.8+, ffmpeg, and `pip install pillow numpy opencv-python-headless`
- **An [ElevenLabs](https://elevenlabs.io) account** for voices, sounds and music
- **Optional:** Firecrawl for research

An 8 second draft cost about $0.53 on fal in December 2026. Prices change, so check first.

No keys are included. Never paste a key into a chat.

## Play fair

Use your own characters, ask friends before you base one on them, and use stock voices. Check the rights to songs and logos before you post.
