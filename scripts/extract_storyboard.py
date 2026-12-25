#!/usr/bin/env python3
"""
Step 1 Helper: Frame-by-frame reference video breakdown.
Generates:
  1. storyboard_9grid.png — 9-panel labeled overview with timestamps and frame numbers.
  2. transition_XX.png    — frame-by-frame transition zoom strips around detected/specified cuts.
  3. metadata.json        — duration, fps, resolution, and detected scene cuts.
"""

import argparse
import json
import os
import re
import subprocess
import tempfile
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont


def probe_video(video_path: str) -> dict:
    cmd = [
        "ffprobe", "-v", "error",
        "-select_streams", "v:0",
        "-show_entries", "stream=width,height,r_frame_rate,nb_frames,duration",
        "-show_entries", "format=duration",
        "-of", "json", video_path,
    ]
    out = subprocess.check_output(cmd, text=True)
    data = json.loads(out)
    stream = data["streams"][0]
    num, den = map(float, stream["r_frame_rate"].split("/"))
    fps = num / den if den else 25.0
    duration = float(stream.get("duration") or data["format"].get("duration") or 0.0)
    return {
        "width": int(stream["width"]),
        "height": int(stream["height"]),
        "fps": round(fps, 3),
        "duration": round(duration, 3),
    }


def detect_scene_cuts(video_path: str, threshold: float = 0.35, max_cuts: int = 8) -> list[float]:
    cmd = [
        "ffmpeg", "-i", video_path,
        "-vf", f"select='gt(scene,{threshold})',showinfo",
        "-f", "null", "-",
    ]
    proc = subprocess.run(cmd, stderr=subprocess.PIPE, stdout=subprocess.DEVNULL, text=True)
    cuts = []
    for line in proc.stderr.splitlines():
        m = re.search(r"pts_time:([0-9.]+)", line)
        if m:
            t = float(m.group(1))
            if not cuts or (t - cuts[-1]) >= 0.4:
                cuts.append(round(t, 3))
    return cuts[:max_cuts]


def extract_frame(video_path: str, timestamp: float, out_png: str) -> bool:
    cmd = [
        "ffmpeg", "-y", "-v", "error",
        "-ss", f"{max(0.0, timestamp):.3f}",
        "-i", video_path,
        "-frames:v", "1",
        out_png,
    ]
    subprocess.run(cmd, check=False)
    return os.path.exists(out_png) and os.path.getsize(out_png) > 0


def load_label_font(size: int = 20):
    candidates = [
        "/System/Library/Fonts/Helvetica.ttc",
        "/System/Library/Fonts/SFNSMono.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    ]
    for path in candidates:
        if os.path.exists(path):
            try:
                return ImageFont.truetype(path, size)
            except Exception:
                pass
    return ImageFont.load_default()


def build_contact_sheet(images_with_labels: list[tuple[Image.Image, str]], cols: int, tile_w: int, out_path: str, title: str):
    if not images_with_labels:
        return
    sample_w, sample_h = images_with_labels[0][0].size
    tile_h = max(120, int(tile_w * sample_h / max(1, sample_w)))
    rows = (len(images_with_labels) + cols - 1) // cols
    pad = 14
    header_h = 54
    canvas_w = cols * tile_w + (cols + 1) * pad
    canvas_h = header_h + rows * (tile_h + 30) + (rows + 1) * pad

    canvas = Image.new("RGB", (canvas_w, canvas_h), (18, 18, 22))
    draw = ImageDraw.Draw(canvas)
    title_font = load_label_font(22)
    label_font = load_label_font(16)
    draw.text((pad, 14), title, fill=(245, 245, 248), font=title_font)

    for idx, (img, label) in enumerate(images_with_labels):
        r, c = divmod(idx, cols)
        x = pad + c * (tile_w + pad)
        y = header_h + pad + r * (tile_h + 30 + pad)
        resized = img.convert("RGB").resize((tile_w, tile_h), Image.Resampling.LANCZOS)
        canvas.paste(resized, (x, y))
        draw.rectangle([x, y + tile_h, x + tile_w, y + tile_h + 28], fill=(32, 32, 40))
        draw.text((x + 8, y + tile_h + 5), label, fill=(230, 235, 245), font=label_font)

    canvas.save(out_path)


def main():
    parser = argparse.ArgumentParser(description="Extract 9-panel storyboard and transition zoom strips.")
    parser.add_argument("--video", required=True, help="Path to reference video (.mp4)")
    parser.add_argument("--out-dir", required=True, help="Output directory")
    parser.add_argument("--cuts", default="", help="Optional comma-separated cut timestamps in seconds")
    parser.add_argument("--threshold", type=float, default=0.35, help="FFmpeg scene-change threshold")
    parser.add_argument("--frames-per-cut", type=int, default=6, help="Frames per transition zoom strip")
    args = parser.parse_args()

    out_dir = Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    meta = probe_video(args.video)
    duration = meta["duration"]
    fps = meta["fps"]

    if args.cuts.strip():
        cuts = [float(x.strip()) for x in args.cuts.split(",") if x.strip()]
    else:
        cuts = detect_scene_cuts(args.video, threshold=args.threshold)

    meta["detected_cuts_sec"] = cuts

    with tempfile.TemporaryDirectory() as tmp:
        # 1. Build 9-panel storyboard (prefer segment midpoints if cuts exist, else uniform)
        boundaries = [0.0] + [c for c in cuts if 0.2 < c < duration - 0.2] + [duration]
        if len(boundaries) >= 10:
            # Sample 9 segments evenly across detected boundaries
            step = (len(boundaries) - 1) / 9.0
            sample_times = [
                (boundaries[int(i * step)] + boundaries[min(len(boundaries) - 1, int((i + 1) * step))]) / 2.0
                for i in range(9)
            ]
        else:
            sample_times = [duration * (i + 0.5) / 9.0 for i in range(9)]

        panels = []
        for idx, t in enumerate(sample_times, start=1):
            p = os.path.join(tmp, f"s_{idx}.png")
            if extract_frame(args.video, t, p):
                frame_num = int(round(t * fps))
                panels.append((Image.open(p).copy(), f"#{idx}  {t:05.2f}s (f{frame_num})"))

        storyboard_path = str(out_dir / "storyboard_9grid.png")
        build_contact_sheet(
            panels, cols=3, tile_w=360, out_path=storyboard_path,
            title=f"Storyboard 9-Grid | {Path(args.video).name} ({duration:.2f}s @ {fps}fps)",
        )

        # 2. Transition frame-by-frame zoom strips around top cuts (up to 4 strips)
        strip_paths = []
        n = max(4, args.frames_per_cut)
        half = n // 2
        for c_idx, cut_t in enumerate(cuts[:4], start=1):
            strip = []
            for offset in range(-half, n - half):
                t = max(0.0, min(duration - 0.01, cut_t + offset / max(1.0, fps)))
                p = os.path.join(tmp, f"cut_{c_idx}_{offset}.png")
                if extract_frame(args.video, t, p):
                    fn = int(round(t * fps))
                    strip.append((Image.open(p).copy(), f"{t:05.2f}s (f{fn})"))
            if strip:
                sp = str(out_dir / f"transition_{c_idx:02d}.png")
                build_contact_sheet(
                    strip, cols=len(strip), tile_w=220, out_path=sp,
                    title=f"Transition #{c_idx} Zoom @ {cut_t:.2f}s (+/-{half} frames)",
                )
                strip_paths.append(sp)

    meta["storyboard_path"] = storyboard_path
    meta["transition_strips"] = strip_paths
    meta_path = out_dir / "metadata.json"
    meta_path.write_text(json.dumps(meta, indent=2, ensure_ascii=False), encoding="utf-8")
    print(json.dumps(meta, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
