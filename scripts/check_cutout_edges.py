#!/usr/bin/env python3
"""
Step 2 Helper (0-Credit QC): Composite transparent PNG cutouts onto a deep dark maroon backdrop
(#240B10) to expose white edge halos, punched-through white cream/lids, and logo distortion.
"""

import argparse
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

DARK_MAROON = (36, 11, 16)


def analyze_cutout(img: Image.Image) -> dict:
    rgba = img.convert("RGBA")
    w, h = rgba.size
    pixels = rgba.getdata()
    total = w * h
    transparent = 0
    semi_white_halo = 0
    for r, g, b, a in pixels:
        if a < 10:
            transparent += 1
        elif 10 <= a <= 220 and r > 225 and g > 225 and b > 225:
            semi_white_halo += 1
    non_transparent = max(1, total - transparent)
    halo_ratio = semi_white_halo / non_transparent
    warnings = []
    if transparent == 0:
        warnings.append("NO_ALPHA_TRANSPARENCY (opaque rectangle, not cut out)")
    if halo_ratio > 0.015:
        warnings.append(f"POSSIBLE_WHITE_HALO ({halo_ratio*100:.2f}% bright semi-transparent edge pixels)")
    return {
        "size": f"{w}x{h}",
        "transparent_ratio": round(transparent / max(1, total), 4),
        "bright_fringe_ratio": round(halo_ratio, 5),
        "warnings": warnings,
    }


def collect_pngs(paths: list[str]) -> list[Path]:
    files = []
    for p in paths:
        path = Path(p)
        if path.is_dir():
            files.extend(sorted(path.glob("*.png")))
        elif path.is_file():
            files.append(path)
    return files


def main():
    parser = argparse.ArgumentParser(description="Composite transparent cutouts onto dark maroon QC sheet.")
    parser.add_argument("--inputs", nargs="+", required=True, help="PNG files or directory containing cutouts")
    parser.add_argument("--out", required=True, help="Output QC PNG path")
    parser.add_argument("--report", default="", help="Optional JSON report path")
    args = parser.parse_args()

    files = collect_pngs(args.inputs)
    if not files:
        raise SystemExit("No PNG files found in --inputs.")

    cols = min(3, len(files))
    rows = (len(files) + cols - 1) // cols
    tile = 420
    pad = 20
    header_h = 64
    canvas_w = cols * tile + (cols + 1) * pad
    canvas_h = header_h + rows * (tile + 42) + (rows + 1) * pad

    canvas = Image.new("RGB", (canvas_w, canvas_h), DARK_MAROON)
    draw = ImageDraw.Draw(canvas)
    font = ImageFont.load_default()
    draw.text(
        (pad, 20),
        "Cutout Edge & Alpha QC (Dark Maroon #240B10) — Check: 0 white halos | intact white cream/lids | crisp logos",
        fill=(248, 232, 235),
        font=font,
    )

    report = {}
    for idx, fpath in enumerate(files):
        img = Image.open(fpath).convert("RGBA")
        info = analyze_cutout(img)
        report[fpath.name] = info

        r, c = divmod(idx, cols)
        x = pad + c * (tile + pad)
        y = header_h + pad + r * (tile + 42 + pad)

        cell = Image.new("RGBA", (tile, tile), DARK_MAROON + (255,))
        scaled = img.copy()
        scaled.thumbnail((tile - 24, tile - 24), Image.Resampling.LANCZOS)
        ox = (tile - scaled.width) // 2
        oy = (tile - scaled.height) // 2
        cell.alpha_composite(scaled, (ox, oy))
        canvas.paste(cell.convert("RGB"), (x, y))

        status = "OK" if not info["warnings"] else "WARN"
        border_col = (95, 45, 55) if status == "OK" else (240, 140, 50)
        draw.rectangle([x, y, x + tile, y + tile], outline=border_col, width=2)
        draw.text((x + 6, y + tile + 6), f"{fpath.name} [{info['size']}] - {status}", fill=(245, 225, 228), font=font)
        if info["warnings"]:
            draw.text((x + 6, y + tile + 22), info["warnings"][0][:56], fill=(255, 190, 90), font=font)

    Path(args.out).parent.mkdir(parents=True, exist_ok=True)
    canvas.save(args.out)
    if args.report:
        Path(args.report).parent.mkdir(parents=True, exist_ok=True)
        Path(args.report).write_text(json.dumps(report, indent=2, ensure_ascii=False), encoding="utf-8")
    print(json.dumps({"out": args.out, "files": report}, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
