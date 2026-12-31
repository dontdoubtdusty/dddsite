# dddsite checkup

Procedure: `GitHub/claude/checkup.md`. Bench: `node claude/bench.mjs --runs 3 --out <file.json>` (headless Edge, local
server, every top-level page plus `birbcube/`, `dotburg/`, `cards/game.html`, `town/town.html` and the first FHR
episode; cache off, 1366x768, 3 loads per page, 3 s of idle frames after the last load). Reuse it unchanged so the
numbers compare.

## Baseline (2026-12-30, 0.21.0 plus the home page collages then on this PC; headless Edge, no phone run; last run 2026-12-24, 0.14.0)
| Number | Value | Last run |
|---|---|---|
| Tracked files / size | 2,436 files, 85.6 MB | 2,252 files, 78.3 MB |
| `.git` folder | 207 MB | 182 MB |
| Code lines (html, js, css; FHR apart) | 19,380 (+ 6,368 in FHR) | 16,297 (+ 6,562) |
| Biggest code file | `dice.html`, 1,928 lines | 1,929 |
| Biggest file | `birbs.mp4`, 5.7 MB | same |
| Pages benched | 27 (`games.html`, `music.html` are new) | 25 |
| Bytes, all benched pages together | 15,491 KB | 12,292 KB |
| Heaviest page | `stepbystep_reviewed.html`, 3,273 KB, 35 requests | `birbcubemanual.html`, 2,310 KB |
| Page load, slowest median | `birbcubemanual.html` 2,409 ms (33 of its 46 requests go to other sites); next `dice.html` 840 ms | 720 ms, same page |
| Page load, worst single run | `birbcubemanual.html` 5,481 ms | 2,330 ms |
| Home page | 247 ms, worst 424 ms, 915 KB | not noted |
| Uncaught errors at load | 0 | 0 |
| Failed requests | 1 (`favicon.ico`, asked for by `birbcubemanual.html`) | 1 (same page) |
| Idle frames avg / p99 / worst | 16.7-16.8 / 16.8-16.9 / 33.3 ms (`stepbystep_reviewed.html`, once) | 16.7 / 16.9 / 27.1 ms |
| JS heap, highest | `birbcubemanual.html` 8.8 MB | 29.7 MB, same page |
| Images stored 2x+ bigger than drawn | 87 across 10 pages (30 in `stepbystep_reviewed.html`, 20 in `dice.html`) | 69 across 10 |

## Open list (ranked)
1. FHR archive hotlinks 909 shown images (`src`, plus 909 full-size `href` links) from `fullhousereviewed.files.wordpress.com`. 50-image HEAD sample: shown avg 134 KB (about 120 MB in all), full-size avg 273 KB (about 250 MB). Owner chose to copy the shown ones into `fhr/img/` (session 3); full-size links stay hotlinked.
2. 19 top-level pages have no `<link rel="icon">`, so browsers ask for `/favicon.ico` and get a 404 (harmless). Headless Edge asks on some loads and not others. A `favicon.ico` in the repo root would fix every page at once.
3. `.git` is 207 MB for 86 MB of files (it was 104 MB on 2026-12-10; the booster art is most of the growth). Only matters for cloning. Owner: leave it (no rewrite).
4. `birbcubemanual.html` is the slowest page, 2.4 s to load on 2026-12-30 (0.7 s before), because it waits for 33 files from other sites. Its memory is back to 8.8 MB, so the 29.7 MB of last time was a one-off.
5. `sbsrdrafts.json` is published but no page names it. Owner: keep it or take it down.

Not checked: copy-paste between pages (no tool for it here), behaviour after clicks (bench loads and idles only),
phone performance, external links beyond whether they loaded.

## Log
| Date | Version | Parts | Fixed | Worst finding |
|---|---|---|---|---|
| 2026-12-10 | 0.1.0 (marker uncommitted) | bloat, health, speed | nothing (no zero-risk items); bench added | `cards/game.html` throws at load, no starting hand |
| 2026-12-10 | 0.1.0 (marker uncommitted, no bump) | fixes | `cards/game.html` restored `initializeBoard()` (board slots and 7-card hand back, err 0); `booster.html` fetches only the 2 `names/*.txt` that exist (fail 0); icon link on `bear.html`, `space_transfer.html`; deleted `stepbystepreviewed/pics.txt`; owner answered items 4, 5, 7, 9, 12 (`claude/decisions.md`) | 25 pages without an icon link (favicon 404) |
| 2026-12-10 | 0.1.0 (marker uncommitted, no bump) | cleanup | removed 10 gag pages (`claude/decisions.md`) and `jazz-lounge-elevator-music.ogg` (1.8 MB); old item 5 (space music) gone with its page | none new |
| 2026-12-10 | 0.1.0 (marker uncommitted, no bump) | cleanup | removed `bookchart.html` (Dusty's Reading Flow Tool) with `bookopenicon.png` and `booktrophy.png`; the Firebase rules check (old item 6) is moot for the site. The Firebase project itself still exists | none new |
| 2026-12-10 | 0.1.0 (marker uncommitted, no bump) | cleanup | removed `instructionizer.html`, `donotresist.html` and `images/starport/` | none new |
| 2026-12-10 | 0.1.0 (marker uncommitted, no bump) | media | 29 SBSR images 1920 to 1536 wide, `fhr/fhrbanner.jpg` to 900 wide, both DDD logos to 128 px tall, `cardbackshr.png` (3.9 MB) to `cardbackshr.jpg` 454x680 (68 KB; `booster.html` points at it), `sunsetbg.jpg` to 1920 wide (2.8 MB to 251 KB), `hiya_5.wav` to `hiya_5.mp3` 128 kbps (14.8 MB to 1.3 MB; `the_eye.html`). Tracked files 24.7 MB lighter. Bench, 23 pages: all pages together 19,008 to 14,351 KB; SBSR 7,250 to 3,273 KB; fhrquotes 1,026 to 450 KB; err 0 everywhere, the 1 failed request (`birbcubemanual.html`, external) unchanged | none new |
| 2026-12-24 | 0.14.0 | bloat, health, speed | nothing zero-risk found | `birbcubemanual.html` memory 8.6 to 29.7 MB; `.git` 104 to 182 MB |
| 2026-12-30 | 0.21.0 | bloat, health, speed | nothing zero-risk found | `birbcubemanual.html` takes 2.4 s to load, waiting on other sites |
