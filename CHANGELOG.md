# Changelog

All notable changes to `TVC-SKILL` (`tvc-skill`) will be documented in this file.

## [v1.0.0] - 2026-12-25

### Added
- **Core Orchestrator (`SKILL.md`)**: Single-entry 5-stage commercial TVC workflow combining 4K static cutouts, browser-automated Google Flow (`Veo 3.1 - Fast`) macro shoots, and code-based assembly (0 AE).
- **Shared Base References (`references/`)**:
  - `physics-and-texture-spec.md`: Brand ground-truth verification, 4-tier food/beverage texture matrix, dry-ingredient & contrast-backdrop rules, zero-bare-hand hygiene red lines, 90° flat-lay tabletop ruler, and BGM/foley rules.
  - `flow-prompt-guide.md`: Shot-isolated fluid, dry, solid curd, coated-fruit slicing, split-screen, and first-frame I2V bakery prompt formulas + risk-based `x1`/`x2`/`x3` batch strategy.
  - `quality-gates.md`: Three anti-failure quality gates (Gate 1 0-credit pre-shoot blind review, Gate 2 12-frame audit + audio purity screen, Gate 3 automated lint + 9-grid final review) with max-1-retry circuit breakers.
  - `prompt-templates.md` & `custom-overrides.md`.
- **Pluggable Editing Packs (`packs/`)**:
  - `registry.json` and `PACK_SPEC.md` for adding future packs (`pack_02`, `pack_03`, ...).
  - `pack_01_eight_act_fastcut`: Brand-neutral 22.68s @ 50fps 8-act fast-cut blueprint, machine-readable `pack.json`, and `brand_config.schema.json`.
- **Executable Helper Scripts (`scripts/`)**:
  - `install-local.sh`, `extract_storyboard.py`, `make_font_specimen.py`, `check_cutout_edges.py`, `audit_veo_12frames.py`, `inspect_audio_purity.py`, `make_nine_grid.py`, and `lint_project.py`.
