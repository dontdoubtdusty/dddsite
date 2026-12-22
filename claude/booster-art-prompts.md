# Booster pack art prompts

Painted pictures for the 35 items in `booster.html`, in the look of the Shrek movies.

## How to do it
1. Make the Sword until it has the look. That picture is the anchor: save it as `claude/booster-art-anchor.png` and do not change it afterwards.
2. Make every other item with the style text, one item line from the table, and the reference pictures listed below. Always the anchor, never the latest result: copying from copy to copy makes the style drift. Same tool and settings for all 35.
3. Make the Onion and Outhouse next and look at all three on real cards. The owner approves them before the other 32 are made.
4. Ask for transparency with the tool's own setting, not in the prompt. Make pictures at 1024 x 1024 or larger, named after the item (`sword.png`). Claude trims them, shrinks them to about 512 px WebP in `images/booster/` and adds the names to `paintedItems` in `booster.html`.

## Style text (same for every item)
> The first two attached pictures are frames from the first Shrek movie (2001). The third is a finished prop from the same set: match how simple, smooth and plain it is. Use them only as references for how the movie was rendered: its lighting, materials, colors and softness. Do not copy any character, clothing, frame or background from them. Make one new isolated prop that would look at home in the same shot, rendered by the same 2001 software.
> Lighting: one hard directional light from the upper left, like a stage lamp, the opposite side falling into a deep, nearly black shadow, with the object's own parts casting dark shadows on it. Very little fill light, no glowing rim light.
> Materials: soft and airbrushed like the clothes of the dwarfs, never photo-real. completely matte, dry and chalky, almost no shine. One simple even texture per material wrapped over a plain form, slightly blurry. No carved chips, no scratches, no moss, no bright worn edges.
> Shape: plain, sturdy, ordinary construction with smooth curves and clean edges, slightly thick proportions. Not bent, not lopsided, not cute, not low-poly.
> Color: dusty, muted browns, grays and olives. Finish: slightly soft and hazy like old film, a bit stiff and artificial.
> Whole object visible and centered, filling about 90 percent of a square frame, slight three-quarter view. No floor, no ground shadow, no characters, no hands, no text, no border, no outlines. The prop is:

## Reference pictures (in this order, before the text)
1. The owner's movie frame of the seven dwarfs on the dating show.
2. The owner's movie frame of Shrek and Donkey in the arena.
3. `claude/booster-art-anchor.png`, the finished Sword.

The two frames are movie stills, so they are not in the repo. Ask the owner to send them again if they are missing.

## Settings that worked (Gemini API)
- Model `gemini-nano-banana-3`, `generateContent`, with `generationConfig.imageConfig`: `aspectRatio` `1:1`, `imageSize` `1K`, `background` `TRANSPARENT`. The anchor goes in as an `inlineData` part (`image/png`) before the text.
- The result is a PNG with real transparency. Fully clear pixels still hold junk color, so clear them (alpha under 16) before trimming and shrinking.
- About $0.034 per picture (December 2026), plus a little for thinking tokens.
- Sword, Onion and Outhouse are made (18 calls over four rounds). They wait for the owner's approval.
- What the earlier rounds got wrong: soft even light, too much shine, carved wear, cute bent shapes. The movie has one hard light with near-black shadows, dry matte surfaces, one even texture per material and plain sturdy shapes.
- Item lines need the same treatment: a few big plain parts, and a short list of what to leave out (cracks, knots, hinges, frayed edges). Words like ragged, gnarled, ornate or battered bring the modern look back. The other 32 lines still need this rewrite.

## Items
| Item | File | Prompt line |
|---|---|---|
| Sword | `sword.png` | a medieval knight's sword with a short, wide, plain gray steel blade, a straight thick dull brass crossguard, a brown leather grip and a round pommel, tilted diagonally with the tip toward the upper left |
| Onion | `onion.png` | an onion modeled as one simple smooth round ball that tapers into a short plain stem, dusty golden-brown, with only a few wide, faint, blurry vertical stripes painted on it, one plain thick skin flap folded down at the side casting a dark shadow, and five or six short thick simple roots. No cracks, no torn edges, no papery fibers, no gloss |
| Outhouse | `outhouse.png` | a plain wooden outhouse built from a few wide straight flat boards and thick square beams like the wooden gallows in the arena picture, reddish-brown wood with one faint blurry texture, straight clean edges, a crescent moon hole cut in the door, a simple slanted plank roof casting a hard dark shadow over the top of the door. No hinges, no cracks, no wood knots, no wavy edges |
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
