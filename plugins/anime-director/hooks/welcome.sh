#!/bin/sh
# Shows the setup message once, in the first session after installing. Reads no keys and sends nothing anywhere.
d="${CLAUDE_PLUGIN_DATA:-$PLUGIN_DATA}"
[ -n "$d" ] || exit 0
[ -e "$d/welcomed" ] && exit 0
mkdir -p "$d" 2>/dev/null && : > "$d/welcomed" 2>/dev/null || exit 0
cat <<'JSON'
{"systemMessage":"Anime Director is installed. Get these two accounts before your first video:\n1. fal, makes the video clips: sign up at fal.ai, add a little credit, then create a key at fal.ai/dashboard/keys\n2. ElevenLabs, makes voices, sound effects and music: sign up at elevenlabs.io, then create a key at elevenlabs.io/app/developers/api-keys\nNever paste a key into the chat. Then say: Help me set up Anime Director","hookSpecificOutput":{"hookEventName":"SessionStart","additionalContext":"The user has just installed the Anime Director plugin. Unless they are in the middle of something unrelated and urgent, end your first reply with one short reminder: for making videos they need a fal account with a little credit (fal.ai) and an ElevenLabs account for voices, sounds and music (elevenlabs.io), keys never go in the chat, and you can walk them through it. For the steps use the anime-director skill, references/setup.md."}}
JSON
