---
name: tvc-skill
description: >-
  Use this skill whenever designing, breaking down, producing, auditing, or iterating
  short-form commercial brand TVC videos (e.g., beverages, desserts, bakery, cosmetics,
  tech, apparel) using the 3-layer hybrid pipeline: 4K static cutouts + Google Flow
  (Veo 3.1 Fast) macro clips with native ASMR foley + code-based video assembly
  (Remotion/FFmpeg, zero After Effects). Also trigger when the user wants to analyze a
  viral commercial reference video frame-by-frame or expand a new reusable editing pack
  (pack_02, pack_03) into the TVC skill.
---

# Commercial Brand TVC Production Skill (`tvc-skill`)

Single-entry orchestrator for producing 4A-grade commercial brand films (9:16 vertical,
1080×1920, 50fps) with **zero After Effects**, minimal credit burn, and strict brand
fidelity.

## Architecture: 1 Shared Base + N Pluggable Packs + 3 Quality Gates

- **3-Layer Hybrid Pipeline**:
  1. **Layer 1 — 4K Static Frames + Alpha Cutouts (~70% of runtime)**: Lock cup/product silhouette, brand logo, ice/layering, and 90° flat-lay tabletop. Zero text melting, zero logo distortion.
  2. **Layer 2 — Google Flow (`Veo 3.1 - Fast`) Macro "Hero Clips" (~30%)**: Shoot only 5 short 2-second dynamic clips (high-speed fluid, macro dry-ingredient tumble, slicing/dipping) using free/subscription credits (~50–100 credits total) while harvesting clean native ASMR foley.
  3. **Layer 3 — Code-Based Assembly (`Remotion` + `FFmpeg`)**: Beat-synced wipes, typography slides, split-screen elevator swaps, 3-column scroll, whip-blur transitions, foley-ducked BGM mixing, and 50fps render.
- **Shared Base (`references/`)**: Universal physical truth, 4-tier food/product texture rules, shot-isolated fluid vs. solid rules, hygiene red lines, and verification gates. **Never hardcode brand colors, fonts, or layouts** — always adapt per brand.
- **Pluggable Editing Packs (`packs/`)**: Check [packs/registry.json](./packs/registry.json) to route by style (default: `pack_01_eight_act_fastcut`). See [packs/PACK_SPEC.md](./packs/PACK_SPEC.md) to add `pack_02`, `pack_03`, etc. from new viral references.

---

## Standard 5-Stage Production Workflow

Always stop and resolve issues inside the current stage before advancing. Never spend
Google Flow video credits until Stage 2 passes Gate 1.

### Stage 0 — Route Intent & Select Pack
- **Mode A (Reference Breakdown Only)**: User provides a reference `.mp4` to analyze -> run Stage 1 only; do not generate videos or modify the skill unless requested.
- **Mode B (Full Commercial TVC Production)**: User names a target brand + SKU(s) -> pick a registered pack from [packs/registry.json](./packs/registry.json) (default `pack_01_eight_act_fastcut`), read its `blueprint.md` and `pack.json`, then execute Stages 2 → 4.
- **Mode C (Add New Editing Pack)**: Follow [packs/PACK_SPEC.md](./packs/PACK_SPEC.md) in two turns: analyze first, then register a brand-neutral `pack_0N` and run `scripts/lint_project.py`.

### Stage 1 — Frame-by-Frame Reference Breakdown (When Reference Provided)
1. Run [scripts/extract_storyboard.py](./scripts/extract_storyboard.py) on the reference `.mp4` to produce:
   - A 9-panel full-film storyboard overview with timestamps and frame numbers.
   - Frame-by-frame transition zoom strips (4–7 frames per cut).
2. Output: act count, duration/rhythm, transition catalog (hard cut / linear wipe / slide / elevator swap / whip-blur), Layer-1 vs. Layer-2 split, and a shot-by-shot replacement table for the target brand.

### Stage 2 — Brand Research, 0-Credit Visual Lock & Gate 1
1. **Verify Ground Truth First**: Search the brand's official website/posters to confirm exact ingredients, physical form (beverage / solid dessert / bakery / cosmetics / hardware), real packaging markings (e.g., line-art logo on clear cup vs. app icon color), and seasonal campaign palette. **Never inherit colors or props from the reference video.**
2. **Consult Shared Physics Spec**: Read [references/physics-and-texture-spec.md](./references/physics-and-texture-spec.md) and [references/flow-prompt-guide.md](./references/flow-prompt-guide.md) (isolating fluid shots from solid/bakery shots per scene).
3. **Generate 0-Credit Visual Previews**:
   - Create 4K product static frames + alpha cutouts + 90° full-bleed macro tabletop image.
   - Run [scripts/make_font_specimen.py](./scripts/make_font_specimen.py) to render 6–8 candidate local fonts on the actual brand headline side-by-side.
   - Run [scripts/check_cutout_edges.py](./scripts/check_cutout_edges.py) to composite every cutout onto a deep dark maroon backdrop to verify zero white halos, intact white cream/lids, and authentic logo details.
   - Draft the act copy and 5 English Veo prompts.
4. **Enforce Gate 1 (Pre-Shoot 0-Credit Blind Review)**: Follow Gate 1 in [references/quality-gates.md](./references/quality-gates.md) using a fresh independent reviewer (`flash` subagent, max 1 retry). Present the static previews to the user for sign-off before opening Google Flow.

### Stage 3 — Browser-Driven Google Flow Shoot (`Veo 3.1 - Fast`)
1. Open `https://flow.google.com/` via the built-in browser subagent; let the user sign in once and dismiss welcome modals if needed, then automate the rest:
   - Create a date-isolated project.
   - Select **Veo 3.1 - Fast** (8s clips).
   - Set aspect ratio per pack slot (e.g., `9:16` for S3–S5, `16:9` for S6 upper split-screen).
   - Set batch count by risk (`x1` for pure liquids/milk waves/dry beans; `x2`–`x3` parallel blind-pick for knife slicing, dipping, spooning, or gloved-hand interaction).
   - Use **First-Frame Image-to-Video (I2V)** for any custom-shaped finished food/product (cakes, croissants, signature packaging) — never gamble on pure text-to-video for geometry-sensitive items.
   - Append the mandatory **dry ASMR foley audio suffix** (`strictly NO background music, NO piano, NO voices`) to every prompt.
   - Download all rendered clips into the project's `assets/veo/` folder.

### Stage 4 — 12-Frame Audit, Foley Extraction, Code Assembly & Gates 2–3
1. **Zero-Credit Clip Rescue (12-Frame Audit)**: Veo generates 8s clips, but each act needs only ~2s. Run [scripts/audit_veo_12frames.py](./scripts/audit_veo_12frames.py) on every downloaded clip to generate a 12-frame timestamped contact sheet (optionally paired with foreground product reference). Pick the cleanest ~2s window and **trim out late-clip hallucinations in code** instead of re-spending credits.
2. **Audio Purity Screening & Foley Extraction**: Run [scripts/inspect_audio_purity.py](./scripts/inspect_audio_purity.py) on each Veo clip. Reject tracks contaminated with accidental piano/music/voices; extract pure splash/wave/crack foley `.wav` files. Preview 20s of any custom BGM climax before locking; duck BGM slightly at key foley impacts.
3. **Enforce Gate 2 (Video & Audio Audit)**: Follow Gate 2 in [references/quality-gates.md](./references/quality-gates.md) (max 1 retry).
4. **Code-Based Assembly (`Remotion` + `FFmpeg`)**: Populate a brand-neutral `brand_config.json` matching the active pack's schema, wire the 4K cutouts, chosen font, trimmed Veo windows, pure foley, and beat-aligned BGM.
5. **Enforce Gate 3 (Automated Lint + 9-Grid Final Review)**:
   - Run [scripts/lint_project.py](./scripts/lint_project.py) to catch old-brand template residue, missing files, and low text contrast in <1s.
   - Render a fast draft and run [scripts/make_nine_grid.py](./scripts/make_nine_grid.py) to inspect full-film framing, text clearance (top 26% safe zone), centering, and contrast.
   - Once approved, render the final **1080×1920 · 50fps** `.mp4`.

---

## Quick Reference Index

- Physical red lines, 4-tier texture matrix, 90° flat-lay ruler, BGM rules: [references/physics-and-texture-spec.md](./references/physics-and-texture-spec.md)
- Shot-isolated Google Flow (Veo 3.1) prompt formulas & examples: [references/flow-prompt-guide.md](./references/flow-prompt-guide.md)
- Three anti-failure quality gates & blind-review checklists: [references/quality-gates.md](./references/quality-gates.md)
- Ready-to-copy conversation prompt templates: [references/prompt-templates.md](./references/prompt-templates.md)
- Personal/team overrides & brand rules: [references/custom-overrides.md](./references/custom-overrides.md)
- Pluggable editing packs registry & expansion spec: [packs/registry.json](./packs/registry.json), [packs/PACK_SPEC.md](./packs/PACK_SPEC.md)
