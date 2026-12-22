# Bakes the soft shadows and glows of the booster cards into pictures, so browsers without a
# graphics card do not have to blur anything live (that made the page run at 11 frames a second).
# Reads the clean item pictures in claude/booster-art/, writes images/booster/ and images/booster/glow/.
# Run from the repo root after adding an item picture: py claude/booster-bake.py   (needs Pillow)
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter

OUT = Path('images/booster')


# Puts a thin dark edge and a soft shadow under an item
def bake_item(source):
    item = Image.open(source).convert('RGBA')
    side, bottom = 36, 56
    size = (item.width + 2 * side, item.height + side + bottom)
    alpha = Image.new('L', size)
    alpha.paste(item.getchannel('A'), (side, side))
    result = Image.new('RGBA', size)
    for blur, drop, strength in ((15, 20, 0.6), (2, 0, 0.9)):
        moved = Image.new('L', size)
        moved.paste(alpha, (0, drop))
        shadow = Image.new('RGBA', size, (0, 0, 0, 255))
        shadow.putalpha(moved.filter(ImageFilter.GaussianBlur(blur)).point(lambda a: int(a * strength)))
        result.alpha_composite(shadow)
    result.alpha_composite(item, (side, side))
    result.save(OUT / source.name, quality=85)


# Draws the glow around a card (13.75 by 19.2 em) with 3 em of room on every side, 12 px per em
def bake_glow(name, color, size, strength, shadow):
    em, room = 12, 36
    full = (165 + 2 * room, 230 + 2 * room)
    def layer(rgb, grow, drop, blur, alpha):
        mask = Image.new('L', full)
        ImageDraw.Draw(mask).rounded_rectangle((room - grow, room - grow + drop, full[0] - room + grow, full[1] - room + grow + drop), 9, fill=255)
        mask = mask.filter(ImageFilter.GaussianBlur(blur)).point(lambda a: int(a * alpha))
        picture = Image.new('RGBA', full, rgb + (255,))
        picture.putalpha(mask)
        return picture
    result = Image.new('RGBA', full)
    if shadow:
        result.alpha_composite(layer((0, 0, 0), -2, int(em * 1.2), 7, 0.6))
    result.alpha_composite(layer(color, size // 3, 0, size / 2, strength))
    (OUT / 'glow').mkdir(exist_ok=True)
    result.save(OUT / 'glow' / f'{name}.webp', quality=80)


for picture in sorted(Path('claude/booster-art').glob('*.webp')):
    bake_item(picture)
bake_glow('common', (157, 157, 157), 7, 0.9, True)
bake_glow('uncommon', (30, 255, 0), 8, 0.9, True)
bake_glow('rare', (0, 112, 221), 11, 1, True)
bake_glow('epic', (163, 53, 238), 14, 1, True)
bake_glow('legendary', (255, 128, 0), 17, 1, True)
bake_glow('back', (255, 236, 170), 9, 0.45, False)
bake_glow('back-special', (255, 236, 170), 16, 0.8, False)
