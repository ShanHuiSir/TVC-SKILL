# Google Flow (Veo 3.1 - Fast) Prompt Guide

Isolate **fluid**, **dry-ingredient**, and **solid/bakery** shot rules strictly by slot.
Never mix fluid language into a solid dessert slot or vice versa.

---

## 1. Google Flow Automation Settings

- **URL**: `https://flow.google.com/` (user logs in once in the built-in browser; agent automates the rest).
- **Project Hygiene**: Create a dedicated date-stamped project per brand shoot (e.g., `2026-12-25_BrandName_TVC`).
- **Model**: `Veo 3.1 - Fast` (8-second clips, lowest credit cost, includes native foley audio).
- **Aspect Ratio**:
  - Vertical full-screen macro acts (e.g., `S3`, `S4`, `S5`): **`9:16`**
  - Split-screen upper backdrop acts (e.g., `S6A` / `S6B` upper 50%): **`16:9`**
- **Generation Mode & Batch Count by Risk**:

| Shot Type | Mode | Batch Count | Why |
| :--- | :--- | :--- | :--- |
| Pure fluid wave, milk surge, underwater tea splash | Text-to-Video (T2V) | `x1` | High stability, minimal credit cost |
| Dry coffee beans / nuts / tea leaves macro tumble | Text-to-Video (T2V) | `x1` | Clean physics when dry-state is enforced |
| Knife slicing, spoon scooping, stick dipping, gloved hand | T2V or First-Frame I2V | `x2` – `x3` | High failure risk; parallel blind-pick saves 3× turnaround time |
| Custom-shaped cake, croissant, signature bottle/pack | **First-Frame I2V (Mandatory)** | `x2` | Locks exact silhouette so Veo cannot morph product geometry |

---

## 2. Universal 5-Block English Prompt Formula

Every Google Flow prompt MUST contain all 5 blocks in order:

```text
[Block 1: Camera & Safe Zone]
Commercial 1000fps macro slow-motion <category> shot, <9:16 vertical | 16:9 horizontal>.
<High-contrast matte backdrop color> with 45-degree side light, clean uncluttered top 26% for typography.

[Block 2: Subject & Authentic Texture]
<Exact ingredient/product with physical tier cues from physics-and-texture-spec.md — real botanical anatomy, mirror glaze, matte solid block, or dry roasted sheen.>

[Block 3: Single Continuous Action (8s)]
<Exactly ONE smooth, physically plausible continuous motion under real gravity. No scene cuts, no multi-step choreography.>

[Block 4: Hard Negative Constraints]
STRICTLY NOT white-on-white, ZERO bottles, ZERO cups, ZERO hands, ZERO bare skin, ZERO nails, no text, no logos, no watermarks.

[Block 5: Dry ASMR Foley Audio Control Suffix]
Pure close-up dry ASMR foley ONLY: <exact 1-2 physical sounds>, strictly NO background music, NO piano, NO synth, NO voices.
```

---

## 3. Isolated Shot Formulas & Verified Examples

### A. Thin Liquid / Milk Wave (9:16 · T2V · `x1`)
```text
Commercial 1000fps macro slow-motion beverage shot, 9:16 vertical. Warm muted cream-sandstone matte backdrop with 45-degree side light, clean uncluttered top 26% for typography. A massive, glossy pure ivory fresh milk wave surges smoothly upward from a continuous bottom milk base under real gravity, filling 70% of the frame with crisp droplets. STRICTLY NOT white-on-white, ZERO bottles, ZERO cups, ZERO hands, no text, no watermarks. Pure close-up dry ASMR foley ONLY: lush thick milk wave surge and soft droplets, strictly NO background music, NO piano, NO voices.
```

### B. Underwater Backlit Beverage Macro (9:16 · T2V · `x1`)
```text
Commercial 1000fps backlit underwater macro slow-motion beverage shot, 9:16 vertical. Deep amber backlit liquid environment with crisp caustic light rays, clean uncluttered top 26% for typography. Whole unfurled serrated black tea leaves and crystal-clear ice cubes drift and collide smoothly inside luminous translucent tea brew, releasing fine natural micro-bubbles. ZERO plastic droplets, ZERO tea balls, ZERO bottles, ZERO cups, ZERO hands, no text, no watermarks. Pure close-up dry ASMR foley ONLY: deep resonant underwater plunge and crisp ice clink, strictly NO background music, NO piano, NO voices.
```

### C. Dry Roasted Beans / Nuts Tumble (9:16 · T2V · `x1`)
```text
Commercial 1000fps macro slow-motion coffee shot, 9:16 vertical. Deep matte espresso-charcoal backdrop with crisp 45-degree rim light, clean uncluttered top 26% for typography. 100% bone-dry dark-roasted whole Arabica coffee beans and toasted hazelnuts cascade and tumble crisply in dry air across the lower 70% of the frame. STRICTLY 100% DRY, ZERO water, ZERO bubbles, ZERO liquid splashes, ZERO cups, ZERO hands, no text, no watermarks. Pure close-up dry ASMR foley ONLY: crisp dry roasted coffee bean clatter and nut rattle, strictly NO background music, NO piano, NO voices.
```

### D. Solid Thick Curd Scoop (9:16 · T2V or I2V · `x2`)
```text
Single unbroken 1000fps macro slow-motion dessert shot, 9:16 vertical. Warm muted sandstone matte backdrop with 45-degree side light, clean uncluttered top 26% for typography. A dense, velvety matte block of solid thick Greek dry-curd yogurt rests solidly on stone. A sleek silver dessert spoon (handle extending off-frame, zero hands visible) glides cleanly through the center in ONE smooth motion, carving a sharp, smooth concave scoop with zero runny drips. STRICTLY NOT white-on-white, ZERO liquid milk wave, ZERO piped swirl ridges, ZERO hands, ZERO cups, no text, no watermarks. Pure close-up dry ASMR foley ONLY: soft velvety dense yogurt scoop and subtle silver spoon slide, strictly NO background music, NO piano, NO voices.
```

### E. Solid Coated Fruit Slicing with Gloved Stick Hold (9:16 · T2V · `x3`)
```text
Single unbroken 1000fps macro slow-motion food shot, 9:16 vertical. Deep crimson matte backdrop, clean top 26% for text, 100% bone-dry pale maple wood board. A whole red Fuji candied apple with perfectly smooth mirror-glossy ruby hard sugar glaze on a long wooden stick. A hand wearing a clean food-grade disposable glove grips ONLY the very top end of the stick with a 6cm air gap — ZERO contact with the apple. A stainless-steel chef knife makes ONE clean off-center vertical slice, shattering the thin glass sugar shell and revealing pure white seedless apple flesh. ZERO bare skin, ZERO nails, ZERO apple seeds, ZERO bumpy glaze, no text. Pure close-up ASMR foley ONLY: loud glassy sugar crack and crisp fresh apple slice, strictly NO music, NO piano, NO voices.
```

### F. Split-Screen Upper Backdrop Wave (16:9 · T2V · `x1`)
```text
Commercial 1000fps macro slow-motion horizontal liquid backdrop shot, 16:9 widescreen. Rich golden mango puree and emerald jasmine tea swirl and surge horizontally across the full frame with glossy highlights and fine sunlit droplets under 45-degree side light. ZERO cups, ZERO bottles, ZERO hands, no text, no watermarks. Pure close-up dry ASMR foley ONLY: smooth lush liquid swirl and soft splash, strictly NO background music, NO piano, NO voices.
```

### G. Geometry-Sensitive Bakery / Pastry (9:16 · **First-Frame I2V** · `x2`)
1. First generate a verified 4K first-frame image showing the exact flaky croissant / oval cheesecake silhouette on the target matte backdrop.
2. Upload that frame to Google Flow in **Frames-to-Video (First Frame)** mode and prompt only the micro-motion:
```text
Single unbroken 1000fps macro slow-motion bakery shot starting seamlessly from the first frame, 9:16 vertical. Preserve the exact pastry silhouette, proportions, and golden crust texture of the first frame. A warm thin stream of glossy amber honey slowly ribbons across the crisp flaky ridges as fine golden crumbs shimmer under 45-degree light. ZERO geometry morphing, ZERO hands, ZERO cups, no text, no watermarks. Pure close-up dry ASMR foley ONLY: crisp flaky pastry crackle and soft viscous honey drizzle, strictly NO background music, NO piano, NO voices.
```
