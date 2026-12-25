# Pluggable Editing Pack Specification (`PACK_SPEC`)

`tvc-skill` separates **universal production physics** (`references/`) from **editing rhythm
and visual structure** (`packs/`). When you discover a new viral commercial style on
Douyin, Xiaohongshu, or YouTube (e.g., slow-motion cinema, kinetic mega-typography,
unboxing macro), add it as a new brand-neutral pack (`pack_02`, `pack_03`, ...) without
touching the shared base.

---

## Two-Step Pack Expansion Protocol

### Step 1 — Analyze Only (Do Not Modify Skill Yet)
1. Run `python3 scripts/extract_storyboard.py --video <ref.mp4> --out-dir <analysis_dir>`
   to inspect every act, cut timestamp, and transition frame strip.
2. Evaluate whether the rhythm is distinct enough to justify a new pack (different act
   structure, pacing, camera language, or split-screen layout).
3. Present the breakdown report and wait for user approval before registering a pack.

### Step 2 — Create Brand-Neutral Pack & Register
1. Create directory `packs/pack_0N_<short_slug>/` containing three required files:
   - `pack.json` — Machine-readable timeline, FPS, resolution, transition specs, and Veo slot definitions (aspect ratio, mode, risk batch count, required duration).
   - `blueprint.md` — Human- and agent-readable act-by-act breakdown, Layer-1 vs. Layer-2 responsibilities, and motion choreography notes.
   - `brand_config.schema.json` — Strict brand-neutral JSON schema for populating per-brand assets, copy, color tokens, font path, and trimmed Veo windows.
2. Register the new pack in `packs/registry.json`.
3. **Brand-Neutrality Audit**: Ensure **zero** references to any specific brand or SKU
   (no leftover colors, ingredient names, or file paths from the reference video).
4. Run self-check:
   ```bash
   python3 scripts/lint_project.py --check-pack packs/pack_0N_<short_slug>
   ```
