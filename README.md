# Dossier

**Long-form documentaries that play like cinema, not slides.**
**Documentário longo que parece cinema, não slide.**

Dossier is a [Claude Code](https://claude.com/claude-code) skill for narrated, faceless YouTube videos of 10+ minutes about film, TV and game franchises. It packs the method behind a 24-minute James Bond franchise documentary (211 scenes, 16 blocks, 49 official clips) into six stages: story, archive, voice-locked staging, screen, sound and final check.

The skill is written in Brazilian Portuguese.

## What's inside

```
skills/dossier/
├── SKILL.md              the method: 6 stages, lessons after release, costly mistakes
├── references/
│   ├── historia.md       anomaly, master question, recurring mechanism, block chain, promise log
│   ├── tela.md           scene molds, fills, veil, kinetic type, tones per block, camera, fixed frame
│   ├── som.md            breathers with original audio, music bed, SFX, mix and master
│   └── motor.md          architecture of a canvas engine where every frame is a function of t
└── scripts/
    └── cama.py           original suspense music bed (A minor, 92 bpm), optionally ducked under a voice
```

## Two ideas

1. **The story moves by questions.** An anomaly opens the video; every block pays one question and opens the next; every promise in title, thumbnail and hook has a block that pays it.
2. **The screen is cinema.** Real footage dominates, 2 or 3 layers are always moving, one idea per screen, one color tone per block.

| Slide deck | Dossier |
|---|---|
| Background, title and photo enter and stop | 2–3 layers always moving |
| Flat color background | The image itself, blurred and darkened, or the trailer in slow motion |
| Dark box behind text | Radial veil only behind the text |
| Whole sentence at once | Kinetic type in the rhythm of the voice |
| Same cut every time | Transition chosen by the block's tone |
| Same color all video | One tone per block, never repeated by a neighbor |

## Install

```bash
git clone https://github.com/bnthrxrp/dossier.git
cp -r dossier/skills/dossier ~/.claude/skills/
```

Then ask Claude Code for a long-form franchise video, or say "isso está com cara de slide". The skill loads on its own.

## Music bed

```bash
pip install numpy scipy
python3 skills/dossier/scripts/cama.py --dur 300 --out cama.wav
python3 skills/dossier/scripts/cama.py --voz narracao.wav --out cama_mix.wav
```

The second form follows the voice: 24 dB under speech, 17 dB under in pauses.

## Notes

- Bond is used only as a case study. No footage, logos or music from any franchise is included.
- Clips from official sources may trigger Content ID. The skill's guidance is to mute the claimed music in YouTube Studio rather than dispute.

## License

MIT
