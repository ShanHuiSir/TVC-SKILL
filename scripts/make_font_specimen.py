#!/usr/bin/env python3
"""
Step 2 Helper (0-Credit QC): Render 6-8 local candidate fonts on the actual brand/product headline
side-by-side over dark and light surfaces so typography is locked before shooting any video.
"""

import argparse
import os
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

DEFAULT_FONT_CANDIDATES = [
    "/System/Library/Fonts/Songti.ttc",
    "/System/Library/Fonts/STHeiti Light.ttc",
    "/System/Library/Fonts/STHeiti Medium.ttc",
    "/System/Library/Fonts/PingFang.ttc",
    "/System/Library/Fonts/Hiragino Sans GB.ttc",
    "/System/Library/Fonts/Supplemental/Songti.ttc",
    "/System/Library/Fonts/Supplemental/Kaiti.ttc",
    "/System/Library/Fonts/Supplemental/Baskerville.ttc",
    "/System/Library/Fonts/Supplemental/Didot.ttc",
    "/System/Library/Fonts/HelveticaNeue.ttc",
    "/usr/share/fonts/opentype/noto/NotoSerifCJK-Regular.ttc",
    "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc",
    "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
]


def discover_fonts(explicit: list[str], limit: int = 8) -> list[str]:
    found = []
    seen = set()
    for p in explicit + DEFAULT_FONT_CANDIDATES:
        if p and os.path.exists(p) and p not in seen:
            try:
                ImageFont.truetype(p, 36)
                found.append(p)
                seen.add(p)
            except Exception:
                continue
        if len(found) >= limit:
            break
    return found


def main():
    parser = argparse.ArgumentParser(description="Generate a 6-8 font specimen comparison card.")
    parser.add_argument("--text", required=True, help="Actual brand + product headline to test")
    parser.add_argument("--subtitle", default="商业新品 TVC 字体样张对比 · 0 积分前置质检", help="Secondary line")
    parser.add_argument("--fonts", default="", help="Optional comma-separated paths to .ttf/.otf/.ttc files")
    parser.add_argument("--out", required=True, help="Output PNG path")
    parser.add_argument("--limit", type=int, default=8, help="Max candidate fonts to display")
    args = parser.parse_args()

    explicit = [x.strip() for x in args.fonts.split(",") if x.strip()]
    fonts = discover_fonts(explicit, limit=args.limit)
    if not fonts:
        raise SystemExit("No usable system fonts found. Pass --fonts /path/to/font.ttf")

    row_h = 128
    header_h = 74
    width = 1440
    height = header_h + len(fonts) * row_h + 24

    canvas = Image.new("RGB", (width, height), (20, 20, 24))
    draw = ImageDraw.Draw(canvas)
    meta_font = ImageFont.truetype(fonts[0], 20)
    small_font = ImageFont.truetype(fonts[0], 16)

    draw.text((28, 18), f"Font Specimen QC ({len(fonts)} candidates) — {args.subtitle}", fill=(245, 245, 248), font=meta_font)
    draw.line([(28, header_h - 8), (width - 28, header_h - 8)], fill=(65, 65, 76), width=1)

    for idx, fpath in enumerate(fonts, start=1):
        y = header_h + (idx - 1) * row_h
        # Left half: dark editorial card; Right half: light warm paper card
        draw.rectangle([28, y + 8, width // 2 - 8, y + row_h - 8], fill=(28, 24, 26), outline=(58, 52, 56))
        draw.rectangle([width // 2 + 8, y + 8, width - 28, y + row_h - 8], fill=(247, 243, 236), outline=(215, 208, 198))

        label = f"{idx}. {Path(fpath).name}"
        draw.text((44, y + 16), label, fill=(180, 175, 170), font=small_font)
        draw.text((width // 2 + 24, y + 16), label, fill=(110, 102, 95), font=small_font)

        try:
            display_font = ImageFont.truetype(fpath, 44)
        except Exception:
            display_font = ImageFont.load_default()

        draw.text((44, y + 48), args.text, fill=(252, 248, 242), font=display_font)
        draw.text((width // 2 + 24, y + 48), args.text, fill=(28, 22, 20), font=display_font)

    Path(args.out).parent.mkdir(parents=True, exist_ok=True)
    canvas.save(args.out)
    print(f"[make_font_specimen] Saved {args.out} with {len(fonts)} fonts:")
    for i, f in enumerate(fonts, 1):
        print(f"  {i}. {f}")


if __name__ == "__main__":
    main()
