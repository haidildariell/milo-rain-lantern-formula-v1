# Scene-Locked: The Milo Animation Formula

[![Scene-Locked: The Milo Animation Formula](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
[![Rank](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/haidildariell/milo-rain-lantern-formula-v1/rank.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
[![Reward](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/haidildariell/milo-rain-lantern-formula-v1/reward.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)

https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d

A repeatable 4-scene formula for a short animation about Milo, a plump orange tabby cat, and a hanging rain lantern on a wet 1950s cobblestone street at teal dusk.

## How the formula works

- **Lock string (verbatim):** every prompt starts with the same lock string describing Milo (orange tabby, cream chest, green eyes, white sock paws, short tail) and the setting (wet 1950s cobblestone street, teal dusk, one hanging rain lantern), so the cat and the street stay consistent across all scenes.
- **4 scenes:** S1 establishes Milo under an awning in heavy rain (wide, Midjourney v6); S2 has Milo touch the lantern as amber glow rises (Runway Gen-3 image-to-video); S3 floats the lantern before him in a slow dolly-in; S4 pulls back on a crane shot as Milo walks beneath the lantern and the street glows.
- **Sound lock:** one continuous track — rain loop, a 120Hz lantern hum from S2, a cello theme in D minor, no dialogue, a purr in S4.
- **Workflow / LUT:** hero frame first, one clip per scene, a single LUT (teal shadows, amber highlights), mix bed at -14 LUFS, all shots at 24fps. If the cat drifts, re-roll seed 77 on the first frame only.

## Run

```bash
python3 main.py
```

This writes the formula text to `/output/entry.txt` (UTF-8, 990 characters, no trailing newline). Set `OUTPUT_DIR` to write elsewhere, e.g. `OUTPUT_DIR=/tmp/out python3 main.py`. The program validates the text is 1–1000 characters and prints the character and byte counts.
