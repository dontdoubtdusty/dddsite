# Writes claude/booster-gallery.html: any booster item at every rarity, foil and alternate art, side by side.
# The styles and code are copied out of booster.html, so run this again after changing that page.
# Run from the repo root: py claude/booster-gallery.py
from pathlib import Path


# Takes the text between two markers
def between(text, start, end):
    return text.split(start, 1)[1].split(end, 1)[0]


page = Path('booster.html').read_text(encoding='utf-8')
style = between(page, '<style>', '</style>')
code = between(page, '<script>', '// ---------- Game flow ----------')
for path in ('images/', './cardbackshr.jpg', 'shrekbg.jpg'):
    style = style.replace(f"url('{path}", f"url('../{path}")
code = code.replace('`names/', '`../names/')
code = code.replace('`images/', '`../images/').replace("url('images/", "url('../images/")

HTML = '''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Booster card gallery</title>
    <style>/*STYLE*/</style>
    <style>
        :root { --columns: 5; --gap: 30px; }
        .table { padding-top: 50px; row-gap: 46px; }
        .controls { display: flex; flex-wrap: wrap; justify-content: center; gap: 14px; font: bold 16px system-ui, sans-serif; color: #fff; text-shadow: 0 1px 3px #000; }
        .controls select, .controls button { padding: 8px 14px; font: inherit; }
        .row-name { grid-column: 1 / -1; margin-bottom: -20px; text-align: center; font: bold 20px system-ui, sans-serif; color: #fff; text-shadow: 0 1px 3px #000, 0 0 6px #000; }
        .missing { align-self: center; text-align: center; color: #fff; opacity: 0.7; font: 15px system-ui, sans-serif; }
    </style>
</head>
<body>
    <button id="soundButton" type="button" style="display: none"></button> <!-- the copied sound code looks for it -->
    <main class="container">
        <div class="controls">
            <label>Item <select id="itemChoice"></select></label>
            <button id="placeButton" type="button">Different place</button>
        </div>
        <div id="table" class="table"></div>
    </main>
    <script>/*CODE*/
        const reducedMotion = matchMedia('(prefers-reduced-motion: reduce)');
        const itemChoice = document.getElementById('itemChoice');
        const VERSIONS = [[null, null], ['rainbow', null], ['mirror', null], ['dust', null], [null, 'full-art'], [null, 'sketch'], ['dust', 'full-art'], ['mirror', 'sketch']];
        let scene = 'swamp';

        // Draws one face-up card, or a note when that version does not exist
        function show(type, rarity, foil, altArt, stuff = null) {
            if ((stuff || ALT_ARTS[altArt]?.specialOnly) && !isSpecial(rarity)) return el('div', 'missing', 'Rare and better only');
            const item = { ...generateItem(rarity), type, name: itemName(rarity, type), scene, foil, altArt, stuff };
            if (stuff) item.description = `Looks a lot like ${pick(data.stuff[stuff])}.`;
            const card = createFlipCard(item, 0);
            card.classList.add('placed', 'flipped');
            const slot = el('div', 'card-slot');
            slot.append(card, createCoins(item.coins));
            return slot;
        }

        // One row per version of the chosen item, or one row per item
        function draw() {
            const every = itemChoice.value === 'Every item';
            const rows = every ? data.items.map(type => [type, type, null, null])
                : VERSIONS.map(([foil, altArt]) => [versionNames({ foil, altArt }) || 'Normal', itemChoice.value, foil, altArt])
                    .concat(Object.keys(data.stuff).map(stuff => [`Made of ${stuff}`, itemChoice.value, null, null, stuff]));
            table.replaceChildren(...rows.flatMap(([title, type, foil, altArt, stuff]) =>
                [el('div', 'row-name', title), ...ALL_RARITIES.map(rarity => show(type, rarity, foil, altArt, stuff))]));
        }

        itemChoice.append(...[...data.items, 'Every item'].map(type => new Option(type)));
        itemChoice.value = 'Orb';
        itemChoice.addEventListener('change', draw);
        document.getElementById('placeButton').addEventListener('click', () => { scene = pick(data.scenes); draw(); });
        loadDataFromFiles().then(draw);
    </script>
</body>
</html>
'''
Path('claude/booster-gallery.html').write_text(HTML.replace('/*STYLE*/', style).replace('/*CODE*/', code), encoding='utf-8')
print('Wrote claude/booster-gallery.html')
