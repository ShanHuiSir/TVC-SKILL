#!/usr/bin/env python3
"""
Gate 3 & Pack Expansion Linter (<0.5s):
  1. --check-pack <pack_dir>        : Validates brand-neutrality and required pack files.
  2. --project <dir> --pack <dir>   : Checks brand_config.json for missing assets, invalid trim
                                      windows, low WCAG contrast, and leftover brand residue.
"""

import argparse
import json
import sys
from pathlib import Path

KNOWN_BRAND_TOKENS = [
    "heytea", "喜茶", "luckin", "瑞幸", "chagee", "霸王茶姬",
    "chabaidao", "茶百道", "manner", "holiland", "好利来",
    "sago", "西米", "杨枝甘露", "万里木兰", "初雪苹果糖", "太妃榛香",
]


def hex_to_rgb(hex_str: str) -> tuple[int, int, int]:
    h = hex_str.lstrip("#")
    return int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)


def relative_luminance(rgb: tuple[int, int, int]) -> float:
    def ch(v):
        s = v / 255.0
        return s / 12.92 if s <= 0.03928 else ((s + 0.055) / 1.055) ** 2.4
    r, g, b = rgb
    return 0.2126 * ch(r) + 0.7152 * ch(g) + 0.0722 * ch(b)


def contrast_ratio(hex1: str, hex2: str) -> float:
    l1 = relative_luminance(hex_to_rgb(hex1))
    l2 = relative_luminance(hex_to_rgb(hex2))
    hi, lo = max(l1, l2), min(l1, l2)
    return (hi + 0.05) / (lo + 0.05)


def check_pack(pack_dir: Path) -> list[str]:
    errors = []
    required = ["pack.json", "blueprint.md", "brand_config.schema.json"]
    for fname in required:
        if not (pack_dir / fname).exists():
            errors.append(f"Missing required pack file: {pack_dir / fname}")

    if not errors:
        pack = json.loads((pack_dir / "pack.json").read_text(encoding="utf-8"))
        for k in ["pack_id", "output", "acts"]:
            if k not in pack:
                errors.append(f"pack.json missing key: {k}")

        # Brand-neutrality scan across pack files
        for fname in required:
            content = (pack_dir / fname).read_text(encoding="utf-8").lower()
            for tok in KNOWN_BRAND_TOKENS:
                if tok.lower() in content:
                    errors.append(f"Brand residue '{tok}' found in {fname} (packs must be brand-neutral)")

        registry_path = pack_dir.parent / "registry.json"
        if registry_path.exists():
            reg = json.loads(registry_path.read_text(encoding="utf-8"))
            ids = [p["id"] for p in reg.get("packs", [])]
            if pack.get("pack_id") not in ids:
                errors.append(f"pack_id '{pack.get('pack_id')}' is not registered in {registry_path}")
    return errors


def check_project(project_dir: Path, pack_dir: Path) -> list[str]:
    errors = []
    cfg_path = project_dir / "brand_config.json"
    if not cfg_path.exists():
        return [f"Missing {cfg_path}"]

    cfg = json.loads(cfg_path.read_text(encoding="utf-8"))
    pack = json.loads((pack_dir / "pack.json").read_text(encoding="utf-8"))

    # 1. Required top-level sections
    for key in ["pack_id", "brand", "skus", "palette", "typography", "assets", "veo_clips", "audio", "acts_copy"]:
        if key not in cfg:
            errors.append(f"brand_config.json missing required section: {key}")

    if cfg.get("pack_id") != pack.get("pack_id"):
        errors.append(f"pack_id mismatch: config has '{cfg.get('pack_id')}', pack has '{pack.get('pack_id')}'")

    # 2. Cross-brand residue scan (ignore active brand name)
    active_brand = (cfg.get("brand", {}).get("name", "") + " " + cfg.get("brand", {}).get("english_name", "")).lower()
    raw_text = json.dumps(cfg, ensure_ascii=False).lower()
    for tok in KNOWN_BRAND_TOKENS:
        if tok.lower() in raw_text and tok.lower() not in active_brand:
            errors.append(f"Possible cross-brand template residue detected in brand_config.json: '{tok}'")

    # 3. Verify referenced files exist
    def check_file(label: str, rel_or_abs: str):
        if not rel_or_abs:
            errors.append(f"Empty path for {label}")
            return
        p = Path(rel_or_abs)
        if not p.is_absolute():
            p = project_dir / p
        if not p.exists():
            errors.append(f"Missing asset file ({label}): {p}")

    for idx, sku in enumerate(cfg.get("skus", []), 1):
        check_file(f"skus[{idx}].cutout_path", sku.get("cutout_path", ""))
    assets = cfg.get("assets", {})
    check_file("assets.tabletop_90deg_path", assets.get("tabletop_90deg_path", ""))
    for idx, ing in enumerate(assets.get("hero_ingredient_cutout_paths", []), 1):
        check_file(f"assets.hero_ingredient_cutout_paths[{idx}]", ing)
    check_file("typography.display_font_path", cfg.get("typography", {}).get("display_font_path", ""))
    check_file("audio.bgm_path", cfg.get("audio", {}).get("bgm_path", ""))

    # 4. Veo clips & trim windows
    act_durations = {a["veo_slot"]: a["duration_sec"] for a in pack.get("acts", []) if a.get("veo_slot")}
    veo_clips = cfg.get("veo_clips", {})
    for slot, need_dur in act_durations.items():
        if slot not in veo_clips:
            errors.append(f"Missing required Veo slot in brand_config.json: {slot}")
            continue
        clip = veo_clips[slot]
        check_file(f"veo_clips.{slot}.video_path", clip.get("video_path", ""))
        s, e = float(clip.get("trim_start_sec", 0)), float(clip.get("trim_end_sec", 0))
        if e <= s:
            errors.append(f"Invalid trim window for {slot}: start={s}, end={e}")
        elif (e - s) + 0.05 < need_dur:
            errors.append(f"Trim window too short for {slot}: {e-s:.2f}s < required {need_dur:.2f}s")

    # 5. WCAG contrast ratio check
    pal = cfg.get("palette", {})
    bg = pal.get("background_hex")
    fg = pal.get("text_primary_hex")
    if bg and fg and bg.startswith("#") and fg.startswith("#"):
        cr = contrast_ratio(bg, fg)
        if cr < 3.0:
            errors.append(f"Low text contrast ratio ({cr:.2f}:1) between {fg} and {bg} (minimum 3.0:1 for display titles)")

    return errors


def main():
    parser = argparse.ArgumentParser(description="Fast automated linter for TVC packs and projects.")
    parser.add_argument("--check-pack", default="", help="Validate a pluggable pack directory")
    parser.add_argument("--project", default="", help="Validate a TVC project directory")
    parser.add_argument("--pack", default="", help="Pack directory used by --project")
    args = parser.parse_args()

    errors = []
    if args.check_pack:
        errors.extend(check_pack(Path(args.check_pack)))
    if args.project:
        if not args.pack:
            raise SystemExit("--pack is required when using --project")
        errors.extend(check_project(Path(args.project), Path(args.pack)))
    if not args.check_pack and not args.project:
        raise SystemExit("Specify --check-pack <dir> or --project <dir> --pack <dir>")

    result = {"ok": len(errors) == 0, "error_count": len(errors), "errors": errors}
    print(json.dumps(result, indent=2, ensure_ascii=False))
    sys.exit(0 if result["ok"] else 1)


if __name__ == "__main__":
    main()
