# Booster pack: next steps

Written 2026-12-22, at the end of the session that built version 0.7.0. Delete this file when everything is done.
The owner's decisions and words are in `claude/decisions.md` (the lines about booster cards); read those first.

## Where it stands
Version 0.7.0 is committed and pushed with 35 items. Left: the 12 new items below, waiting for Gemini credits. They become the next minor version (0.8.0 to 0.10.0 went to sounds, outlines and stats),
with their own changelog entry.

- `booster.html`: the page. Word lists and `items` are in `data`; `itemName` keeps names to 34 letters.
- `names/comparisons.txt` (481 jokes) and `names/descriptions.txt` (37 openers): the flavor text.
- `claude/booster-paint.py`: paints with Gemini. `--crayon` redraws a finished picture as Shrek's drawing.
- `claude/booster-bake.py`: makes every rarity version from the paintings (about 40 seconds).
- `claude/booster-gallery.py`: rebuilds `claude/booster-gallery.html`, which shows any item in every version. Run it after each change.

## 1. Paint the 12 new items (approved by the owner, about $0.80 plus redos)
Owner: "yes I do want you to paint those 12". One painting and one crayon drawing each. Short names, because the item is part of
every card name; the picture shows the full idea.

| Name | What the picture shows |
|---|---|
| Candle | a lumpy candle made of earwax, as in the first movie |
| Waffles | a stack of waffles |
| Parfait | a layered parfait in a glass |
| Gumdrop | one of Gingy's gumdrop buttons |
| Poster | a wanted poster for an ogre, a drawing on it but no words |
| Carriage | the onion carriage from the second movie |
| Apple | a poison apple |
| Beans | a small pouch of magic beans |
| Egg | a golden egg |
| Lute | a plain wooden lute |
| Balloon | a toad blown up as a balloon, on a string |
| Kebab | weedrat on a stick, roasted |

**Blocked 2026-12-22: all 12 calls came back 402, "Your prepayment credits are depleted". The owner adds credits at
https://aistudio.google.com/projects, then carry on from step 2. Nothing was painted or charged.**

1. Done: the 12 lines are in the Items table in `claude/booster-art-prompts.md` (not tried yet).
2. `py claude/booster-paint.py Candle Waffles Parfait Gumdrop Poster Carriage Apple Beans Egg Lute Balloon Kebab`, then look at
   every picture. Redo the bad ones with `--again`.
3. The same command with `--crayon`, and look again. The crayon version is drawn from the painting, so paint first.
4. Add the names to `items` and a fitting stat for each to `itemStats` in `booster.html`, bake, rebuild the gallery.
5. Done: names read well with all 12 (checked in code). `itemName` no longer says an item twice ("Waffles of the Last Waffle").

The key is in the owner's Windows user settings, and a session may not see it. Pass it on for the one command without printing it:
`$env:GEMINI_API_KEY = [Environment]::GetEnvironmentVariable('GEMINI_API_KEY','User')`

## 2. Give about half of the bland jokes a Shrek twist: done 2026-12-22
81 plain lines rewritten; 481 lines, no repeats, new ones at most 30 letters.

## 3. Check: done for the 35 items, repeat after the 12 new ones are in
In Firefox with `layers.acceleration.disabled` on (`claude/lessons.md` says why): a full pack on desktop and at 390 px wide, all versions of
the new items in the gallery, no missing pictures, names on one or two lines, jokes on two lines, the coin row in one line, and frame
times while hovering. Measured 2026-12-22, in frames per second: Common 47, Legendary 32, foil plus alternate art 24.
Every joke fits two lines on both card kinds. About 1 name in 3,000 still takes three (wide pairs such as "Thunderous Gumdrop").
The scripts are temporary, in `C:/Users/rpret/AppData/Local/Temp/claude/s/413615013707/scratchpad`: `run-real.mjs` (pack, frame times; run
it alone), `run-gallery.mjs`, `lines2.mjs <folder> <width> <port>` (line counts), `names.mjs`. Run with `node <script> <that folder>`
from the repo root. Rebuild them if they are gone.

## Settled
All questions for the owner are answered (`claude/decisions.md`). The wooden sign for Full Art cards is saved in `claude/ideas.md`.
