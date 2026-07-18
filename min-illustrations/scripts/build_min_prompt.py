#!/usr/bin/env python3
"""Build a stable Min illustration prompt from a short beat brief."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path


STYLE_LOCK = """Generate one standalone 16:9 horizontal Chinese article illustration.

Visual DNA:
Pure white background. Minimalist black hand-drawn line art. Slightly wobbly pen lines. Lots of empty white space. Sparse red/orange/blue handwritten Chinese annotations. Clean absurd product-sketch feeling. No gradients, no shadows, no paper texture, no complex background, no commercial vector style, no PPT infographic look, no cute mascot poster, no children's illustration, no realistic UI."""


CHARACTER_LOCK = """Recurring IP character required:
Personal digital human IP, based closely on the canonical reference image `assets/reference-digital-human-min-canonical.png` / `assets/reference-digital-human-min-nyc-lock.png` if reference-image input is available. This is the user-approved NYC sketch character sheet and is the only identity target. Treat Min as the exact same recurring person in every frame, not a new generic operator. Match the character about 90%: same narrow young male face shape, restrained slight smile, calm serious eyes, rounded-rectangle lightweight glasses, black bangs visible under the cap, sporty baseball cap with the handwritten word "Min" clearly on the front, relaxed loose white cotton T-shirt with natural folds and a small red broken bleeding heart mark only on the front upper-left chest, minimal wristwatch, patchwork textured denim pants with relaxed fit, chunky outdoor-style lace-up sneakers with thick soles, natural tall proportions, and NYC street sketch pencil line quality. The "Min" cap mark and the red broken bleeding heart must not be omitted or moved. Never draw the heart on the back, side-back, sleeves, pants, cap, or anywhere else. If the character is turned away and the front chest is not visible, keep the back of the T-shirt plain and do not show the heart. Use the reference for character identity and sketch density only; do not copy its Times Square background, brand billboards, real logos, English callout labels, or full reference-sheet composition. The current scene, pose, and props may change; the character identity must not. Make him calm, serious, relaxed, slightly deadpan, and a little bizarre, not cute, not a mascot, not a fashion poster."""


CONSTRAINTS = """Color use:
Black for main line art and the digital human. Orange for main flow/path/arrows. Red for the fixed broken bleeding heart mark only when the front upper-left chest is visible, and only sparingly elsewhere for key warnings/problems/results. Blue only for secondary notes or feedback/system state.

Constraints:
One image explains only one core structure. Keep the main subject around 40%-60% of the canvas. Preserve at least 35% blank white space. Use 3-5 short, large, readable Chinese handwritten labels. Do not write a title in the top-left corner. Do not write the structure type on the image. Do not make it a formal diagram, course slide, dense explainer, dashboard, UI screenshot, or generic icon layout. Do not copy prior examples or reuse known case compositions unless explicitly requested; invent a fresh visual metaphor for this specific article. It should be clear but not instructional, interesting but not childish, strange but clean."""


REQUIRED_FIELDS = [
    "theme",
    "structure_type",
    "core_idea",
    "visual_metaphor",
    "digital_human_action",
    "suggested_elements",
    "chinese_labels",
]


def load_brief(path: Path) -> dict[str, object]:
    data = json.loads(path.read_text(encoding="utf-8"))
    missing = [field for field in REQUIRED_FIELDS if not data.get(field)]
    if missing:
        raise SystemExit(f"Missing required field(s): {', '.join(missing)}")
    return data


def as_slash_list(value: object) -> str:
    if isinstance(value, list):
        return " / ".join(str(item) for item in value)
    return str(value)


def build_prompt(brief: dict[str, object]) -> str:
    return f"""{STYLE_LOCK}

{CHARACTER_LOCK}

Theme:
{brief["theme"]}

Structure type:
{brief["structure_type"]}

Core idea:
{brief["core_idea"]}

Visual metaphor:
{brief["visual_metaphor"]}

Composition:
Min must perform the core conceptual action: {brief["digital_human_action"]}. The action should physically explain the idea, not place Min beside a diagram.

Suggested elements:
{as_slash_list(brief["suggested_elements"])}

Chinese handwritten labels:
{as_slash_list(brief["chinese_labels"])}

{CONSTRAINTS}
"""


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--brief-json", required=True, type=Path, help="JSON file with the required beat brief fields")
    parser.add_argument("--output", type=Path, help="Optional output prompt text file")
    args = parser.parse_args()

    prompt = build_prompt(load_brief(args.brief_json))
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(prompt, encoding="utf-8")
    else:
        sys.stdout.write(prompt)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
