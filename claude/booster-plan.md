# Booster pack: round after 0.11.0

Written 2026-12-22. The 12 new items are done and pushed as 0.11.0. Delete this file when everything below is done.
Read the booster lines in `claude/decisions.md` and `claude/lessons.md` first.

The owner's words, 2026-12-22:
> I don't like the poster. Looks too AI. Also, the shine seems to sometimes show the visible diagonal seam going from top left to bottom right.
> I want to find a way to incorporate some of the flavor texts into the items. Maybe rare or better, because things like "looks like ice" would be nice if it actually had some sort of icy texture.

Asked and answered: the wrapping "Magic mirror foil - Drawn by Shrek" label stays as it is ("nah").

## 1. The shine seam
Reproduce it first, in Firefox, and find the cause before changing anything. Not looked into yet. Places to start in `booster.html`:
the rainbow foil's `repeating-linear-gradient(115deg, ...)`, `.foil-glare` and its `::before`, and the 135deg card borders.
Check every foil and rarity while the pointer moves, then show before and after pictures of the same spot.

## 2. A new Poster
What the owner sees as "too AI": ask if unsure, but likely the slick, detailed fantasy ogre portrait on a tidy scroll. Aim for a plain, crude,
funny drawing, as a villager would make it. Gemini refused an ogre with trumpet-shaped ears (PROHIBITED_CONTENT), so do not describe Shrek's face.
The prompt line is in `claude/booster-art-prompts.md`. Paint with `py claude/booster-paint.py Poster --again`, then the same with `--crayon`,
bake, rebuild the gallery, and show the owner. About $0.04 per picture; the owner approved redos for the 12 items.
The key: `$env:GEMINI_API_KEY = [Environment]::GetEnvironmentVariable('GEMINI_API_KEY','User')`, never printed.

## 3. Flavor text that shows on the item (Rare and better)
The owner wants to find a way, so this is a design question first: propose, show a few samples on real cards, let the owner pick, then build.
- Today the joke is picked at random from `names/comparisons.txt` (481 lines) after an opener from `names/descriptions.txt`; nothing ties it to the picture.
- Only some jokes name something visible (ice, lava, gold, cheese, slime, mud); sort out how many before planning.
- Openers matter too: "Smells like ice" should not look icy.
- Limits: no live blur or blend modes, must run without a graphics card, so textures are baked pictures. 47 items times several textures times
  three rarities is a lot of files: give the count and size with the proposal.
- `claude/lessons.md`: code-made art once looked "like a photoshop filter" to the owner. Compare a baked texture with a painted one in the samples.
- Ask with a price before any paid painting for this step.

## Checks
Firefox with `layers.acceleration.disabled` on: a full pack on desktop and at 390 px, the gallery, no missing pictures, and frame times
against the current version measured in the same run. On 2026-12-22 old and new items both ran at 20 to 36 frames per second.
Working scripts, while they last: `C:/Users/rpret/AppData/Local/Temp/claude/s/540556255427/scratchpad`: `run-real.mjs`, `run-gallery.mjs`,
`ab.mjs`, `lines2.mjs <folder> <width> <port>`, `names.mjs`. Run `node <script> <that folder>` from the repo root; frame times run alone.
Delete the `ffprof*` folders they leave behind.
