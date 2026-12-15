#!/usr/bin/env python3
"""One Formula, Same Face — writes entry.txt: a reusable AI image formula
locking one character's face, the style, and the light."""
import os
from pathlib import Path

ENTRY = """SAME FACE — NARA VOSS (change only [slots])
FACE (verbatim): Nara Voss, 29, heart face, wide-set amber eyes #B7791F, dark brows, mole under left eye, full lower lip, copper side-part bob #A85B2A, silver streak, right temple, olive skin #C68E5E
STYLE+LIGHT: gouache storybook, flat shapes, ink outline, brush grain; warm 3200K late-afternoon light upper-left, soft shadow, thin rim; waist-up, 50mm
TEMPLATE: [FACE]+[STYLE+LIGHT]+[SCENE]+[POSE]+[OUTFIT: rust/cream/teal]+[PROP]; ref sheet, face weight high, seed fixed
NEGATIVE: different person, face/hair/age change, beauty filter, makeup, extra fingers, color shift
S1 rainy tram stop, rust coat, umbrella, glancing back
S2 market stall, cream apron, tasting soup, laughing
S3 rooftop garden, teal overalls, watering herbs, kneeling
CHECK: 1 likeness—mole+streak present, spacing same? 2 light—shadows lower-right, warm not blue? 3 palette—copper/amber/rust, no new hue? Any NO: raise ref weight, narrow slot, regenerate—never edit locks."""

REQUIRED = [
    "NARA VOSS", "verbatim", "#B7791F", "#A85B2A", "#C68E5E",
    "3200K", "upper-left", "[SCENE]", "[POSE]", "[OUTFIT", "[PROP]",
    "NEGATIVE", "S1 ", "S2 ", "S3 ",
    "likeness", "light—", "palette", "never edit locks",
]


def main() -> None:
    assert len(ENTRY) <= 1000, f"entry too long: {len(ENTRY)} chars"
    assert len(ENTRY.encode("utf-8")) <= 1000, "entry over 1000 UTF-8 bytes"
    for token in REQUIRED:
        assert token in ENTRY, f"missing coverage token: {token}"
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(f"entry.txt written: {len(ENTRY)} chars")


if __name__ == "__main__":
    main()
