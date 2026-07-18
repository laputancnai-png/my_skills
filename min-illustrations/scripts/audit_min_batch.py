#!/usr/bin/env python3
"""Audit a batch of Min illustration images before video assembly."""

from __future__ import annotations

import argparse
import json
import math
from pathlib import Path

from PIL import Image, ImageDraw, ImageOps


MIN_BYTES = 150_000
MIN_AVG_BYTES = 500_000
TARGET_RATIO = 16 / 9
RATIO_TOLERANCE = 0.04


def image_files(image_dir: Path) -> list[Path]:
    exts = {".png", ".jpg", ".jpeg", ".webp"}
    return sorted(path for path in image_dir.iterdir() if path.suffix.lower() in exts and path.is_file())


def inspect_image(path: Path) -> dict[str, object]:
    with Image.open(path) as im:
        width, height = im.size
    ratio = width / height if height else 0
    size = path.stat().st_size
    warnings: list[str] = []
    if abs(ratio - TARGET_RATIO) > RATIO_TOLERANCE:
        warnings.append(f"aspect ratio {ratio:.3f} is not close to 16:9")
    if size < MIN_BYTES:
        warnings.append(f"file is suspiciously small: {size} bytes")
    return {
        "file": str(path),
        "width": width,
        "height": height,
        "bytes": size,
        "warnings": warnings,
    }


def make_contact_sheet(paths: list[Path], output: Path) -> None:
    if not paths:
        return
    thumb_w, thumb_h = 360, 203
    label_h = 32
    pad = 12
    cols = min(4, max(1, math.ceil(math.sqrt(len(paths)))))
    rows = math.ceil(len(paths) / cols)
    sheet = Image.new("RGB", (cols * (thumb_w + pad) + pad, rows * (thumb_h + label_h + pad) + pad), "white")
    draw = ImageDraw.Draw(sheet)
    for idx, path in enumerate(paths, 1):
        row, col = divmod(idx - 1, cols)
        x = pad + col * (thumb_w + pad)
        y = pad + row * (thumb_h + label_h + pad)
        with Image.open(path).convert("RGB") as im:
            im = ImageOps.contain(im, (thumb_w, thumb_h), Image.Resampling.LANCZOS)
            frame = Image.new("RGB", (thumb_w, thumb_h), "white")
            frame.paste(im, ((thumb_w - im.width) // 2, (thumb_h - im.height) // 2))
        sheet.paste(frame, (x, y))
        draw.text((x, y + thumb_h + 6), f"{idx:02d}  {path.name}", fill=(0, 0, 0))
    output.parent.mkdir(parents=True, exist_ok=True)
    sheet.save(output, quality=92)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--image-dir", required=True, type=Path)
    parser.add_argument("--expected-count", type=int)
    parser.add_argument("--contact-sheet", type=Path)
    parser.add_argument("--report", type=Path)
    args = parser.parse_args()

    paths = image_files(args.image_dir)
    results = [inspect_image(path) for path in paths]
    warnings: list[str] = []

    if args.expected_count is not None and len(paths) != args.expected_count:
        warnings.append(f"expected {args.expected_count} image(s), found {len(paths)}")

    if results:
        avg_size = sum(int(item["bytes"]) for item in results) / len(results)
        if avg_size < MIN_AVG_BYTES:
            warnings.append(f"batch average size is suspiciously small: {avg_size:.0f} bytes")
    else:
        warnings.append("no image files found")

    for item in results:
        for warning in item["warnings"]:
            warnings.append(f"{Path(str(item['file'])).name}: {warning}")

    if args.contact_sheet:
        make_contact_sheet(paths, args.contact_sheet)

    report = {
        "image_dir": str(args.image_dir),
        "count": len(paths),
        "expected_count": args.expected_count,
        "images": results,
        "warnings": warnings,
        "manual_visual_checks_required": [
            "Min must look like the same recurring character across the full contact sheet.",
            "Check face shape, rounded-rectangle glasses, cap, hair, T-shirt fit, front-left-chest-only red heart, jeans, shoes, watch, body proportions, and line density.",
            "Reject the batch if it looks like several different people wearing similar Min hats.",
        ],
    }

    if args.report:
        args.report.parent.mkdir(parents=True, exist_ok=True)
        args.report.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    else:
        print(json.dumps(report, ensure_ascii=False, indent=2))

    return 1 if warnings else 0


if __name__ == "__main__":
    raise SystemExit(main())
