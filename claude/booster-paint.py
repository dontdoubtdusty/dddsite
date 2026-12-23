# Paints booster card pictures with the Gemini API, from the prompts in claude/booster-art-prompts.md.
# Run from the repo root:  py claude/booster-paint.py Shield Crown "Cheese world"   (add --dry to only show what it would send)
# Add --crayon to redraw finished pictures as Shrek's crayon drawings (the Sketchbook cards), from the Crayon section.
# Needs Pillow, the key in GEMINI_API_KEY, and the movie frames in claude/movie-frames/ (never committed).
# Items go to claude/booster-art/ (then run booster-bake.py), places to images/booster/scenes/.
# Crayon versions go to claude/booster-art/crayon/ and images/booster/scenes/crayon/.
# Full-size originals stay in claude/movie-frames/raw/. Existing pictures are kept unless --again is given.
from concurrent.futures import ThreadPoolExecutor
import base64, io, json, os, re, sys, urllib.error, urllib.request
from pathlib import Path
from PIL import Image

MODEL = 'gemini-nano-banana-3'
FRAMES = Path('claude/movie-frames')
RAW = FRAMES / 'raw'
ITEM_REFS = [FRAMES / 'dwarfs.png', FRAMES / 'cornfield.png', Path('claude/booster-art-anchor.png')]
PLACE_REFS = [FRAMES / 'sunflowers.png', FRAMES / 'duloc-gate.png', FRAMES / 'cornfield.png']


# Reads the two style texts and the two tables from the prompt file
def read_prompts():
    text = Path('claude/booster-art-prompts.md').read_text(encoding='utf-8')
    text = text.split('\n## Crayon drawings\n')[0]
    items_part, places_part = text.split('\n## Places\n')
    jobs = {}
    for part, kind in ((items_part, 'item'), (places_part, 'place')):
        style = '\n'.join(line[2:] for line in part.splitlines() if line.startswith('> '))
        for name, file, line in re.findall(r'^\| (.+?) \| `(.+?)\.png` \| (.+) \|$', part, flags=re.M):
            jobs[name.lower()] = dict(name=name, file=file, kind=kind, prompt=f'{style} {line}')
    return jobs


# Turns a job into its crayon version: the finished picture is the only reference
def as_crayon(job):
    part = Path('claude/booster-art-prompts.md').read_text(encoding='utf-8').split('\n## Crayon drawings\n')[1]
    item_text, place_text = ('\n'.join(line[2:] for line in half.splitlines() if line.startswith('> ')) for half in part.split('\n### Places\n'))
    item = job['kind'] == 'item'
    source = (Path('claude/booster-art') if item else Path('images/booster/scenes')) / f'{job["file"]}.webp'
    return dict(job, prompt=f'{item_text if item else place_text} {job["name"]}.', refs=[source], folder=source.parent / 'crayon', raw=f'crayon-{job["file"]}')


# Shrinks a picture so the frames do not make every request huge
def as_part(path):
    picture = Image.open(path).convert('RGBA' if 'booster-art' in path.as_posix() else 'RGB')
    picture.thumbnail((1280, 1280))
    buffer = io.BytesIO()
    picture.save(buffer, 'PNG')
    return {'inlineData': {'mimeType': 'image/png', 'data': base64.b64encode(buffer.getvalue()).decode()}}


# Asks for one picture and returns it
def paint(job, key):
    refs = job.get('refs') or (ITEM_REFS if job['kind'] == 'item' else PLACE_REFS)
    image = {'aspectRatio': '1:1', 'imageSize': '1K'}
    if job['kind'] == 'item':
        image['background'] = 'TRANSPARENT'
    body = {'contents': [{'parts': [as_part(ref) for ref in refs] + [{'text': job['prompt']}]}],
            'generationConfig': {'imageConfig': image}}
    request = urllib.request.Request(
        f'https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:generateContent',
        json.dumps(body).encode(), {'Content-Type': 'application/json', 'x-goog-api-key': key})
    with urllib.request.urlopen(request, timeout=180) as response:
        answer = json.load(response)
    for part in answer.get('candidates', [{}])[0].get('content', {}).get('parts', []):
        if 'inlineData' in part and not part.get('thought'):
            return Image.open(io.BytesIO(base64.b64decode(part['inlineData']['data'])))
    raise ValueError(f'no picture in the answer: {json.dumps(answer)[:300]}')


# Trims an item to its visible part, or takes a place as it is, and saves it small
def finish(job, picture, target):
    if job['kind'] == 'item':
        picture = picture.convert('RGBA')
        alpha = picture.getchannel('A').point(lambda a: 0 if a < 16 else a)
        if alpha.getextrema()[0] > 0:
            raise ValueError('the background is not transparent')
        clean = Image.new('RGBA', picture.size)
        clean.paste(picture, (0, 0), alpha.point(lambda a: 255 if a else 0))
        clean.putalpha(alpha)
        picture = clean.crop(alpha.getbbox())
    else:
        picture = picture.convert('RGB')
    picture.thumbnail((512, 512), Image.LANCZOS)
    target.parent.mkdir(parents=True, exist_ok=True)
    picture.save(target, quality=85 if job['kind'] == 'item' else 80)


def main():
    names = [a for a in sys.argv[1:] if not a.startswith('--')]
    dry, again = '--dry' in sys.argv, '--again' in sys.argv
    jobs = read_prompts()
    unknown = [n for n in names if n.lower() not in jobs]
    if unknown or not names:
        sys.exit(f'Unknown: {unknown}. Known: {", ".join(j["name"] for j in jobs.values())}')
    key = os.environ.get('GEMINI_API_KEY')
    if not key and not dry:
        sys.exit('GEMINI_API_KEY is not set')
    RAW.mkdir(parents=True, exist_ok=True)
    chosen = [jobs[n.lower()] for n in names]
    if '--crayon' in sys.argv:
        chosen = [as_crayon(job) for job in chosen]

    # Makes one picture and says how it went
    def work(job):
        folder = job.get('folder') or Path('claude/booster-art' if job['kind'] == 'item' else 'images/booster/scenes')
        target = folder / f'{job["file"]}.webp'
        if target.exists() and not again:
            print(f'{job["name"]}: already there, skipped')
        elif dry:
            print(f'{job["name"]} ({job["kind"]}) -> {target}\n  {job["prompt"][-160:]}')
        else:
            try:
                picture = paint(job, key)
                picture.save(RAW / f'{job.get("raw", job["file"])}.png')
                finish(job, picture, target)
                print(f'{job["name"]}: done')
            except urllib.error.HTTPError as error:
                print(f'{job["name"]}: FAILED {error.code} {error.read()[:300]}')
            except (ValueError, OSError) as error:
                print(f'{job["name"]}: FAILED {error}')

    # Four at a time, so a full set does not take half an hour
    with ThreadPoolExecutor(4) as pool:
        list(pool.map(work, chosen))


main()
