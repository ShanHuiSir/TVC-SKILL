#!/usr/bin/env python3
"""
Stage 4 / Gate 2 Helper: Extract 12 evenly spaced timestamped frames from a Veo 8s clip
(optionally paired side-by-side with the foreground product cutout for silhouette check)
to select the cleanest ~2s green window and trim late-clip hallucinations at zero credit cost.
"""

import argparse
import json
import os
import subprocess
import tempfile
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont


def probe_duration_fps(video_path: str) -> tuple[float, float]:
    cmd = [
        "ffprobe", "-v", "error",
        "-select_streams", "v:0",
        "-show_entries", "stream=r_frame_rate,duration",
        "-show_entries", "format=duration",
        "-of", "json", video_path,
    ]
    data = json.loads(subprocess.check_output(cmd, text=True))
    stream = data["streams"][0]
    num, den = map(float, stream["r_frame_rate"].split("/"))
    fps = num / den if den else 24.0
    duration = float(stream.get("duration") or data["format"].get("duration") or 0.0)
    return duration, fps


def main():
    parser = argparse.ArgumentParser(description="Generate a 12-frame Veo audit strip with timestamps.")
    parser.add_argument("--video", required=True, help="Path to Veo .mp4 clip")
    parser.add_argument("--out", required=True, help="Output audit PNG path")
    parser.add_argument("--ref", default="", help="Optional foreground 4K cutout PNG for side-by-side check")
    parser.add_argument("--frames", type=int, default=12, help="Number of frames to sample (default 12)")
    args = parser.parse_args()

    duration, fps = probe_duration_fps(args.video)
    if duration <= 0:
        raise SystemExit(f"Could not read duration from {args.video}")

    n = max(4, args.frames)
    times = [duration * (i + 0.5) / n for i in range(n)]

    with tempfile.TemporaryDirectory() as tmp:
        tiles = []
        for idx, t in enumerate(times, start=1):
            p = os.path.join(tmp, f"f_{idx:02d}.png")
            subprocess.run(
                ["ffmpeg", "-y", "-v", "error", "-ss", f"{t:.3f}", "-i", args.video, "-frames:v", "1", p],
                check=False,
            )
            if os.path.exists(p) and os.path.getsize(p) > 0:
                tiles.append((Image.open(p).copy(), f"#{idx:02d}  {t:04.2f}s (f{int(round(t*fps))})"))

        if not tiles:
            raise SystemExit("Failed to extract frames from video.")

        cols = 4
        rows = (len(tiles) + cols - 1) // cols
        sw, sh = tiles[0][0].size
        tile_w = 260
        tile_h = max(120, int(tile_w * sh / max(1, sw)))
        pad = 12
        header_h = 56
        ref_panel_w = 300 if args.ref and os.path.exists(args.ref) else 0

        grid_w = cols * tile_w + (cols + 1) * pad
        canvas_w = grid_w + (ref_panel_w + pad if ref_panel_w else 0)
        canvas_h = header_h + rows * (tile_h + 26) + (rows + 1) * pad

        canvas = Image.new("RGB", (canvas_w, canvas_h), (16, 18, 22))
        draw = ImageDraw.Draw(canvas)
        font = ImageFont.load_default()
        draw.text(
            (pad, 18),
            f"Gate 2 Veo 12-Frame Audit | {Path(args.video).name} ({duration:.2f}s @ {fps:.1f}fps) — Pick clean ~2s window, trim glitches",
            fill=(240, 245, 250),
            font=font,
        )

        for idx, (img, label) in enumerate(tiles):
            r, c = divmod(idx, cols)
            x = pad + c * (tile_w + pad)
            y = header_h + pad + r * (tile_h + 26 + pad)
            canvas.paste(img.convert("RGB").resize((tile_w, tile_h), Image.Resampling.LANCZOS), (x, y))
            draw.rectangle([x, y + tile_h, x + tile_w, y + tile_h + 24], fill=(30, 34, 42))
            draw.text((x + 6, y + tile_h + 6), label, fill=(140, 240, 175), font=font)

        if ref_panel_w:
            rx = grid_w
            ry = header_h + pad
            rh = canvas_h - header_h - 2 * pad
            draw.rectangle([rx, ry, rx + ref_panel_w, ry + rh], fill=(36, 11, 16), outline=(120, 80, 90))
            draw.text((rx + 10, ry + 10), "FOREGROUND REF (CHECK SILHOUETTE)", fill=(255, 220, 225), font=font)
            ref_img = Image.open(args.ref).convert("RGBA")
            ref_img.thumbnail((ref_panel_w - 24, rh - 48), Image.Resampling.LANCZOS)
            bg = Image.new("RGBA", ref_img.size, (36, 11, 16, 255))
            bg.alpha_composite(ref_img)
            ox = rx + (ref_panel_w - bg.width) // 2
            oy = ry + 36 + (rh - 48 - bg.height) // 2
            canvas.paste(bg.convert("RGB"), (ox, oy))

        Path(args.out).parent.mkdir(parents=True, exist_ok=True)
        canvas.save(args.out)
        print(json.dumps({"video": args.video, "duration_sec": round(duration, 3), "out": args.out}, indent=2))


if __name__ == "__main__":
    main()
