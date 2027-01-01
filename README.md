# dddsite

My personal projects site, live at [dontdoubtdusty.com](https://dontdoubtdusty.com) (GitHub Pages). It's a flat set of static HTML pages with no build step. `index.html` is the landing page and links to the 8-Ball, the Book of Carp and the Housewives Journey. Everything else is reachable by URL.

## Pages

**Main**
- `index.html`: landing page.
- `8ball.html`: Magic 8-Ball that draws its answers from `thebookofcarp.txt` (design notes in `8ball-design-doc.md`).
- `thebookofcarp.html` and `quotes.html`: the Book of Carp intro and its sayings.
- `birbcubemanual.html`: Birb Cube assembly manual.

**Games and tools**
- `dice.html`: Shrek Dice.
- `booster.html` (with `names/`): booster pack generator.
- `mtgadvent.html` (with `mtgadvent.js` and `draftsets.json`): MTG draft advent calendar: an Advent wreath with one draft per Advent Sunday plus one on Christmas Day, built from sets legal in Standard that December. Refresh it each year with `node tools/mtgadvent-build.js <year>`; it pulls the set list, icons and art from Scryfall and keeps hand-written blurbs and draft titles. To preview a day before it is live, open `mtgadvent.html?date=2026-12-07`: a test banner appears with day and week buttons; add `&placeholders` (or use `?placeholders` alone for today) to swap the real sets for invented ones, so you can check the page without spoilers, and test mode stores its opened doors separately from real visitors.
- `games/dotburg/wiki/`: the Dotburg wiki (unlisted, share the link). Written by `Build Dotburg.bat` in dotburg-app; do not edit it here.
- `games/dotburg/play/`: Dotburg, playable in the browser, linked from `games.html`. Written by `Build Dotburg Web.bat` in dotburg-app; do not edit it here.
- `card_game.html` and `cards/`: Eras of Conflict card game.
- `shoracle.html`: Shrek tarot reader.

**Archives**
- `fhrquotes.html` and `fhr/`: Full House Revisited recaps. After adding reviews, run `node tools/fhr-build-index.js` to refresh `fhr/index.json`. After changing Tailwind classes in the page, rebuild `fhr/fhrquotes.css` (command in `tools/fhr-tailwind.config.js`).
- `stepbystep_reviewed.html`, `sbsrposts.json` and `stepbystepreviewed/`: Step By Step Reviewed.

**Calendars and misc**
- `colorcalendar.html`: 365 Days of New Year's Colors.
- `birbs.html` and `birbs.mp4`: five Birb Cube birds in sunglasses, dancing to disco (unlisted, share the link).
- `housewives_journey.html`: read-only copy of the owner's Real Housewives watch checklist. Written by `Publish to website.bat` in Home Projects\housewives-journey; do not edit it here. New ticks don't change the site version.
- `cinco-de-mayo-nachos.html`, `recipes.html`.
- `the_eye.html`, `town/town.html`.
