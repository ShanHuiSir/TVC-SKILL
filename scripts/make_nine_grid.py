#!/usr/bin/env python3
"""
Stage 4 / Gate 3 Helper: Generate a 9-grid full-film preview sheet from a draft MP4
to inspect framing, centering, typography contrast, and top-26% safe-zone clearance
before rendering the final 1080x1920 50fps master.
"""

import argparse
import json
import os
import subprocess
import tempfile
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont


def probe_duration(video_path: str) -> float:
    cmd = [
        "ffprobe", "-v", "error",
        "-show_entries", "format=duration",
        "-of", "default=noprint_wrappers=1:nokey=1",
        video_path,
    ]
    return float(subprocess.check_output(cmd, text=True).strip())


def main():
    parser = argparse.ArgumentParser(description="Create a 9-grid visual QC preview from a draft video.")
    parser.add_argument("--video", required=True, help="Path to draft MP4")
    parser.add_argument("--out", required=True, help="Output 9-grid PNG path")
    parser.add_argument("--show-safe-zone", action="store_true", help="Overlay dashed top 26% typography safe line")
    args = parser.parse_args()

    duration = probe_duration(args.video)
    times = [duration * (i + 0.5) / 9.0 for i in range(9)]

    with tempfile.TemporaryDirectory() as tmp:
        frames = []
        for idx, t in enumerate(times, start=1):
            p = os.path.join(tmp, f"g_{idx}.png")
            subprocess.run(
                ["ffmpeg", "-y", "-v", "error", "-ss", f"{t:.3f}", "-i", args.video, "-frames:v", "1", p],
                check=False,
            )
            if os.path.exists(p) and os.path.getsize(p) > 0:
                frames.append((Image.open(p).copy(), f"Panel {idx} · {t:05.2f}s"))

        if not frames:
            raise SystemExit("Failed to extract preview frames.")

        sw, sh = frames[0][0].size
        tile_w = 360
        tile_h = max(140, int(tile_w * sh / max(1, sw)))
        pad = 14
        header_h = 54
        canvas = Image.new("RGB", (3 * tile_w + 4 * pad, header_h + 3 * (tile_h + 28) + 4 * pad), (16, 16, 20))
        draw = ImageDraw.Draw(canvas)
        font = ImageFont.load_default()
        draw.text(
            (pad, 18),
            f"Gate 3 Final 9-Grid Preview | {Path(args.video).name} ({duration:.2f}s) — Verify text clearance, centering & contrast",
            fill=(245, 245, 248),
            font=font,
        )

        for idx, (img, label) in enumerate(frames):
            r, c = divmod(idx, 3)
            x = pad + c * (tile_w + pad)
            y = header_h + pad + r * (tile_h + 28 + pad)
            tile = img.convert("RGB").resize((tile_w, tile_h), Image.Resampling.LANCZOS)
            canvas.paste(tile, (x, y))
            if args.show_safe_zone:
                safe_y = y + int(tile_h * 0.26)
                for dx in range(x, x + tile_w, 12):
                    draw.line([(dx, safe_y), (min(dx + 6, x + tile_w), safe_y)], fill=(255, 210, 60), width=2)
            draw.rectangle([x, y + tile_h, x + tile_w, y + tile_h + 26], fill=(28, 30, 38))
            draw.text((x + 8, y + tile_h + 7), label, fill=(230, 238, 248), font=font)

        Path(args.out).parent.mkdir(parents=True, exist_ok=True)
        canvas.save(args.out)
        print(json.dumps({"out": args.out, "duration_sec": round(duration, 2)}, indent=2))


if __name__ == "__main__":
    main()
