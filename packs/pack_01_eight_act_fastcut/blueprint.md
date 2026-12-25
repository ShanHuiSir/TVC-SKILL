# Pack 01 Blueprint: Eight-Act Fast-Cut Commercial (22.68s · 50fps · 9:16)

Brand-neutral editing blueprint derived from high-converting short-form dual-SKU launch
TVC structure. Zero voiceover; pure visual rhythm + beat-synced BGM + dry ASMR foley.

---

## 1. Macro Structure & Resource Split

- **70% Layer 1 + Layer 3 (4K Static Cutouts + Code Assembly)**: `S1`, `S2`, `S6` bottom half + foreground products, `S7`, `S8`. Guarantees 100% crisp brand logos, packaging silhouettes, and typography.
- **30% Layer 2 (Google Flow `Veo 3.1 - Fast`)**: Exactly **5 short dynamic slots**:
  1. `veo_s3` (`9:16`, target window ~2.04s)
  2. `veo_s4` (`9:16`, target window ~2.04s)
  3. `veo_s5` (`9:16`, target window ~1.72s)
  4. `veo_s6a_top` (`16:9`, target window ~2.60s — upper 50% backdrop behind SKU 1)
  5. `veo_s6b_top` (`16:9`, target window ~2.80s — upper 50% backdrop behind SKU 2)

*(Tip: If SKU 1 and SKU 2 share an identical backdrop atmosphere, `veo_s6a_top` and `veo_s6b_top` can optionally slice two distinct clean 2.6s windows from a single 8s 16:9 Veo clip to save even more credits.)*

---

## 2. Act-by-Act Choreography

1. **`S1` Suspense Hook (`00:00 – 01:84`)**
   - Dual hero products float slightly apart with gentle parallax/scale ease-in.
   - **Zero text** so viewers lock onto the packaging silhouette instantly.
   - Exit with a crisp **7-frame left-to-right linear wipe**.
2. **`S2` Ingredient Impact 1 (`01:84 – 03:84`)**
   - Break-frame hero ingredient + bold title over a brand-accurate matte color block.
   - Exit with a **6-frame typography slide**.
3. **`S3` Ingredient Impact 2 (`03:84 – 05:88`)** — *Veo 9:16*
   - High-speed macro drop, underwater plunge, or gloved knife slice.
   - Headline sits cleanly inside the uncluttered **top 26% safe zone**.
4. **`S4` Ingredient Impact 3 (`05:88 – 07:92`)** — *Veo 9:16*
   - Dry roasted beans/nuts tumble, solid curd scoop, or structured ingredient array.
   - Respect dry-state & 4-tier texture rules from `references/physics-and-texture-spec.md`.
5. **`S5` Ingredient Impact 4 (`07:92 – 09:64`)** — *Veo 9:16*
   - Lush milk/tea wave, honey ribbon, or glossy sauce surge with strong foley peak.
6. **`S6A` & `S6B` 50/50 Split-Screen Elevator Stage (`09:64 – 15:04`)** — *Hybrid*
   - **Bottom 50%**: Locked 90° orthographic top-down tabletop with full-bleed macro ingredients (~20% frame width each). Never moves horizontally.
   - **Top 50%**: Horizontal `16:9` Veo fluid/macro motion backdrop.
   - **Foreground**: SKU 1 stands firmly on the lower ingredients (`S6A`), then swaps vertically with SKU 2 in a tight **5-frame elevator bounce** (`S6B`).
7. **`S7` Three-Column Memory Climax (`15:04 – 17:36`)** — *Static + Code*
   - Three vertical columns scroll in alternating directions (up / down / up), snapping cleanly so half-product cutouts visually align with half-ingredient macros.
   - Accelerate sharply on the last **4 frames** with vertical directional motion blur directly into `S8`.
8. **`S8` Hero KV Lockup (`17:36 – 22:68`)** — *Static + Code*
   - Dual SKUs settle centered side-by-side with soft contact shadows, brand mark, product names, and campaign tagline held for **~5.3 seconds** to maximize recall.

---

## 3. Minimalist Transition Specs (50fps)

| Transition | Frames | Seconds | Code Implementation Hint |
| :--- | :---: | :---: | :--- |
| Linear Wipe | `7f` | `0.14s` | Animated `clip-path: inset(0 X% 0 0)` with `cubic-bezier(0.22, 1, 0.36, 1)` |
| Text Slide | `6f` | `0.12s` | Masked `translateY(100% -> 0%)` + opacity ramp over 6 frames |
| Elevator Swap | `5f` | `0.10s` | Outgoing SKU `translateY(0 -> -110%)`, incoming SKU `translateY(110% -> 0)` with subtle overshoot |
| Whip Blur | `4f` | `0.08s` | Rapid `translateY` spike + vertical blur filter (`feGaussianBlur stdDeviation="0 28"`) |
