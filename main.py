"""Milo Animation Formula — make.fun entry.

Writes the formula text to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output). Deterministic, standard library only, no network.
"""

import os
from pathlib import Path

ENTRY = (
    "MILO FORMULA \u2014 'Milo the Orange Cat and the Rain Lantern': 5x5s, 24fps, 16:9.\n"
    "PROMPT: [CAT]+[SOUND]+Scene:[VISUAL]. Camera:[SHOT].\n"
    "CAT (verbatim every scene): 'Milo, orange tabby, round face, amber eyes, white chest, pink nose, white tail tip; 2 heads tall, chubby; 3D Pixar fur, #E8893B.'\n"
    "SOUND (verbatim every scene): 'Rain: light patter -18dB. Lantern hum: 120Hz drone -24dB. Music: piano+strings, 72bpm, one motif. Ambience: thunder.'\n"
    "LOOK: amber lantern vs blue rain; teal-orange grade; fog; shallow focus.\n"
    "FLOW: 1) Midjourney v6 --ar 16:9 --seed 42, keyframe/scene. 2) Runway Gen-4, motion 3/10. 3) ElevenLabs, stability 0.45. 4) Resolve: teal-orange LUT, -14 LUFS. 5) QC: frame 1 vs last, same cat.\n"
    "SCENES: 1) Rainy alley, Milo under awning; wide; rain+hum. 2) Lantern glows in puddle; close-up; hum rises. 3) Milo carries lantern; tracking; piano in. 4) Lantern on door; low angle, flares; hum swells. 5) Street glows amber, Milo asleep; crane up; rain fades, music ends."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(ENTRY)
    print(f"characters: {len(ENTRY)}")


if __name__ == "__main__":
    main()
