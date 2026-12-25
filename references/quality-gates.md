# Three Anti-Failure Quality Gates

To prevent "self-review blindness" (where the authoring agent rationalizes leftover
props from a previous brand template as valid ingredients), all three gates MUST be
enforced strictly.

- **Reviewer Model**: Use a fast, lightweight independent subagent (`Model: "flash"`, `TypeName: "research"` or fresh context without authoring bias) for blind visual/spec checks.
- **Circuit Breaker**: **Maximum 1 revision loop per gate**. If a gate still reports minor issues after 1 targeted fix, surface the exact diff and visual proof to the user for an immediate director decision rather than looping indefinitely.

---

## Gate 1 — Pre-Shoot Blind Review (0 Credits Spent)

**When**: After Stage 2 generates 4K static frames, cutouts, font specimen card, 90° tabletop, act copy, and the 5 Veo English prompts — **strictly BEFORE opening Google Flow**.

**Artifacts to inspect**:
- `qc/font_specimen.png` (from `scripts/make_font_specimen.py`)
- `qc/cutout_dark_check.png` (from `scripts/check_cutout_edges.py`)
- `assets/tabletop_90deg.png`
- `brand_config.json` + 5 Veo prompt drafts

**Blind-Review Checklist (Pass/Fail)**:
1. **Color & Brand Accuracy**: Does the palette match the target product's official seasonal flavor/poster (zero leftover reference-video color cast, zero mechanical corporate app-icon blue on warm drinks)?
2. **Ingredient & Texture Classification**: Are dry ingredients kept 100% dry (no coffee beans in water)? Are solid desserts separated from beverage fluid templates? Are white foods on high-contrast matte backdrops?
3. **Cutout Integrity**: On the deep dark maroon check sheet, are all edges free of white halos, are white lids/milk foams intact (not punched transparent), and are cup logos faithful to real packaging?
4. **90° Tabletop Check**: Is the tabletop a strict 90° top-down view with large (~20% frame width) full-bleed ingredients covering the bottom half (no empty wood plank after 50% crop)?
5. **Prompt Safety**: Do all 5 Veo prompts include the top-26% clean text zone, single continuous motion, hygiene red lines (0 hands or gloved stick-tip + 6 cm gap), I2V flag for custom-shaped bakery/cakes, and dry ASMR foley suffix (`NO music, NO piano, NO voices`)?

---

## Gate 2 — Veo 12-Frame Visual Audit & Audio Purity Screen

**When**: Immediately after downloading the 5 Veo clips into `assets/veo/`, before code assembly.

**Commands to run**:
```bash
python3 scripts/audit_veo_12frames.py --video assets/veo/S3.mp4 --out qc/audit_S3.png --ref assets/cutouts/sku1.png
python3 scripts/inspect_audio_purity.py --dir assets/veo --out-dir assets/foley --report qc/audio_report.json
```

**Checklist (Pass/Fail)**:
1. **Zero-Credit Window Rescue**: Inspect each 12-frame timestamped sheet side-by-side with the foreground product cutout. Mark the cleanest **2.0s–2.6s green window** (zero deformed logos, zero hallucinated fruit seeds, zero bumpy sugar glaze, zero bare fingers). Trim out late-clip breakdowns in code rather than regenerating.
2. **Silhouette Consistency**: For bakery/packaged items, confirm the moving video silhouette matches the foreground 4K static cutout.
3. **Audio Track Purity**: Inspect `qc/audio_report.json` and spot-listen extracted `.wav` clips. **Drop** any track where Veo leaked background piano/synth/voices; keep only 100% pure dry foley impacts (splash, milk wave, crisp crack).
4. **Re-shoot Trigger**: Only re-shoot a clip in Google Flow if **no clean 2-second window exists anywhere** inside the 8-second clip.

---

## Gate 3 — Automated Code Lint & 9-Grid Final Review

**When**: After wiring `brand_config.json`, cutouts, font, trimmed Veo windows, foley, and BGM into the assembly project — **before rendering the final 50fps master**.

**Commands to run**:
```bash
python3 scripts/lint_project.py --project <project_dir> --pack packs/pack_01_eight_act_fastcut
python3 scripts/make_nine_grid.py --video <draft_preview.mp4> --out qc/nine_grid_final.png
```

**Checklist (Pass/Fail)**:
1. **0.5s Automated Lint (`lint_project.py`)**:
   - Zero leftover strings/assets from previous brands (e.g., `sago`, `ximi`, `heytea`, `luckin`, `chagee`, `chabaidao`, `manner` when producing another brand).
   - All referenced static cutouts, tabletop, font files, trimmed Veo clips, and foley WAVs exist on disk.
   - Foreground/background typography WCAG contrast ratio meets readability threshold (`>= 4.5:1` for normal copy, `>= 3.0:1` for large display titles).
   - All trim windows (`start_sec`, `end_sec`) are strictly inside the source clip duration and cover the target act duration.
2. **9-Grid Visual Sign-Off (`qc/nine_grid_final.png`)**:
   - Typography sits cleanly in the uncluttered safe zone with zero subject collision.
   - Cups and split-screen horizons are centered and crisp.
   - Transitions land cleanly on BGM beats (7f wipe, 6f slide, 5f elevator, 4f whip-blur for `pack_01`).
   - Only after passing Gate 3 (and user sign-off on the 9-grid), export the final **1080×1920 · 50fps** master `.mp4`.
