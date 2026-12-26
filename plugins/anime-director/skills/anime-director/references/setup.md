# Set up the accounts

Do this once, before the first project. Planning, character sheets, research and prompts work without any account, so nobody has to wait for this.

| Account | What for | Needed? |
|---|---|---|
| **fal** (fal.ai) | runs the video model that draws the clips | Yes, to order clips from here. Otherwise paste the prompts and pictures into Kling's own app |
| **ElevenLabs** (elevenlabs.io) | voices, sound effects, music | Yes, for sound made from here. A silent clip works without it |
| Firecrawl | research and reference pictures | No, a helpful extra |

## Steps for the user

Give these one account at a time.

**fal**
1. Sign up at fal.ai.
2. Add a little credit under billing. An 8 second draft was about $0.53 in December 2026, so a few dollars is enough for a first scene. They choose the amount and pay themselves.
3. Create a key at fal.ai/dashboard/keys.

**ElevenLabs**
1. Sign up at elevenlabs.io.
2. Create a key at elevenlabs.io/app/developers/api-keys. The free plan had 10,000 credits a month in December 2026 and doesn't cover commercial use, so check elevenlabs.io/pricing before a video that earns money.

## Where the keys go

Never in the chat, never in a project file, never in a prompt. Names: `FAL_KEY` and `ELEVENLABS_API_KEY`.

| They use | Put the keys |
|---|---|
| Claude Code or Codex on their own computer | in environment variables, set in their own terminal, then restart the app. Or each key alone in a private text file outside the project; `clip.py` takes fal's with `--key-file` |
| Claude Code in the cloud | in the environment's settings, as a secret for `queue.fal.run` and one for `api.elevenlabs.io`. If you have a tool that opens a secure key form, use it. If the network adds the key itself, call `clip.py` with `--no-key` |
| A normal chat on the Claude website or app | usually no way to order from there. Prepare prompts and pictures; they paste them into Kling's app, and make voices on the ElevenLabs website |

If someone pastes a key into the chat anyway, don't repeat it. Ask them to delete that key on the site and make a new one.

## Check

See whether a key is there without showing it:

```bash
for k in FAL_KEY ELEVENLABS_API_KEY; do [ -n "$(printenv $k)" ] && echo "$k is set" || echo "$k is missing"; done
```

Then say in one line what works now and what's still missing. Don't place a test order: that costs money and needs a yes like any other.
