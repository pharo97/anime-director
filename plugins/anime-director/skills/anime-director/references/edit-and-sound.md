# Edit, sound and export

## Contents
1. Cutting
2. Free fixes
3. Colour and light
4. Sound: order of work
5. Voices
6. Effects
7. Music
8. Mix and export

## 1. Cutting

- Keep one edit list: for each piece the clip, start, end and where it sits. Picture, sound and captions all read from it, so when one frame goes, everything behind it moves too.
- Remove the sound from clips before joining. `clip.py fetch` does this for you.
- Clips come at 24 frames per second. `scripts/finish.py fps30` makes 30: after every fourth frame it adds one, a sharp in-between where the movement is clear, a repeat where it isn't. It never blends two drawings into mush.
- Trim into the action and out before it dies. Never cut a move in half.
- Send one joined video in story order, with short notes by time.

## 2. Free fixes

Before paying again, try: trimming, mirroring, a faster or slower moment, an impact drawing over a bad frame, a cutaway to something you own, a colour change. Painting over faces usually looks worse than the problem.

## 3. Colour and light

Grade once per mood, not per clip: warm for calm, cold when it turns, one strong colour for each power. Match neighbours across every cut. Add sun glare, haze or fog only where a light source is in the picture. Keep the blacks black and leave skin flat.

## 4. Sound: order of work

1. Lock the picture. Sound made for an unlocked picture gets made twice.
2. Go through the video and write a cue sheet (`assets/cue-sheet.csv`): time, what is seen, mood, sounds, voice, music.
3. Show it to the user as a list by time. Get a yes.
4. Voices, then effects, then music.
5. Mix, listen by section with the user, fix by timestamp.

You can't hear. Check loudness and timing by measuring, check words with speech-to-text, and tell the user which moments need their ears.

## 5. Voices

- Stock voices only. Write a line about each: age, energy, how they talk. Let the user choose from short samples.
- Acting directions in brackets work with current ElevenLabs voices: `[furious] [shouting] You broke it!` Make two or three takes of the important lines.
- **Out loud:** some of the room in it. **Thoughts:** close, dry, quiet, no echo, everything else steps back.
- Add breaths, grunts and a gasp. Few and well placed.
- Start talking on the frame where the mouth or the body starts.

## 6. Effects

Build a big moment in layers:
1. a rush of air in the 6 to 8 frames before
2. the crack exactly on the contact frame
3. a deep thump under it
4. a tail: glass, dust, stones, cloth

A moment of silence before the biggest hit makes it bigger. Generated sounds often start late, so line up the loudest point, not the start of the file.

Give each power its own family of sounds. Don't forget the small things: steps, cloth, doors, a bag dropping. Background people make noise too, and go quiet when they're scared. Describe effects by material and size: "thick stained glass slowly cracking under huge pressure, tiny shards tinkling". "Epic impact" gets a generic sound.

## 7. Music

- Plan it as a list of moods with times, and say where there is no music.
- One track per section, with the change on a cut, a hit or a door. Never restart a song by accident.
- Describe style, tempo and instruments, not artist names.
- If the user brings their own song, use it as it is and say where it starts.

## 8. Mix and export

- Voices on top. Music about 5 to 8 dB under voices and effects, and it dips when someone talks.
- Peaks below the maximum, no clipping.
- `scripts/finish.py phone in.mp4 out.mp4` makes a version that plays on any phone. Keep a master at higher quality.
- Before sending: right length, 30 frames per second, sound from start to end, captions spelled right, no picture grid left, no black or frozen frames.
