![make.fun](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d.svg)
![rank](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/airdropmenn-max/scene-locked-milo-animation-formula/rank.svg)
![reward](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/airdropmenn-max/scene-locked-milo-animation-formula/reward.svg)

# Scene-Locked: The Milo Animation Formula — One Cat, One Sound, One Light

Entry for the [make.fun bounty](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d): a compact, repeatable formula for AI animation video that locks one character, one sound, and one look across every scene — applied scene by scene to *Milo the Orange Cat and the Rain Lantern*.

## How it works

`main.py` (Python 3.13, stdlib only) writes the formula text to `/output/entry.txt`
(or `$MAKEFUN_OUTPUT_DIR/entry.txt` when set), with a built-in self-check that
the text is 1–1000 characters.

```sh
python3 main.py
```

## The formula (991 chars)

- **Character lock:** one MILO CARD, pasted verbatim into every prompt — small ginger tabby, amber eyes, red scarf, round ears, short tail; same card + seed 7 + same ref still in every shot, never reworded.
- **Prompt template:** `"[MILO CARD] + [beat] + [camera] + [light] | [sound]"` — 16:9, 24fps, 5s clips, storybook.
- **Sound lock:** rain bed −18 LUFS + lantern hum 220 Hz in every scene; piano motif A minor, 72 BPM, one voice "Milo-calm"; mix rain/hum/music/voice −18/−24/−20/−12 LUFS.
- **Scenes:** S1 rainy street → S2 lantern shop → S3 first flame → S4 shared light — each with action + camera + light + its own sound line, all on the same card.
- **Pipeline:** card → stills (Flux) → clips (Kling 2.1, seed 7) → last-frame carry → grade+mix (DaVinci) → check card/seed/hum per scene.

See [VARIANTS.md](VARIANTS.md) for the candidate texts and why the final was chosen.

## License

MIT
