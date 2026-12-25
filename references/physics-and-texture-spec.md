# Physics, Texture & Visual Spec (Shared Base)

These physical and visual ground rules apply across **every** editing pack and brand.
Color palette, typography, and layout remain **brand-specific** (never hardcoded).

---

## 1. Brand Ground-Truth Research (Zero Cross-Contamination)

Before generating any static frame or Veo prompt:
1. Check the brand's official website, mini-program, or seasonal launch posters to verify:
   - Exact ingredients and visual anatomy (e.g., jagged whole black tea branches vs. generic tea balls; actual mango/grapefruit/emerald jasmine tea base instead of coffee brown).
   - Product category & serving form: **Beverage**, **Solid Dessert**, **Bakery**, **Hybrid (Drink × Pastry)**, or **Non-Food (Cosmetics / Tech / Apparel)**.
   - Authentic packaging & cup markings (e.g., white line-art deer logo on a clear iced cup — do **not** invent a solid blue circle sticker from the brand's mobile app icon).
2. **Palette Rule**: Derive the color palette from the seasonal product flavor and official campaign poster. **Never mechanically copy the corporate app icon color** into a warm seasonal film, and **never inherit colors from the reference video**.

---

## 2. Four-Tier Food & Beverage Texture Matrix

Never apply a beverage splash template to a solid dessert or thick dairy product. Classify every hero ingredient first:

| Tier | Typical Ingredients | Correct Visual & Motion Treatment | Strictly Forbidden |
| :--- | :--- | :--- | :--- |
| **1. Thin Liquid** | Fresh milk, tea brew, espresso, fruit juice | Continuous bottom-anchored surge/wave, glossy droplets, backlit underwater macro | Muddy solid clumps; flat plastic sticker droplets |
| **2. Thick Sauce / Coulis** | Cheese foam, caramel, fruit puree, chocolate glaze | Slow wall-clinging pour, velvety ribbon pull, viscous glossy sheen | Thin watery mist spray |
| **3. Solid Thick Curd / Cheese** | Greek/dry-curd yogurt (干巴酪), cheesecake, gelato | Matte solid block; silver spoon scooping a smooth, clean concave crater | Runny milk waves; piped buttercream swirl ridges |
| **4. Whipped Cream / Mousse** | Whipped topping, airy mousse | Fluffy cloud-like soft peaks with subtle bounce | Runny liquid dripping |

### Non-Negotiable Physical Rules
- **Dry-State Rule**: Whole roasted coffee beans, nuts, spices, and dry leaves must tumble in **100% dry air or on dry matte surfaces** — never drop roasted beans into bubbling clear water columns unless explicitly illustrating extraction.
- **High-Contrast Backdrop Rule**: White or pale food (thick yogurt, milk, cream, cheesecake) is **STRICTLY FORBIDDEN** on a pure white background. Always pair with a high-contrast matte backdrop (warm sandstone, deep mocha, crimson, charcoal, or emerald) with 45° directional side light.
- **Botanical & Material Realism**: Explicitly specify real botanical anatomy (serrated leaves, natural veins, seedless crisp flesh) and use backlit underwater macro photography cues for submerged drinks to eliminate plastic AI textures.
- **Geometry-Sensitive Finished Goods**: For distinct cakes, croissants, pastries, or signature cosmetic bottles/packaging, **always generate a verified 4K first-frame image first and use Image-to-Video (I2V)**. Never gamble on pure text-to-video (which morphs a palm-sized oval cheesecake into an 8-inch American pie).

---

## 3. Hygiene & Hand Red Lines (Commercial Food Standard)

Bare skin and fingernails next to food immediately destroy 4A commercial polish.
- **Default**: **ZERO hands in frame** (`ZERO hands, ZERO fingers, ZERO bare skin, ZERO nails`). Drive spoons, knives, or skewers from outside the frame edge.
- **Exception (When holding a stick/skewer to slice whole coated fruit is unavoidable)**:
  - Mandatorily specify a **clean food-grade disposable glove** gripping **ONLY the very top tip of the wooden stick** with a clear **6 cm air gap** — absolute zero contact between glove and food.
  - Pair with `x2`–`x3` parallel generation in Google Flow to discard defective sugar shells or hand glitches immediately.

---

## 4. 90° Overhead Tabletop Ruler (Split-Screen / S6 Stage)

A tabletop shot taken at an eye-level or 45° angle loses all ingredients once cropped to the bottom 50% of a 9:16 frame, leaving an empty wooden plank.
- **Camera Angle**: Strict **90° vertical top-down orthographic overhead flat-lay**.
- **Ingredient Scale**: Each individual hero ingredient (fruit slices, nuts, beans, tea leaves, petals) must be large enough to span **~20% of the frame width**.
- **Density**: Full-bleed edge-to-edge coverage across the entire lower half so the foreground product cups sit directly on top of rich macro ingredients.

---

## 5. Typography, Cutout & BGM Standards

- **Typography**: Always generate a 6–8 font specimen card rendered with the **actual brand + product title** (`scripts/make_font_specimen.py`) and match the brand's official typographic elegance (e.g., slender serif/songti vs. bold geometric sans). Reserve the **top 26%** of macro video frames as clean, uncluttered negative space for typography.
- **Cutout Verification**: Always inspect every transparent PNG cutout over a **deep dark maroon (`#240B10`)** background (`scripts/check_cutout_edges.py`) to verify:
  1. Zero white edge halos.
  2. White milk foam / white cup lids are not accidentally punched transparent.
  3. Cup logo and silhouette are crisp and faithful.
- **BGM & Foley Mixing**:
  - Audition at least **20 seconds of the climax** of any custom BGM before committing (avoid sluggish dark trap or overly cheesy tracks that kill commercial energy).
  - Keep **only 100% pure dry ASMR foley** from Veo clips (discard tracks with accidental piano/melody/voice leakage). Apply subtle BGM sidechain/ducking (–3 to –5 dB) on key foley impacts (crisp sugar crack, splash hit, cup land) so sound pops clearly on phone speakers.
