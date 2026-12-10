# dddsite: work through the 2026-12-10 checkup list

Written 2026-12-10. Source: `claude/checkup.md` (Open list, items 1-12). Owner: "Do them all, in order, broken into
whatever number of sessions you think would be most efficient for tokens."

Two sessions, split by the tools they need, plus a short third only if the owner says yes to copying the FHR images.
Session 1 is small code edits and the owner's questions; session 2 is media work, which needs a converter and
before/after bench runs and screenshots. Each session: read this file and `claude/checkup.md` only, not the whole site.

Before touching git in either session: the working tree already holds another session's uncommitted work
(`dotburg/index.html` wiki rebuild, `index.html` version span 0.1.0). Never stage those unless the owner says so;
stage this work by name.

Session 1 DONE 2026-12-10 (log row "fixes" in `claude/checkup.md`). Owner answers are in `claude/decisions.md`:
MP3 yes, OGG re-encode + `preload="none"`, copy the FHR shown images (session 3 runs), keep `sbsrdrafts.json`,
leave `.git`. Item numbers below are the old ones; `claude/checkup.md` was renumbered (old 3, 4, 5, 6, 7 are now 1-5).
Later on 2026-12-10 the owner removed 10 gag pages, `space_transfer.html` and its OGG among them: skip item 5 below.
`bookchart.html` was removed too, so the Firebase rules check is no longer open.

## Session 1 (done): fixes and decisions (items 1, 2, 11, 9, 10, plus questions for 4, 5, 7, 8, 12)
1. **Item 1, `cards/game.html`.** `DOMContentLoaded` calls `initializeBoard()`, which is defined nowhere; the throw
   stops the 7-card starting hand. Read the page's board code (around lines 465-800) to find what the board setup
   should be. Check `git log -p -- cards/game.html` first: the function may have been renamed or lost in an edit.
   Fix with the smallest change (restore or rename the call). Proof: run `node claude/bench.mjs --runs 1` and confirm
   `cards/game.html` shows err 0; screenshot before and after showing the hand.
2. **Item 2, `booster.html` line ~1070.** The `files` list asks for 14 `names/*.txt`; only `comparisons`,
   `descriptions`, `prefixes` exist and the other 11 were never in git. Trim the list to the three that exist.
   No visible change (the defaults were always used). Proof: bench shows fail 0 for `booster.html`.
3. **Item 11, favicons.** `bear.html` and `space_transfer.html` request `/favicon.ico` (404). Add a
   `<link rel="icon">` to an icon the site already has (e.g. `images/dddlogo.png`, as other pages do: check which).
4. **Item 9.** Delete `stepbystepreviewed/pics.txt` (2 bytes, nothing reads it). Ask about `sbsrdrafts.json`.
5. **Item 10.** Already closed as intended; just remove it from the Open list.
6. **One question round** (clickable, max 4, recommended first) so session 2 can run without stopping:
   - Item 4, `hiya_5.wav` (14.8 MB): convert to MP3 ~128 kbps (Recommended) / keep WAV.
   - Item 5, `space_transfer.html` music (1.8 MB OGG, autoplays): re-encode smaller and add `preload="none"` so it
     loads only when played (Recommended) / re-encode only / leave.
   - Item 7, FHR hotlinked images (~1,800 from `fullhousereviewed.files.wordpress.com`): leave as is (Recommended,
     site is WordPress-bound and heavy assets are against its rules) / copy them into `fhr/img/` (then session 3).
     Before asking, measure the total: HEAD-request a sample of 50 and extrapolate, so the owner sees the MB cost.
   - Item 9, `sbsrdrafts.json`: keep (Recommended) / delete.
   - Item 12, `.git` at 104 MB: leave it (Recommended; shrinking needs a history rewrite and force-push, which breaks
     every other clone) / rewrite. Never rewrite without an explicit yes.
   Record each answer in `claude/decisions.md` (create it) with the owner's words.
7. **Item 8, Firebase.** Nothing to change in code. Write the owner a 3-step check for the Firebase console
   (project `dusty-s-reading-flow`, Firestore > Rules: confirm writes require `request.auth != null` and are limited
   to the user's own documents). Owner does it; note the result in `claude/checkup.md`.
8. Update `claude/checkup.md`: remove fixed items, log row "fixes" with what was done. Bump the version span only
   if the owner's version rules call for it (`GitHub/claude/versioning.md`), and the 0.1.0 span is still uncommitted.

Session 2 DONE 2026-12-10 (log row "media" in `claude/checkup.md`); not committed, owner listens to `hiya_5.mp3` first.
`claude/checkup.md` Open list renumbered again: the FHR images are now item 1. Only session 3 is left.

## Session 2 (done): page weight (items 3, 4, 5, 6)
Tools: no ffmpeg, ImageMagick or Python on this PC.
- Images: Windows PowerShell 5.1 `System.Drawing` (resize with HighQualityBicubic, save JPEG at quality 82 with an
  `EncoderParameters` quality setting; PNG logos resized and saved as PNG). Write the script to the scratchpad, not
  the repo.
- Audio: Blender 5.3 has ffmpeg built in. Run it headless (`blender -b --python-expr ...`): add the sound to the
  sequencer and call `bpy.ops.sound.mixdown(filepath=..., container='MP3', codec='MP3', bitrate=128)`. If that
  fails, ask the owner to install ffmpeg (`winget install Gyan.FFmpeg`); do not install it without asking.

Steps:
1. Bench before: `node claude/bench.mjs --runs 3 --out <scratchpad>/before.json`.
2. **Item 3**: `stepbystepreviewed/*.jpg` at 1920x1080 drawn 768x432: resize to 1536 wide (2x for sharp phones and
   high-DPI screens), same file names so `sbsrposts.json` needs no change.
3. **Item 6**: `fhr/fhrbanner.jpg` to 900 wide; `_DDD_LOGO_white.png` and `images/dddlogo.png` to 128 px tall (2x the
   biggest drawn size; check every page that uses each first with grep); `cardbackshr.png` (3.9 MB): check how big it
   is drawn in `booster.html`, then resize, and save as JPG only if it has no transparency (else stays PNG, smaller);
   `sunsetbg.jpg` (2.9 MB) to match the other `colorcalendar.html` backgrounds (~600 KB).
4. **Item 4**: `hiya_5.wav` to `hiya_5.mp3` (if the owner said yes), change the one line in `the_eye.html` (~287),
   `git rm` the WAV. Owner listens before commit.
5. ~~Item 5~~: dropped, `space_transfer.html` was removed.
6. Bench after, same command. Put before and after for each changed page in the summary (KB, load median and worst).
   Screenshots before and after of `stepbystep_reviewed.html`, `fhrquotes.html`, `index.html`, `booster.html`,
   `colorcalendar.html`: look at them for blur, then show the owner.
7. Update `claude/checkup.md` (Baseline numbers that changed, remove fixed items, log row).
8. Commit only when the owner asks; stage by name. Large binary changes: tell the owner the push size.

## Session 3: copy the FHR shown images (owner said yes, 2026-12-10)
Script under `tools/` (like `fhr-build-index.js`) that downloads each of the 909 shown images (`src`, as WordPress serves
them with their `?w=` size) once to `fhr/img/`, rewrites only the `src` in the 193 episode pages (the full-size `href`
links stay on WordPress, owner's choice), and reports total size (sample says about 120 MB: tell the owner the push size). Bench and spot-check five episodes after.

Delete this file when the list is done.
