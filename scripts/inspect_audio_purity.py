#!/usr/bin/env python3
"""
Stage 4 / Gate 2 Helper: Inspect Veo clip audio tracks for foley purity.
Extracts 48kHz WAV foley tracks and computes peak dBFS, RMS dBFS, crest factor,
and zero-crossing / sustained-energy heuristics to flag silent tracks or likely
accidental background music/piano contamination for manual spot-check.
"""

import argparse
import json
import math
import struct
import subprocess
import wave
from pathlib import Path


def has_audio_stream(video_path: Path) -> bool:
    cmd = [
        "ffprobe", "-v", "error", "-select_streams", "a:0",
        "-show_entries", "stream=codec_name", "-of", "default=noprint_wrappers=1:nokey=1",
        str(video_path),
    ]
    out = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, text=True).stdout.strip()
    return bool(out)


def extract_wav(video_path: Path, wav_path: Path):
    subprocess.run(
        [
            "ffmpeg", "-y", "-v", "error",
            "-i", str(video_path),
            "-vn", "-acodec", "pcm_s16le", "-ar", "48000", "-ac", "1",
            str(wav_path),
        ],
        check=True,
    )


def analyze_wav(wav_path: Path) -> dict:
    with wave.open(str(wav_path), "rb") as wf:
        sr = wf.getframerate()
        nframes = wf.getnframes()
        raw = wf.readframes(nframes)
    if not raw:
        return {"duration_sec": 0.0, "status": "SILENT", "notes": ["Empty audio stream"]}

    samples = struct.unpack(f"<{len(raw)//2}h", raw)
    duration = len(samples) / float(sr)
    peak = max(abs(s) for s in samples) / 32768.0
    rms = math.sqrt(sum((s / 32768.0) ** 2 for s in samples) / max(1, len(samples)))

    peak_db = 20.0 * math.log10(peak) if peak > 1e-9 else -120.0
    rms_db = 20.0 * math.log10(rms) if rms > 1e-9 else -120.0
    crest_db = peak_db - rms_db

    # Split into 250ms windows to check sustained bed vs transient dry foley
    win = max(1, sr // 4)
    active_windows = 0
    total_windows = max(1, len(samples) // win)
    zcr_sum = 0.0
    for i in range(total_windows):
        chunk = samples[i * win:(i + 1) * win]
        if not chunk:
            continue
        w_rms = math.sqrt(sum((s / 32768.0) ** 2 for s in chunk) / len(chunk))
        if w_rms > 0.015:
            active_windows += 1
        crossings = sum(1 for a, b in zip(chunk, chunk[1:]) if (a >= 0) != (b >= 0))
        zcr_sum += crossings / float(len(chunk))

    active_ratio = active_windows / float(total_windows)
    avg_zcr = zcr_sum / float(total_windows)

    notes = []
    status = "CLEAN_CANDIDATE"
    if peak_db < -40.0:
        status = "SILENT"
        notes.append("Track is essentially silent (peak < -40 dBFS).")
    elif active_ratio > 0.85 and crest_db < 10.0 and avg_zcr < 0.08:
        status = "WARN_POSSIBLE_MUSIC"
        notes.append(
            "Sustained low-crest tonal energy detected — spot-listen for leaked piano/BGM before mixing."
        )
    else:
        notes.append("Dynamic transient profile consistent with dry ASMR foley; spot-listen to confirm.")

    if peak_db > -0.3:
        notes.append("Near-0 dBFS clipping detected; attenuate -2 dB in mix.")

    return {
        "duration_sec": round(duration, 2),
        "peak_dbfs": round(peak_db, 2),
        "rms_dbfs": round(rms_db, 2),
        "crest_db": round(crest_db, 2),
        "active_window_ratio": round(active_ratio, 2),
        "avg_zcr": round(avg_zcr, 4),
        "status": status,
        "notes": notes,
    }


def main():
    parser = argparse.ArgumentParser(description="Inspect Veo video audio tracks and extract clean foley WAVs.")
    parser.add_argument("--dir", default="", help="Directory of Veo .mp4/.mov clips")
    parser.add_argument("--video", default="", help="Single Veo video file")
    parser.add_argument("--out-dir", required=True, help="Directory to write extracted .wav files")
    parser.add_argument("--report", default="", help="Optional JSON report path")
    args = parser.parse_args()

    videos = []
    if args.video:
        videos.append(Path(args.video))
    if args.dir:
        d = Path(args.dir)
        videos.extend(sorted(p for p in d.iterdir() if p.suffix.lower() in {".mp4", ".mov", ".mkv"}))
    if not videos:
        raise SystemExit("Provide --video or --dir with at least one video file.")

    out_dir = Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    report = {}

    for vp in videos:
        if not has_audio_stream(vp):
            report[vp.name] = {"status": "NO_AUDIO", "notes": ["Clip has no audio stream."]}
            continue
        wav_path = out_dir / f"{vp.stem}_foley.wav"
        extract_wav(vp, wav_path)
        info = analyze_wav(wav_path)
        info["wav_path"] = str(wav_path)
        report[vp.name] = info

    if args.report:
        Path(args.report).parent.mkdir(parents=True, exist_ok=True)
        Path(args.report).write_text(json.dumps(report, indent=2, ensure_ascii=False), encoding="utf-8")
    print(json.dumps(report, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
