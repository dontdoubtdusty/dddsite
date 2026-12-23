# Booster pack art prompts

Painted pictures for the 47 items in `booster.html`, in the look of the Shrek movies.

## How to do it
1. Make the Sword until it has the look. That picture is the anchor: save it as `claude/booster-art-anchor.png` and do not change it afterwards.
2. Make every other item with the style text, one item line from the table, and the reference pictures listed below. Always the anchor, never the latest result: copying from copy to copy makes the style drift. Same tool and settings for all 35.
3. Make the Onion and Outhouse next and look at all three on real cards. The owner approves them before the other 32 are made.
4. Ask for transparency with the tool's own setting, not in the prompt. Make pictures at 1024 x 1024 or larger, named after the item (`sword.png`). Claude trims them, shrinks them to about 512 px WebP in `claude/booster-art/`, runs `py claude/booster-bake.py` (adds the shadow and writes `images/booster/`) and adds a new item to `items` in `booster.html`.

## Style text (same for every item)
> The first two attached pictures are frames from the first Shrek movie (2001). The third is a finished prop from the same set: match how simple, smooth and plain it is. Use them only as references for how the movie was rendered: its lighting, materials, colors and softness. Do not copy any character, clothing, frame or background from them. Make one new isolated prop that would look at home in the same shot, rendered by the same 2001 software.
> Lighting: one hard directional light from the upper left, like a stage lamp, the opposite side falling into a deep, nearly black shadow, with the object's own parts casting dark shadows on it. Very little fill light, no glowing rim light.
> Materials: soft and airbrushed like the clothes of the dwarfs, never photo-real. completely matte, dry and chalky, almost no shine. One simple even texture per material wrapped over a plain form, slightly blurry. No carved chips, no scratches, no moss, no bright worn edges.
> Shape: plain, sturdy, ordinary construction with smooth curves and clean edges, slightly thick proportions. Not bent, not lopsided, not cute, not low-poly.
> Color: dusty, muted browns, grays and olives. Finish: slightly soft and hazy like old film, a bit stiff and artificial.
> Whole object visible and centered, filling about 90 percent of a square frame, slight three-quarter view. No floor, no ground shadow, no characters, no hands, no text, no border, no outlines. The prop is:

## Reference pictures
The owner's movie frames are in `claude/movie-frames/` on the owner's PC. That folder is hidden from git on purpose (this repo is a public site). `claude/booster-paint.py` sends them in this order, before the text:
- **Items:** `dwarfs.png`, `cornfield.png` (Shrek and Donkey between wooden carts; it replaces the arena frame used for the first three items), then `claude/booster-art-anchor.png`, the finished Sword.
- **Places:** `sunflowers.png`, `duloc-gate.png`, `cornfield.png`.

## Settings that worked (Gemini API)
- Model `gemini-nano-banana-3`, `generateContent`, with `generationConfig.imageConfig`: `aspectRatio` `1:1`, `imageSize` `1K`, `background` `TRANSPARENT`. The anchor goes in as an `inlineData` part (`image/png`) before the text.
- The result is a PNG with real transparency. Fully clear pixels still hold junk color, so clear them (alpha under 16) before trimming and shrinking.
- About $0.034 per picture (December 2026), plus a little for thinking tokens.
- Sword, Onion and Outhouse are made (18 calls over four rounds). The owner approved them on 2026-12-22 as the look for the rest.
- What the earlier rounds got wrong: soft even light, too much shine, carved wear, cute bent shapes. The movie has one hard light with near-black shadows, dry matte surfaces, one even texture per material and plain sturdy shapes.
- Item lines need the same treatment: a few big plain parts, and a short list of what to leave out (cracks, knots, hinges, frayed edges). Words like ragged, gnarled, ornate or battered bring the modern look back. All 32 other lines were rewritten this way on 2026-12-22 and worked on the first try.

## Items
| Item | File | Prompt line |
|---|---|---|
| Sword | `sword.png` | a medieval knight's sword with a short, wide, plain gray steel blade, a straight thick dull brass crossguard, a brown leather grip and a round pommel, tilted diagonally with the tip toward the upper left |
| Onion | `onion.png` | an onion modeled as one simple smooth round ball that tapers into a short plain stem, dusty golden-brown, with only a few wide, faint, blurry vertical stripes painted on it, one plain thick skin flap folded down at the side casting a dark shadow, and five or six short thick simple roots. No cracks, no torn edges, no papery fibers, no gloss |
| Outhouse | `outhouse.png` | a plain wooden outhouse built from a few wide straight flat boards and thick square beams like the wooden gallows in the arena picture, reddish-brown wood with one faint blurry texture, straight clean edges, a crescent moon hole cut in the door, a simple slanted plank roof casting a hard dark shadow over the top of the door. No hinges, no cracks, no wood knots, no wavy edges |
| Darts | `darts.png` | one fat plain wooden tavern dart with a short dull iron point and three thick flat faded red fins, tilted diagonally with the point toward the upper left. No feathers, no dents, no wood grain detail |
| Shield | `shield.png` | a plain knight's shield, one smooth curved plate painted flat dusty blue, with a thick plain iron rim and one round dull brass knob in the middle. No dents, no emblem, no rivets |
| Amulet | `amulet.png` | a thick round dull gold disc with one large smooth dark red stone in the middle, hanging from a few big plain chain links. No glow, no engraving |
| Ring | `ring.png` | one very thick plain dull gold band standing upright with a single large smooth pale blue stone in a simple round setting. No engraving, no sparkle, no scratches |
| Helmet | `helmet.png` | a plain knight's helmet, a smooth rounded gray steel dome with one straight dark eye slit and a short thick faded red brush on top. No dents, no rivets, no engraving |
| Boots | `boots.png` | one huge plain brown leather boot with a wide round toe, a thick flat sole and one simple folded cuff. No laces, no stitching, no mud |
| Gauntlets | `gauntlets.png` | one big plain steel armored glove standing upright, thick simple fingers and one wide smooth cuff, a strip of brown leather at the wrist. No rivets, no small plates |
| Cloak | `cloak.png` | a heavy hooded cloak in dusty red wool standing as if worn by nobody, the hood empty and nearly black inside, a few wide soft folds and one round dull gold clasp. No frayed edges, no pattern |
| Staff | `staff.png` | a tall thick straight wooden staff, its top a simple fork holding one smooth pale blue ball, tilted diagonally. No twisting, no carving, no glow. Built extra thick and chunky, so it stays easy to see when the picture is small. |
| Blade | `blade.png` | a plain curved cutlass with one wide smooth gray steel blade, a simple thick dull brass hand guard and a brown grip, tilted diagonally with the tip toward the upper left. No notches, no engraving |
| Axe | `axe.png` | a heavy battle axe with two wide smooth gray steel blades and one thick straight brown wooden handle, tilted diagonally. No chips, no engraving, no wood knots |
| Bow | `bow.png` | a thick plain curved wooden longbow with a straight pale string and one simple wooden arrow resting across it, three flat red fins at its end. No carving, no feathers |
| Wand | `wand.png` | a slim plain pale wooden stick with one thick smooth five-pointed dull gold star on its end, tilted diagonally. No sparkles, no glow, no carving. Built extra thick and chunky, so it stays easy to see when the picture is small. |
| Orb | `orb.png` | one large smooth deep violet ball with a faint blurry cloud inside, resting on a plain thick dull brass ring with three short feet. No engraving, no glow |
| Hammer | `hammer.png` | a massive plain wooden mallet, one thick barrel-shaped head with two wide flat iron bands and a thick straight handle, tilted diagonally. No cracks, no wood knots |
| Dagger | `dagger.png` | a short plain dagger with one wide smooth gray steel blade, a thick straight dull gold crossguard, a dark brown grip and one round dark red stone at the end, tilted diagonally with the tip toward the upper left. No engraving |
| Spear | `spear.png` | a guard's spear, shortened so it reads well in a square, with one broad smooth leaf-shaped steel tip, a thick straight wooden shaft and one plain band of red cloth below the tip, tilted diagonally with the tip toward the upper left. No frayed cloth. Built extra thick and chunky, so it stays easy to see when the picture is small. |
| Mace | `mace.png` | a plain iron mace, one smooth dark iron ball with eight short thick blunt cones, on a thick straight wooden handle, tilted diagonally. No rust, no scratches |
| Flail | `flail.png` | one smooth dark iron ball with a few short thick blunt cones, hanging from four big plain chain links on a thick straight wooden handle. No rust, no scratches |
| Trident | `trident.png` | a plain dull gold trident, shortened so it reads well in a square, with three thick smooth pointed prongs on a thick straight shaft, tilted diagonally. No engraving, no small barbs. Built extra thick and chunky, so it stays easy to see when the picture is small. |
| Crossbow | `crossbow.png` | a bulky plain crossbow, one thick brown wooden stock, one thick curved dark iron bow, a straight pale string and one short wooden bolt. No screws, no carving |
| Scythe | `scythe.png` | a farmer's scythe, shortened so it reads well in a square, with one long smooth curved gray blade and a thick, gently curved wooden handle with one short grip. No rust, no notches. Built extra thick and chunky, so it stays easy to see when the picture is small. |
| Pitchfork | `pitchfork.png` | a farmer's pitchfork, shortened so it reads well in a square, with three thick smooth dark iron prongs and a thick straight wooden handle, tilted diagonally. No rust, no splinters |
| Torch | `torch.png` | a thick straight wooden torch with one plain wrapped cloth head and a single soft, simple orange flame shaped like a teardrop, tilted slightly. No sparks, no smoke, no loose rags |
| Crown | `crown.png` | a tall plain dull gold crown, one smooth band with five simple points each ending in a small ball, dark red velvet inside and three large smooth round stones on the band. No engraving, no sparkle |
| Potion | `potion.png` | a round thick glass bottle with a short neck and a plain cork, two thirds full of flat dusty pink liquid. Only one small soft highlight on the glass, no bubbles, no label, no glow |
| Tome | `tome.png` | a thick closed book with a plain dusty purple cover, four simple dull gold corners, one smooth round stone in the middle of the front and flat cream page edges. No writing, no scratches, no torn pages |
| Lantern | `lantern.png` | a plain dark iron lantern, a simple box frame with four flat cloudy glass panes, a pointed lid, one thick ring on top and one small soft candle flame inside. No rust, no small ornaments |
| Cauldron | `cauldron.png` | a fat round plain black iron cauldron on three short legs with one thick rim, filled to the top with smooth dull green stew with two or three large round bubbles. No drips, no glow, no steam |
| Key | `key.png` | one big plain dull gold key, a thick ring at one end, a thick straight shaft and two simple square teeth, tilted diagonally. No engraving, no tarnish marks |
| Mirror | `mirror.png` | a plain hand mirror, one thick smooth dull gold oval frame with a short thick handle and flat cloudy gray-blue glass. No reflection of anything, no engraving, no glow |
| Slipper | `slipper.png` | one simple smooth glass slipper with a short thick heel, pale cloudy blue glass with one small soft highlight. No sparkles, no engraving, no bow |
| Candle | `candle.png` | a short, very thick candle made of dull yellow-brown earwax, one fat rounded column with a few big soft lumps and two or three thick smooth drips down the side, standing on a small plain dull iron dish, with one short dark wick and a single small soft orange flame shaped like a teardrop. No glow, no smoke, no shine, no thin drips |
| Waffles | `waffles.png` | a stack of three very thick round golden-brown waffles with a few big deep square pockets, one plain square pat of pale yellow butter on top and a little thick dull brown syrup running over the edge. No plate, no fruit, no crumbs, no shine |
| Parfait | `parfait.png` | a parfait in one plain thick footed glass, four wide flat clearly separate layers of dusty pink, cream, dull brown and cream, one big smooth round swirl of cream and one plain dark red cherry on top. Only one small soft highlight on the glass, no spoon, no crumbs, no sprinkles |
| Gumdrop | `gumdrop.png` | one single gumdrop candy, a short squat rounded dome as wide as it is tall with a flat bottom, in clear bright grape purple, evenly covered all over in a thick coat of coarse white sugar grains that are easy to see, like a sugared jelly sweet. No holes, no thread, no gloss, no other candy |
| Poster | `poster.png` | one plain sheet of coarse tan paper, a bit crooked, stuck to one short rough grey plank by a single bent nail at the top, the lower corners curling forward and casting a dark shadow on the plank. On the paper a village farmer who cannot draw has painted a monster with a fat brush and one pot of black paint: a wobbly potato-shaped blob for a head, two dots for eyes that are not level, one big zigzag mouth, and two thin stick arms straight out to the sides with three stick fingers each. A few thick clumsy brush strokes in all, off center, one paint drip, most of the paper empty. The drawing is flat, childish and bad: no shading, no fine lines, no detail, no face like a real creature. No words, no letters, no numbers, no scroll rollers |
| Carriage | `carriage.png` | a fairy tale carriage whose body is one big smooth round pale golden-green onion with a few wide, faint, blurry vertical stripes and a short plain stem on top, one simple round window and one plain door, on four big thick plain wooden wheels with a few thick spokes. No horses, no driver, no curly vines, no gold ornaments, no lamps |
| Apple | `apple.png` | one big smooth plain apple, flat dark red, with a short thick brown stem and one simple thick leaf, its top covered by one smooth coat of dull sickly green poison that ends in four or five thick rounded drips. No skull shape, no bite, no glow, no shine |
| Beans | `beans.png` | a small fat pouch of plain brown cloth, its neck open and one thick cord tied loosely around it, with five or six huge smooth plain beans in dusty green, purple and blue in the opening and two more lying against its foot. No patches, no stitching, no sprouts, no glow |
| Egg | `egg.png` | one big smooth plain egg of dull matte gold standing upright in a small simple nest of thick straw. No engraving, no pattern, no cracks, no sparkle, no mirror shine |
| Lute | `lute.png` | a plain wooden lute with one fat smooth pear-shaped body, one simple round dark hole, a short thick straight neck bent back at the top, four thick pale strings and four big round pegs, tilted diagonally. No carving, no inlay, no wood knots, no gloss. Built extra thick and chunky, so it stays easy to see when the picture is small. |
| Balloon | `balloon.png` | a balloon that is a plain olive-green toad blown up into one big smooth tight round ball, with two round bulging eyes, one wide closed mouth and four tiny stubby legs sticking out, floating at the end of one thick pale string tied below it that hangs down in a gentle curve. The toad is the prop itself and is wanted here. No warts, no gloss, no second balloon, no hand holding the string |
| Kebab | `kebab.png` | one whole roasted weedrat on a thick straight wooden stick, simple cartoon food: one plump smooth evenly dark brown roasted body with a round head, two round ears, four short stubby legs and one thick curled tail, the stick running through it lengthwise and tilted diagonally. The rat is the prop itself and is wanted here. No fur, no blood, no bones, no open wounds, no fire, no shine |

## Places
One of these is picked at random behind each item. Painted with the movie frames as references and not the Sword (it would end up in the picture). Same model and settings, except no transparency.

All 16 were painted on 2026-12-22. `claude/booster-paint.py` shrinks them to 512 px WebP in `images/booster/scenes/`; the file names are listed in `scenes` in `booster.html`.

### Style text (same for every place)
> The three attached pictures are frames from the first Shrek movie (2001). Use them only as references for how the movie draws places: its light, colors, textures and softness. Do not copy any character, vehicle, building or sign from them. Make one new empty place that could be a background shot in the same movie, rendered by the same 2001 software.
> Lighting: one strong hard light from the upper left with crisp dark shadows, like the midday sun on the castle wall. For places at night, indoors or in space, one equally clear main light with the same deep shadows.
> Shapes and materials: big plain solid forms, each covered by one simple repeating texture like the stone blocks and the gravel. Plants are many copies of one simple plant. Slightly stiff and artificial, never photo-real. Matte, no shine.
> Color: clear and confident, like the plain blue sky over the yellow sunflowers. One main color for the place, plus one contrast color.
> Composition: square, eye level. The middle is calm and a little brighter than the edges, because an object will stand there. The bottom third is plain open ground. The background is slightly soft, as behind a close-up.
> No characters, no animals, no text, no letters, no border. The place is:

| Place | File | Prompt line |
|---|---|---|
| Swamp | `swamp.png` | a quiet swamp clearing with a few thick mossy tree trunks, still dark green water at the sides and a flat muddy bank in front |
| Dark forest | `dark-forest.png` | a dark forest with a few huge plain tree trunks, blue-gray mist between them and one shaft of pale light on a bare patch of ground |
| Sunflower field | `sunflower-field.png` | rows of large simple sunflowers under a plain deep blue sky, a bare dirt path in front and low green hills behind |
| Windmill farm | `windmill-farm.png` | one plain stone windmill on a round green hill at sunset, a simple wooden fence and flat grass in front |
| Village market | `village-market.png` | a small medieval village square with a few plain timber houses, two striped market stalls and flat cobblestones in front, nobody around |
| Castle hall | `castle-hall.png` | a tall empty stone castle hall with thick round pillars, long plain red banners and one hard beam of light on the stone floor |
| Dungeon | `dungeon.png` | a dark stone dungeon cell with thick block walls, one barred window throwing hard light on the floor and one wall torch |
| Lava moat | `lava-moat.png` | a ruined black castle tower beyond a moat of slow orange lava, dark rock ground in front, red haze in the air |
| Wizard's tower | `wizard-tower.png` | a round stone tower room with crooked wooden shelves of plain bottles and books, a big round window with moonlight and a wooden floor |
| Tavern | `tavern.png` | a dim wooden tavern with thick ceiling beams, barrels along the wall, a warm fireplace glow and a bare wooden floor in front |
| Royal garden | `royal-garden.png` | a royal garden with tall square-cut hedges, a plain stone fountain behind and a pale gravel path in front, under a soft blue sky |
| Misty graveyard | `misty-graveyard.png` | a small hillside graveyard at night with a few plain rounded headstones without writing, one bare tree, low mist and a large pale moon |
| Neon city | `neon-city.png` | a rainy night street in a city of tall plain towers with large simple glowing pink and blue signs without letters, wet flat pavement in front |
| Space station | `space-station.png` | the empty deck of a space station with plain thick metal walls, one huge round window showing a big ringed planet, and a smooth metal floor |
| Inside a computer | `inside-a-computer.png` | a tiny city inside a computer: a flat green circuit board as the ground, big plain black chips as buildings, copper lines as roads and a few soft glowing lights |
| Cheese world | `cheese-world.png` | a land made entirely of cheese in deep warm orange-yellow like old cheddar, under a clear pale blue sky: tall cheese cliffs on the left and right edges full of very big round dark holes, rolling cheese hills with big holes behind, a slow river of melted cheese and a flat cheese floor in front |

## Crayon drawings
Shrek's own drawings, for the Sketchbook cards. The owner picked the crayon style on 2026-12-22 because the first version, made by code from the paintings, looked "like a photoshop filter". Made with `py claude/booster-paint.py --crayon Orb Swamp`; the finished picture of the same item or place is the only reference.

### Items
> The attached picture shows an object. Do not trace it or filter it: look at it once, put it away, and draw it from memory the way a six-year-old would, with thick wax crayons. It should be recognizable and funny, with proportions that are clearly wrong: lopsided, too fat or too thin in places, parts that do not quite meet.
> Heavy wobbly outline in dark crayon, drawn in several goes that overlap. Inside, big impatient back-and-forth scribbles in three or four bright crayon colors, going outside the lines in places and leaving gaps of bare white paper. Visible waxy grain and paper tooth, crumbs of wax, pressure changing along each stroke. No shading, no perspective, no highlights, no gradients, no smooth edges.
> Only the object, whole and centered, filling about 85 percent of a square picture. No background, no paper sheet, no ground, no shadow, no words, no people. The object is:

### Places
> The attached picture shows a place. Do not trace it or filter it: look at it once, put it away, and draw it from memory the way a six-year-old would, with thick wax crayons on cream drawing paper. Pick out only the four or five things that make the place what it is and draw them big, flat and wrong: no perspective, wobbly outlines drawn in several goes, things floating a little.
> Fill with loose back-and-forth scribbles in light, cheerful crayon colors, with a lot of bare paper showing between the strokes, especially in the middle, where another drawing will be glued on top. A strip of sky scribble along the top and ground scribble along the bottom. Visible waxy grain and paper tooth. No shading, no gradients, no smooth edges.
> Fill the whole square to its edges. No words, no people, no border, no table under the paper. The place is:
