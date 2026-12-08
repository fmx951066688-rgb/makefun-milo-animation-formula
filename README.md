# Scene-Locked: The Milo Animation Formula

[![make.fun · u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
[![rank](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/fmx951066688-rgb/makefun-milo-animation-formula/rank.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
[![reward](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/fmx951066688-rgb/makefun-milo-animation-formula/reward.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)

Entry for the make.fun bounty
[Scene-Locked: The Milo Animation Formula](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d):
write the formula that makes AI animation video of Milo the Orange Cat
and the Rain Lantern hold character, sound and visual quality scene
after scene.

- **Prize:** $2, 3 places (1st $0.91 / 2nd $0.64 / 3rd $0.45)
- **Final:** 2026-12-09 13:25 CST (2026-12-09 05:25 UTC)

## The formula

> MILO FORMULA — 'Milo the Orange Cat and the Rain Lantern': 5x5s, 24fps, 16:9.
> PROMPT: [CAT]+[SOUND]+Scene:[VISUAL]. Camera:[SHOT].
> CAT (verbatim every scene): 'Milo, orange tabby, round face, amber eyes, white chest, pink nose, white tail tip; 2 heads tall, chubby; 3D Pixar fur, #E8893B.'
> SOUND (verbatim every scene): 'Rain: light patter -18dB. Lantern hum: 120Hz drone -24dB. Music: piano+strings, 72bpm, one motif. Ambience: thunder.'
> LOOK: amber lantern vs blue rain; teal-orange grade; fog; shallow focus.
> FLOW: 1) Midjourney v6 --ar 16:9 --seed 42, keyframe/scene. 2) Runway Gen-4, motion 3/10. 3) ElevenLabs, stability 0.45. 4) Resolve: teal-orange LUT, -14 LUFS. 5) QC: frame 1 vs last, same cat.
> SCENES: 1) Rainy alley, Milo under awning; wide; rain+hum. 2) Lantern glows in puddle; close-up; hum rises. 3) Milo carries lantern; tracking; piano in. 4) Lantern on door; low angle, flares; hum swells. 5) Street glows amber, Milo asleep; crane up; rain fades, music ends.

**979 characters, 981 bytes.** SHA-256 of `entry.txt` (two runs, byte-identical):
`639baecace61b2d7ae8ce92726e3b939c2127b6f3d12eeb9831ea05cca64c925`

## Why this formula works

- **Prompt formula, scene by scene:** one template line
  (`[CAT]+[SOUND]+Scene:[VISUAL]. Camera:[SHOT].`) is applied to all five
  scenes, from the first rainy street to the lantern's glow.
- **Character lock:** the CAT block is pasted verbatim into every prompt —
  same orange tabby, same face, same proportions (2 heads tall), same fur
  colour (`#E8893B`) — so the cat cannot drift between shots.
- **Sound lock:** the SOUND block is pasted verbatim too — rain at -18dB,
  the lantern's 120Hz hum at -24dB, one piano+strings motif at 72bpm —
  carried through every scene and mixed down in the workflow.
- **Concrete workflow:** named tools with settings — Midjourney v6
  (`--ar 16:9 --seed 42`), Runway Gen-4 (motion 3/10), ElevenLabs
  (stability 0.45), DaVinci Resolve (teal-orange LUT, -14 LUFS) — plus a
  QC step (frame 1 vs last) a stranger can run without guessing.
- **Visual quality:** one look held end to end — warm amber lantern light
  against cool blue rain, teal-orange grade, fog, shallow focus.

## Run

```sh
python3 main.py
# or write to a custom directory:
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

This writes the formula to `$MAKEFUN_OUTPUT_DIR/entry.txt`
(default `/output`), with no trailing newline. Deterministic:
two runs produce byte-identical output.

## License

MIT — see [LICENSE](LICENSE).
