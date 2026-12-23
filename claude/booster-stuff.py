# Bakes the items "made of" what their joke names: a sword of cheese, boots of lava. No painting, no cost.
# Reads the clean item pictures in claude/booster-art/. Writes images/booster/stuff/<item>-<stuff>-<rarity>.webp
# for Rare and better. Which joke gives which stuff is the `stuff` list in booster.html.
# Run from the repo root: py claude/booster-stuff.py            (everything, a few minutes)
#                         py claude/booster-stuff.py poster     (one or more items, after a new painting)
#                         py claude/booster-stuff.py --only=mud (one stuff for every item)
# Needs Pillow and numpy, and claude/booster-bake.py for the shadow, aura and stars.
from concurrent.futures import ProcessPoolExecutor
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
import sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

spec = spec_from_file_location('bake', Path(__file__).with_name('booster-bake.py'))
bake = module_from_spec(spec)
spec.loader.exec_module(bake)

ART = Path('claude/booster-art')
OUT = Path('images/booster/stuff')
SIZE, QUALITY, ALPHA_QUALITY = 480, 78, 60  # smaller than the normal items, because there are ten times as many
STUFFS = ('ice', 'lava', 'gold', 'slime', 'cheese', 'mud', 'chocolate', 'stone', 'mold', 'stars')
HANGING = {'ice': 'icicle', 'lava': 'drip', 'slime': 'drip', 'mud': 'drip', 'chocolate': 'drip'}

# The normal looks push the colors of a painting; these pictures already have strong colors
TIERS = {tier: dict(bake.TIERS[tier], color=1.1, contrast=1.05, light=1.03, shine=0.3) for tier in ('rare', 'epic', 'legendary')}


# Blurs a mask of numbers from 0 to 1
def soft(mask, size):
    picture = Image.fromarray((np.clip(mask, 0, 1) * 255).astype('uint8'))
    return np.asarray(picture.filter(ImageFilter.GaussianBlur(size))) / 255


# Cloudy noise from 0 to 1; more cells give smaller clouds
def clouds(h, w, cells, seed):
    rng = np.random.default_rng(seed)
    total, share = np.zeros((h, w)), 0.5
    for _ in range(4):
        grid = Image.fromarray((rng.random((max(2, cells * h // w), cells)) * 255).astype('uint8'))
        total += np.asarray(grid.resize((w, h), Image.BICUBIC)) / 255 * share
        cells, share = cells * 2, share / 2
    return total / 0.94


# Splits the picture into shards. Gives the distance to the nearest crack and a random number per shard
def shards(h, w, count, seed, bend):
    rng = np.random.default_rng(seed)
    points = rng.random((count, 2)) * (w, h)
    y, x = np.mgrid[0:h, 0:w].astype(float)
    x += (clouds(h, w, 6, seed + 1) - 0.5) * bend
    y += (clouds(h, w, 6, seed + 2) - 0.5) * bend
    distance = np.hypot(x[..., None] - points[:, 0], y[..., None] - points[:, 1])
    nearest = np.partition(distance, 1, axis=2)
    return nearest[..., 1] - nearest[..., 0], rng.random(count)[distance.argmin(2)]


# Colors a picture of numbers: each stop is (number, (red, green, blue))
def ramp(values, *stops):
    return np.stack([np.interp(values, [at for at, _ in stops], [rgb[c] / 255 for _, rgb in stops]) for c in range(3)], -1)


# Light from the upper left on a height map, 0.5 is flat
def relief(height, power):
    down, right = np.gradient(height)
    return np.clip(0.5 - (right + down) * power, 0, 1)


# Lays a color over a picture where the mask is; without a color it brightens toward white
def lay(picture, mask, color=(1, 1, 1)):
    mask = np.clip(mask, 0, 1)[..., None]
    return picture * (1 - mask) + np.asarray(color) * mask


# Random round spots inside the item that do not touch each other: x, y, radius
def spots(alpha, rng, tries, small, large, gap):
    h, w = alpha.shape
    found = []
    for _ in range(tries):
        x, y, r = rng.random() * w, rng.random() * h, small + rng.random() ** 2 * (large - small)
        if alpha[int(y), int(x)] > 0.5 and all(np.hypot(x - a, y - b) > r + s + gap for a, b, s in found):
            found.append((x, y, r))
    return found


# Repaints an item in one stuff. `light` is how bright the painting is at each spot, from 0 to 1
def repaint(stuff, light, alpha, seed):
    h, w = alpha.shape
    rng = np.random.default_rng(seed)
    y, x = np.mgrid[0:h, 0:w]
    if stuff == 'ice':
        crack, shard = shards(h, w, 26, seed, 30)
        color = ramp(light * 0.72 + (shard - 0.5) * 0.34 + 0.12, (0, (10, 52, 100)), (0.35, (48, 138, 196)), (0.65, (140, 214, 240)), (0.88, (214, 244, 255)), (1, (255, 255, 255)))
        frost = np.clip((alpha - soft(alpha, 16)) * 2.4 * alpha * (0.4 + clouds(h, w, 24, seed)), 0, 1)
        return lay(lay(color, np.clip(1.5 - crack / 1.3, 0, 1) * 0.75), frost * 0.85)
    if stuff == 'lava':
        crack, _ = shards(h, w, 34, seed, 46)
        crust = ramp(light * 0.8 + clouds(h, w, 20, seed) * 0.35 - 0.1, (0, (14, 8, 8)), (0.6, (62, 34, 28)), (1, (122, 74, 56)))
        crust *= (0.6 + 0.8 * relief(soft(crack / 14, 2) * 9, 0.5))[..., None]
        heat = np.clip(1.15 - crack / 6.5, 0, 1)
        glow = crust + np.clip(soft(heat, 9) * 1.1, 0, 1)[..., None] * (0.75, 0.17, 0)
        return lay(glow, heat * 2.2, ramp(heat, (0, (120, 14, 0)), (0.45, (255, 82, 0)), (0.8, (255, 190, 40)), (1, (255, 250, 190))))
    if stuff == 'gold':
        bright = np.clip(0.5 + (light - 0.5) * 1.25, 0, 1)
        bright += 0.13 * np.sin(bright * 9 + clouds(h, w, 3, seed) * 5)
        return ramp(bright, (0, (56, 26, 2)), (0.3, (150, 84, 8)), (0.55, (226, 152, 26)), (0.78, (255, 214, 86)), (0.93, (255, 246, 190)), (1, (255, 255, 240)))
    if stuff == 'slime':
        bumps = relief(soft(clouds(h, w, 5, seed), 5) * 70 + soft(alpha, 10) * 26, 0.32)
        color = ramp(light * 0.45 + bumps * 0.6 - 0.02, (0, (14, 46, 4)), (0.4, (66, 132, 14)), (0.7, (140, 206, 34)), (1, (226, 255, 130)))
        color = lay(color, (bumps - 0.72) * 4)
        for a, b, r in spots(alpha, rng, 40, 4, 15, 4):
            ring = np.exp(-((np.hypot(x - a, y - b) / r - 1) * 5) ** 2) * 0.55
            color = lay(color, ring + np.exp(-(((x - a) / r + 0.35) ** 2 + ((y - b) / r + 0.35) ** 2) * 13) * 0.9)
        return color
    if stuff == 'cheese':
        color = ramp(light * 0.75 + 0.2 + clouds(h, w, 30, seed) * 0.08, (0, (140, 74, 4)), (0.35, (226, 146, 22)), (0.7, (255, 204, 66)), (1, (255, 238, 150)))
        for a, b, r in spots(alpha, rng, 400, 9, 35, 7):
            across, slope = np.hypot(x - a, (y - b) * 1.12) / r, (x - a + y - b) / r
            color = lay(color, (1 - across) * r / 1.6, ramp(slope * 0.5 + 0.5, (0, (120, 58, 0)), (0.6, (196, 116, 14)), (1, (244, 176, 50))))
            color = lay(color, np.exp(-((across - 1.06) * 12) ** 2) * np.clip(slope * 0.6, 0, 1) * 0.6)
        return color
    if stuff == 'mud':
        lumps = relief(soft(clouds(h, w, 9, seed), 3) * 60 + soft(alpha, 9) * 24, 0.34)
        color = ramp(light * 0.4 + lumps * 0.62, (0, (22, 12, 5)), (0.45, (82, 50, 24)), (0.75, (134, 90, 48)), (1, (190, 146, 92)))
        for a, b, r in spots(alpha, rng, 60, 3, 9, 10):  # little stones and bits
            across, slope = np.hypot(x - a, (y - b) * 1.3) / r, (x - a + y - b) / r
            color = lay(color, (1 - across) * r / 1.5, ramp(0.5 - slope * 0.5, (0, (60, 50, 40)), (1, (184, 170, 146))))
        return lay(color, (lumps - 0.8) * 3.5, (1, 0.95, 0.85))
    if stuff == 'chocolate':
        bumps = relief(soft(clouds(h, w, 3, seed), 8) * 60 + soft(alpha, 12) * 30, 0.3)
        color = ramp(light * 0.6 + bumps * 0.45 - 0.05, (0, (28, 11, 5)), (0.45, (88, 42, 20)), (0.75, (140, 76, 40)), (1, (226, 164, 116)))
        color = lay(color, (bumps - 0.74) * 3.5, (1, 0.93, 0.86))
        candy = [(1, 0.36, 0.55), (0.35, 0.8, 1), (1, 0.85, 0.25), (0.55, 0.9, 0.4), (1, 1, 1)]
        for a, b, _ in spots(alpha, rng, 90, 9, 10, 9):  # sprinkles
            turn = rng.random() * np.pi
            along, side = (x - a) * np.cos(turn) + (y - b) * np.sin(turn), (y - b) * np.cos(turn) - (x - a) * np.sin(turn)
            away = np.hypot(np.maximum(np.abs(along) - 7, 0), side)
            color = lay(color, (5.5 - away) * 0.5, (0.12, 0.05, 0.02))
            color = lay(color, 4.2 - away, np.array(candy[rng.integers(len(candy))]) * np.clip(0.95 - side * 0.07, 0, 1)[..., None])
        return color
    if stuff == 'stone':
        crack, shard = shards(h, w, 9, seed, 90)
        grain = clouds(h, w, 60, seed)
        color = ramp(light * 0.7 + grain * 0.4 - 0.1 + (shard - 0.5) * 0.08, (0, (38, 38, 42)), (0.45, (116, 114, 112)), (0.8, (186, 182, 174)), (1, (232, 228, 218)))
        color *= (0.7 + 0.6 * relief(grain * 9, 0.5))[..., None]
        color = lay(color, 1.3 - crack / 1.8, (0.12, 0.12, 0.13))
        moss = np.clip((clouds(h, w, 6, seed + 5) - 0.58) * 9, 0, 1) * (0.5 + grain * 0.6)
        return lay(color, moss * 0.8, ramp(grain, (0, (36, 58, 16)), (1, (128, 158, 52))))
    if stuff == 'mold':
        grain = clouds(h, w, 50, seed)
        color = ramp(light * 0.7 + grain * 0.3 - 0.05, (0, (44, 24, 12)), (0.5, (146, 80, 34)), (1, (214, 142, 78)))  # rust
        color = lay(color, (clouds(h, w, 9, seed + 3) - 0.55) * 6, (0.3, 0.14, 0.06))
        for a, b, r in spots(alpha, rng, 160, 12, 46, -8):  # furry rings: white edge, blue-green middle
            edge = np.hypot(x - a, y - b) / r + (clouds(h, w, 26, int(a * 7 + b)) - 0.5) * 0.5
            color = lay(color, (1 - edge) * 5, ramp(edge + (grain - 0.5) * 0.7, (0, (62, 110, 84)), (0.55, (126, 172, 138)), (0.85, (226, 234, 214)), (1, (246, 246, 236))))
        return color
    # stars: a piece of the night sky, with the shape of the item kept as faint light
    cloud = clouds(h, w, 4, seed)
    color = ramp(light * 0.42 + cloud * 0.5, (0, (6, 6, 34)), (0.4, (36, 24, 98)), (0.65, (112, 52, 168)), (0.85, (226, 108, 190)), (1, (255, 214, 236)))
    rim = np.clip((alpha - soft(alpha, 7)) * 2 * alpha, 0, 1)
    color = lay(color, rim * 0.8, (0.75, 0.86, 1))
    for a, b, r in spots(alpha, rng, 130, 1.2, 5, 5):
        away = np.hypot(x - a, y - b)
        cross = np.exp(-np.minimum(np.abs(x - a), np.abs(y - b)) * 1.4 - away / r * 0.8) if r > 2.6 else 0
        color = lay(color, np.exp(-(away / r * 1.8) ** 2) * 1.2 + cross)
    return color


# Icicles or drips growing down from the lower edge of the item, as a mask
def hanging_bits(alpha, shape, seed):
    h, w = alpha.shape
    rng = np.random.default_rng(seed)
    mask = Image.new('L', (w * 2, h * 2))  # drawn at double size for smooth edges
    draw = ImageDraw.Draw(mask)
    for x in np.linspace(0.08, 0.92, 8) * w:
        x = int(np.clip(x + rng.normal() * w * 0.025, 0, w - 1))
        solid = np.nonzero(alpha[:, x] > 0.6)[0]
        if not len(solid):
            continue
        y, length, r = solid[-1] - 5, (rng.random() ** 1.4 * 0.16 + 0.045) * h, 8 + rng.random() * 7
        if shape == 'icicle':
            r *= 1.3
            outline = [(x - r, y - 6), (x + r, y - 6), (x + 1, y + length)]
        else:
            thin, neck, end = r * 0.55, y + length * 0.35, y + length
            outline = [(x - r * 1.5, y - 7), (x + r * 1.5, y - 7), (x + thin, neck), (x + thin, end), (x - thin, end), (x - thin, neck)]
            draw.ellipse([(x - r * 0.85) * 2, (end - r * 0.85) * 2, (x + r * 0.85) * 2, (end + r * 1.1) * 2], fill=255)
        draw.polygon([(a * 2, b * 2) for a, b in outline], fill=255)
    return np.asarray(mask.resize((w, h), Image.LANCZOS)) / 255


# Turns one painting into one stuff, still without shadow and aura
def make(item, stuff):
    seed = sum(map(ord, item + stuff))
    painting = Image.open(ART / f'{item}.webp').convert('RGBA')
    painting = painting.crop(painting.getchannel('A').getbbox())
    room = int(painting.height * 0.17) if stuff in HANGING else 0
    canvas = Image.new('RGBA', (painting.width, painting.height + room))
    canvas.paste(painting, (0, 0))
    pixels = np.asarray(canvas) / 255
    alpha = pixels[..., 3]
    grey = pixels[..., :3] @ np.array([0.3, 0.59, 0.11])
    grey = np.where(alpha < 0.1, grey[alpha > 0.5].mean(), grey)
    dark, bright = np.percentile(grey[alpha > 0.5], [3, 97])
    light = np.clip((grey - dark) / (bright - dark + 1e-6), 0, 1)
    whole = alpha
    if room:
        bits = hanging_bits(alpha, HANGING[stuff], seed)
        whole = np.maximum(alpha, bits)
    color = np.clip(repaint(stuff, light, whole, seed), 0, 1)
    if room:
        # The hanging bits have no painting behind them, so they get their own rounding
        only = np.clip(bits - alpha, 0, 1)[..., None]
        rounding = relief(soft(bits, 3) * 22, 0.5)
        look = ramp(rounding, (0, (170, 24, 0)), (0.5, (255, 104, 4)), (1, (255, 226, 110))) if stuff == 'lava' else color * (0.55 + 0.9 * rounding[..., None])
        color = np.clip(color * (1 - only) + look * only, 0, 1)
    return Image.fromarray((np.dstack([color, whole]) * 255).astype('uint8'))


# One item in one stuff, at every rarity that can have it
def bake_stuff(item, stuff):
    source = make(item, stuff)
    for tier, look in TIERS.items():
        if HANGING.get(stuff) == 'drip':  # thin drips are all edge, and would take the color of the rarity
            look = dict(look, rim_power=look['rim_power'] * 0.3)
        picture = bake.dress_item(source, f'{item}{stuff}{tier}', look)
        picture.thumbnail((SIZE, SIZE), Image.LANCZOS)
        picture.save(OUT / f'{item}-{stuff}-{tier}.webp', quality=QUALITY, alpha_quality=ALPHA_QUALITY, method=6)


if __name__ == '__main__':
    OUT.mkdir(parents=True, exist_ok=True)
    only = [a.removeprefix('--only=') for a in sys.argv[1:] if a.startswith('--only=')] or STUFFS
    items = [a.lower() for a in sys.argv[1:] if not a.startswith('--')] or [p.stem for p in sorted(ART.glob('*.webp'))]
    with ProcessPoolExecutor(max_workers=6) as pool:
        for job in [pool.submit(bake_stuff, item, stuff) for item in items for stuff in only]:
            job.result()
    files = list(OUT.glob('*.webp'))
    print(f'{len(files)} pictures, {sum(f.stat().st_size for f in files) / 1048576:.1f} MB')
