# Booster pack art prompts

Painted pictures for the 35 items in `booster.html`, in the look of the Shrek movies.

## How to do it
1. Make the Sword until it has the look. That picture is the anchor: save it as `claude/booster-art-anchor.png` and do not change it afterwards.
2. Make every other item with the style text, one item line from the table, and the anchor as the reference picture. Always the anchor, never the latest result: copying from copy to copy makes the style drift. Same tool and settings for all 35.
3. Make the Onion and Outhouse next and look at all three on real cards. The owner approves them before the other 32 are made.
4. Ask for transparency with the tool's own setting, not in the prompt. Make pictures at 1024 x 1024 or larger, named after the item (`sword.png`). Claude trims them, shrinks them to about 512 px WebP in `images/booster/` and adds the names to `paintedItems` in `booster.html`.

## Style text (same for every item)
> A single prop from Shrek (2001), the computer-animated fairy-tale comedy film. Early-2000s feature-film 3D CG render: chunky, exaggerated, slightly lopsided storybook shapes with thick rounded edges and a funny, friendly silhouette. Simple smooth surfaces with soft glowing shading and only a few big readable dents, believable handmade materials, a little swamp grime. Not a realistic weapon or antique, not a gritty video game asset, no dense fine detail. Warm golden key light from the upper left, soft green bounce light from below, gentle rim light. Rich, saturated, warm storybook colors, with visible golden light on one side and green light on the other. Slight three-quarter view, whole object visible and centered, filling about 90 percent of a square frame. Isolated object, no floor shadow. No characters, no hands, no text, no logo, no border, no outlines, not a flat illustration, not clip art. The prop is:

With the anchor attached, put this sentence before the style text:
> Use the attached picture only as the style reference: match its rendering, materials, lighting and proportions, but do not include the object it shows.

## Settings that worked (Gemini API)
- Model `gemini-nano-banana-3`, `generateContent`, with `generationConfig.imageConfig`: `aspectRatio` `1:1`, `imageSize` `1K`, `background` `TRANSPARENT`. The anchor goes in as an `inlineData` part (`image/png`) before the text.
- The result is a PNG with real transparency. Fully clear pixels still hold junk color, so clear them (alpha under 16) before trimming and shrinking.
- About $0.034 per picture (December 2026), plus a little for thinking tokens.
- Sword, Onion and Outhouse are made (5 calls: 3 for the Sword, 1 each for the others). They wait for the owner's approval.

## Items
| Item | File | Prompt line |
|---|---|---|
| Sword | `sword.png` | a knight's broadsword with a short, very wide, slightly bent steel blade with a couple of big nicks, an oversized worn brass crossguard, a fat leather-wrapped grip and a big round pommel, tilted diagonally |
| Onion | `onion.png` | a plump golden-brown onion with papery peeling layers, dangling roots and a smudge of swamp mud |
| Outhouse | `outhouse.png` | a crooked wooden swamp outhouse with mossy planks, a crescent moon cut in the door and a sagging shingle roof |
| Darts | `darts.png` | a single fat wooden tavern dart with a hammered iron tip and ragged red feather flights, tilted diagonally |
| Shield | `shield.png` | a dented knight's shield with faded blue paint, riveted iron rim and a round brass boss |
| Amulet | `amulet.png` | a chunky gold amulet with a glowing red gem on a thick chain |
| Ring | `ring.png` | an oversized gold ring with a large pale blue gem, slightly scratched |
| Helmet | `helmet.png` | a battered knight's helmet with a narrow visor slit, dents and a stubby red plume |
| Boots | `boots.png` | one huge scuffed brown leather ogre boot with thick stitching and a muddy sole |
| Gauntlets | `gauntlets.png` | one oversized armored gauntlet, steel plates over worn leather, fingers slightly curled |
| Cloak | `cloak.png` | a heavy hooded red wool cloak with frayed hem and a gold clasp, standing as if worn by nobody |
| Staff | `staff.png` | a gnarled wooden wizard staff whose twisted top grips a glowing pale blue crystal |
| Blade | `blade.png` | a curved cutlass with a wide polished blade and brass hand guard, tilted diagonally |
| Axe | `axe.png` | a heavy double-bladed battle axe with chipped edges and a rough wooden handle |
| Bow | `bow.png` | a sturdy carved wooden longbow with a nocked red-feathered arrow |
| Wand | `wand.png` | a fairy godmother's wand with a glowing golden star on a slim carved stick, a few sparkles around it |
| Orb | `orb.png` | a swirling violet crystal ball on an ornate brass stand |
| Hammer | `hammer.png` | a massive wooden mallet with iron bands and a thick handle |
| Dagger | `dagger.png` | a short ornate dagger with a wide blade, gold guard and red gem pommel |
| Spear | `spear.png` | a guard's spear with a broad steel tip and red cloth tied below it, tilted diagonally |
| Mace | `mace.png` | a spiked iron mace with a stout wooden handle, tilted diagonally |
| Flail | `flail.png` | a spiked iron ball on a short chain attached to a wooden handle |
| Trident | `trident.png` | an ornate golden trident with barbed prongs |
| Crossbow | `crossbow.png` | a bulky wooden crossbow with iron fittings, loaded with one bolt |
| Scythe | `scythe.png` | a farmer's scythe with a long curved blade and a bent wooden handle |
| Pitchfork | `pitchfork.png` | an angry villager's pitchfork with three iron prongs and a rough wooden handle |
| Torch | `torch.png` | an angry villager's burning torch, rag-wrapped top with a bright orange flame |
| Crown | `crown.png` | a slightly too tall gold royal crown with red velvet lining and chunky gems |
| Potion | `potion.png` | a round glass potion bottle with a cork, glowing pink liquid and bubbles |
| Tome | `tome.png` | a thick old storybook with a worn purple leather cover, gold corners and a gem on the front |
| Lantern | `lantern.png` | a rusty iron lantern with a warm candle flame behind thick glass |
| Cauldron | `cauldron.png` | a fat black iron cauldron bubbling over with glowing green swamp stew |
| Key | `key.png` | a big ornate old gold dungeon key, slightly tarnished |
| Mirror | `mirror.png` | an ornate gold hand mirror with a smoky, faintly glowing glass |
| Slipper | `slipper.png` | a sparkling glass slipper with soft blue reflections |
