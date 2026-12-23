# Bakes everything on the booster cards that would be slow to draw live into pictures, so browsers without
# a graphics card have nothing to blur (that made the page run at 11 frames a second).
# Reads the clean item pictures in claude/booster-art/ (crayon drawings in crayon/). Writes, in images/booster/:
#   items/          every item at every rarity, plus Shrek's crayon drawing of it for Rare and better
#   foil/           light rays and foil patterns
#   glow/           the glow around a card
# Run from the repo root after adding a picture: py claude/booster-bake.py   (needs Pillow and numpy)
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import colorsys
import numpy as np
from PIL import Image, ImageChops, ImageDraw, ImageFilter

OUT = Path('images/booster')
ROOM = 0.18  # empty room on every side of an item, as a share of its size; booster.html counts on it (1.36)

# What each rarity does to the painting
TIERS = {
    'common':    dict(color=0.5, contrast=0.75, light=0.98, grime=0.3),
    'uncommon':  dict(color=1.0,  contrast=1.0,  light=1.0),
    'rare':      dict(color=1.4,  contrast=1.18, light=1.12, shine=0.5, rim=(95, 180, 255), rim_power=0.85),
    'epic':      dict(color=1.55, contrast=1.25, light=1.14, shine=0.65, rim=(214, 130, 255), rim_power=1.0,
                      aura=(170, 50, 255), aura_power=1.0, sparks=9),
    'legendary': dict(color=1.6,  contrast=1.3,  light=1.2,  shine=0.85, rim=(255, 214, 95), rim_power=1.2,
                      aura=(255, 150, 20), aura_power=1.0, sparks=12, lifted=True),
}


def blur(mask, size):
    return mask.filter(ImageFilter.GaussianBlur(size))


# A flat color that shows only where the mask is
def tint(mask, rgb, strength=1.0):
    picture = Image.new('RGBA', mask.size, rgb + (255,))
    picture.putalpha(mask.point(lambda a: min(255, int(a * strength))))
    return picture


# Soft random blotches from 0 to 1
def blotches(size, rng):
    total = np.zeros((size[1], size[0]))
    for cells, share in ((6, 0.5), (16, 0.3), (50, 0.2)):
        noise = Image.fromarray((rng.random((cells, cells)) * 255).astype('uint8'))
        total += np.asarray(noise.resize(size, Image.BICUBIC)) / 255 * share
    return np.clip((total - 0.35) / 0.3, 0, 1)


# Changes color, contrast, dirt, shine and edge light of the item itself
def grade(item, look, rng):
    alpha = item.getchannel('A')
    a = np.asarray(alpha) / 255
    rgb = np.asarray(item.convert('RGB')) / 255
    grey = rgb @ np.array([0.3, 0.59, 0.11])
    middle = (grey * a).sum() / a.sum()
    rgb = grey[..., None] + (rgb - grey[..., None]) * look['color']
    rgb = (middle + (rgb - middle) * look['contrast']) * look['light']
    if 'grime' in look:
        dirt = (blotches(item.size, rng) * look['grime'])[..., None]
        rgb = rgb * (1 - dirt) + np.array([0.30, 0.25, 0.17]) * dirt
    if 'shine' in look:
        # The brightest parts of the painting glow a little, like polish catching the light
        bright = np.clip((grey - np.percentile(grey[a > 0.5], 80)) * 2.2, 0, 1) * a
        glow = np.asarray(blur(Image.fromarray((bright * 255).astype('uint8')), 7)) / 255
        rgb = 1 - (1 - np.clip(rgb, 0, 1)) * (1 - glow * look['shine'])[..., None]
    if 'rim' in look:
        # Edge light: strong from the upper right, weaker from the left
        edge = np.zeros_like(a)
        for dx, dy, power in ((-9, 8, 1.0), (7, 1, 0.6)):
            inside = np.asarray(ImageChops.offset(blur(alpha, 4), dx, dy)) / 255
            edge = np.maximum(edge, a * (1 - inside) * power)
        edge = np.clip(edge * look['rim_power'], 0, 1)[..., None]
        rgb = 1 - (1 - np.clip(rgb, 0, 1)) * (1 - edge * np.array(look['rim']) / 255)
    result = Image.fromarray((np.clip(rgb, 0, 1) * 255).astype('uint8')).convert('RGBA')
    result.putalpha(alpha)
    return result


# Small four-point stars scattered around the outline of the item
def add_sparks(picture, alpha, look, rng):
    near = np.asarray(blur(alpha, 16))
    ys, xs = np.nonzero((near > 25) & (near < 110))
    layer = Image.new('L', picture.size)
    draw = ImageDraw.Draw(layer)
    placed = []
    for index in rng.permutation(len(xs)):
        x, y = int(xs[index]), int(ys[index])
        if any((x - px) ** 2 + (y - py) ** 2 < 65 ** 2 for px, py in placed):
            continue
        placed.append((x, y))
        r = int(rng.integers(8, 21))
        t = r * 0.16
        draw.polygon([(x, y - r), (x + t, y - t), (x + r, y), (x + t, y + t), (x, y + r), (x - t, y + t), (x - r, y), (x - t, y - t)], fill=255)
        if len(placed) == look['sparks']:
            break
    picture.alpha_composite(tint(blur(layer, 5), look['rim'], 1.6))
    picture.alpha_composite(tint(layer, (255, 250, 235)))


# A crayon drawing cut out of paper, with an edge in the color of its rarity
def paper_cutout(item, alpha, edge):
    # Everything inside the outline is paper, also where the drawing has gaps
    outside = blur(alpha, 3).point(lambda a: 255 if a > 40 else 0)
    ImageDraw.floodfill(outside, (0, 0), 128)
    inside = outside.point(lambda a: 0 if a == 128 else 255)

    # The paper is a little wider than the drawing
    def around(size, limit):
        return blur(blur(inside, size).point(lambda a: 255 if a > limit else 0), 1)
    result = tint(around(13, 14), edge)
    result.alpha_composite(tint(around(9, 18), (252, 247, 232)))
    result.alpha_composite(item)
    return result


# An item with its shadow and aura baked in, so the browser has nothing to blur.
# The seed text decides where dirt and stars land (booster-stuff.py uses this too)
def dress_item(source, seed, look, sketch=False):
    rng = np.random.default_rng(sum(map(ord, seed)))
    source = source.crop(source.getchannel('A').getbbox())
    pad = (round(source.width * ROOM), round(source.height * ROOM))
    item = Image.new('RGBA', (source.width + 2 * pad[0], source.height + 2 * pad[1]))
    item.paste(source, pad)
    alpha = item.getchannel('A')
    result = Image.new('RGBA', item.size)
    if 'aura' in look:
        result.alpha_composite(tint(blur(alpha, 26), look['aura'], look['aura_power']))
        result.alpha_composite(tint(blur(alpha, 9), look['rim'], 0.75))
    # A lifted item throws its shadow further away
    shadows = ((14, 16, 30, 0.75), (2, 0, 0, 0.8)) if look.get('lifted') else ((15, 0, 20, 0.6), (2, 0, 0, 0.9))
    for size, dx, dy, strength in shadows:
        result.alpha_composite(tint(ImageChops.offset(blur(alpha, size), dx, dy), (0, 0, 0), strength))
    painted = paper_cutout(item, alpha, look['rim']) if sketch else grade(item, look, rng)
    result.alpha_composite(painted)
    if 'sparks' in look:
        add_sparks(result, alpha, look, rng)
    return result


# One painted item at one rarity
def bake_item(name, tier, sketch=False):
    source = Image.open(f'claude/booster-art/{"crayon/" if sketch else ""}{name}.webp').convert('RGBA')
    result = dress_item(source, name + tier, TIERS[tier], sketch)
    result.save(OUT / 'items' / f'{name}-{tier}{"-sketch" if sketch else ""}.webp', quality=82)


# Rays of light fanning out from behind the item
def bake_rays(name, rgb, count):
    size = 480
    y, x = np.mgrid[0:size, 0:size] - size / 2
    angle, distance = np.arctan2(y, x), np.hypot(x, y) / (size / 2)
    beams = np.clip(np.sin(angle * count) * 0.7 + np.sin(angle * (count * 2 + 1) + 1) * 0.3, 0, 1)
    fade = np.clip(1 - distance, 0, 1) ** 0.8
    mask = np.clip(beams * fade * 0.8 + np.clip(1 - distance * 1.5, 0, 1) * 0.6, 0, 1)
    tint(Image.fromarray((mask * 255).astype('uint8')), rgb).save(OUT / 'foil' / f'rays-{name}.webp', quality=80)


# A light, see-through color of the rainbow
def pastel(hue, alpha):
    return tuple(int(c * 255) for c in colorsys.hsv_to_rgb(hue, 0.45, 1)) + (int(alpha * 255),)


# Broken-mirror foil: two pictures of the same shards. Each shard is bright in one and dim in the other,
# so fading between them makes the shards flash one after the other
def bake_mirror():
    rng = np.random.default_rng(7)
    w, h = 330, 460
    points = rng.random((75, 2)) * (w, h)
    y, x = np.mgrid[0:h, 0:w]
    distance = np.sqrt((x[..., None] - points[:, 0]) ** 2 + (y[..., None] - points[:, 1]) ** 2)
    order = np.sort(distance, axis=2)
    cell = distance.argmin(axis=2)
    crack = np.clip(1.6 - (order[..., 1] - order[..., 0]), 0, 1)[..., None]
    hues, first = rng.random(75), rng.random(75) < 0.5
    for side in 'ab':
        colors = np.array([pastel(hue, (0.62 if on == (side == 'a') else 0.08) + rng.random() * 0.15) for hue, on in zip(hues, first)])
        picture = colors[cell] * (1 - crack) + np.array([255, 255, 255, 210]) * crack
        Image.fromarray(picture.astype('uint8')).save(OUT / 'foil' / f'mirror-{side}.webp', quality=80)


# Fairy dust foil: two different scatterings of soft colored bubbles and specks
def bake_dust():
    w, h = 660, 920
    for side, seed in (('a', 3), ('b', 11)):
        rng = np.random.default_rng(seed)
        picture = Image.new('RGBA', (w, h))
        for size, count in ((70, 9), (34, 30), (14, 90), (5, 260)):
            for _ in range(count):
                r = size * (0.6 + rng.random() * 0.6)
                cx, cy, hue = rng.random() * w, rng.random() * h, 0.72 + rng.random() * 0.5
                layer = Image.new('RGBA', (int(2 * r) + 6,) * 2)
                box = (2, 2, 2 * r + 2, 2 * r + 2)
                ImageDraw.Draw(layer).ellipse(box, fill=pastel(hue % 1, 0.35 if size > 10 else 0.95), outline=pastel(hue % 1, 0.9), width=3)
                spot = (int(cx - r), int(cy - r))
                picture.alpha_composite(layer.crop((max(0, -spot[0]), max(0, -spot[1]), *layer.size)), (max(0, spot[0]), max(0, spot[1])))
        picture.resize((w // 2, h // 2), Image.LANCZOS).save(OUT / 'foil' / f'dust-{side}.webp', quality=80)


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


if __name__ == '__main__':
    for folder in ('items', 'foil'):
        (OUT / folder).mkdir(parents=True, exist_ok=True)
    names = [picture.stem for picture in sorted(Path('claude/booster-art').glob('*.webp'))]
    # A few pictures at a time, on separate processor cores
    with ProcessPoolExecutor(max_workers=4) as pool:
        jobs = [pool.submit(bake_item, name, tier) for name in names for tier in TIERS]
        jobs += [pool.submit(bake_item, name, tier, True) for name in names for tier in ('rare', 'epic', 'legendary')]
        for job in jobs:
            job.result()
    bake_rays('epic', (205, 130, 255), 9)
    bake_rays('legendary', (255, 205, 90), 11)
    bake_mirror()
    bake_dust()
    bake_glow('common', (157, 157, 157), 7, 0.9, True)
    bake_glow('uncommon', (30, 255, 0), 8, 0.9, True)
    bake_glow('rare', (0, 112, 221), 11, 1, True)
    bake_glow('epic', (163, 53, 238), 14, 1, True)
    bake_glow('legendary', (255, 128, 0), 17, 1, True)
    bake_glow('back', (255, 236, 170), 9, 0.45, False)
    bake_glow('back-special', (255, 236, 170), 16, 0.8, False)
