# dddsite checkup

Procedure: `GitHub/claude/checkup.md`. Bench: `node claude/bench.mjs --runs 3 --out <file.json>` (headless Edge, local
server, every top-level page plus `birbcube/`, `dotburg/`, `cards/game.html`, `town/town.html` and the first FHR
episode; cache off, 1366x768, 3 loads per page, 3 s of idle frames after the last load). Reuse it unchanged so the
numbers compare.

## Baseline (2026-12-10, PC, headless Edge; no phone run)
| Number | Value |
|---|---|
| Tracked files / size | 330 files, 46.6 MB (after the 2026-12-10 cleanups and media pass: 304 files, 20.8 MB) |
| `.git` folder | 104 MB |
| Code lines (html, js, css; FHR episode pages apart) | 20,674 (+ 6,368 in 193 FHR pages) |
| Biggest code file | `dice.html`, 1,928 lines |
| Biggest file | `hiya_5.wav`, 14.8 MB (now `birbcube/index.html`, 2.1 MB; the WAV is a 1.3 MB MP3) |
| Pages benched | 36 |
| Bytes, all benched pages together | 21,543 KB |
| Heaviest page | `stepbystep_reviewed.html`, 7,250 KB, 35 requests (3,273 KB after the media pass, still the heaviest) |
| Page load, slowest median | `tierlist.html` 398 ms |
| Page load, worst single run | `bear.html` 3,968 ms (other two runs 130 ms; one-off) |
| Uncaught errors at load | 1 page (`cards/game.html`) |
| Failed requests | 13 (11 in `booster.html`, 2 missing favicons) |
| Idle frames avg / p99 / worst | 17.6 / 18.1-18.3 / 70.3 ms (`beards.html`); headless caps near 57 fps, so only the worst is telling |
| JS heap, highest | `birbcubemanual.html` 8.6 MB |
| Images stored 2x+ bigger than drawn | 89 across 11 pages |

## Open list (ranked)
1. FHR archive hotlinks 909 shown images (`src`, plus 909 full-size `href` links) from `fullhousereviewed.files.wordpress.com`. 50-image HEAD sample: shown avg 134 KB (about 120 MB in all), full-size avg 273 KB (about 250 MB). Owner chose to copy the shown ones into `fhr/img/` (session 3); full-size links stay hotlinked.
2. 15 top-level pages have no `<link rel="icon">`, so browsers ask for `/favicon.ico` and get a 404 (harmless). Headless Edge asks on some loads and not others. A `favicon.ico` in the repo root would fix every page at once.
3. `.git` is 104 MB for 47 MB of files (1,262 commits, large media rewritten over time). Only matters for cloning. Owner: leave it (no rewrite).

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
