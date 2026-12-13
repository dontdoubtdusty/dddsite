# dddsite decisions

Settled questions. Do not re-propose anything listed here as rejected.

- 2026-12-10: `hiya_5.wav` (14.8 MB, `the_eye.html`) becomes a ~128 kbps MP3. Owner: "Convert to MP3 (Recommended)". Why: same sound at under 1 MB; owner listens before commit.
- 2026-12-10: `space_transfer.html` music (1.8 MB OGG) gets re-encoded smaller (~96 kbps) and `preload="none"`. Owner: "Smaller + load on play (Recommended)". Why: the page was 1.8 MB of music for one HTML file. Superseded the same day: the page and its OGG were removed (gag-page cleanup below).
- 2026-12-10: FHR archive images: copy the 909 shown images (`src`, about 120 MB measured from a 50-image sample) into `fhr/img/`; the full-size `href` links (about 250 MB more) stay on WordPress. Owner: "Copy the shown ones". Why: the archive keeps its pictures if fullhousereviewed.wordpress.com goes; full-size copies rejected for weight.
- 2026-12-10: Keep `sbsrdrafts.json`. Owner: "Keep both as is (Recommended)". Why: may be drafts kept on purpose; 8 KB.
- 2026-12-10: Leave `.git` history alone (104 MB); no rewrite or force-push. Owner: "Keep both as is (Recommended)". Why: a rewrite breaks every other clone; size only matters when cloning.
- 2026-12-10: `draftsets.js` and `draftsets.json` both stay: `tools/mtgadvent-build.js` writes both on purpose (the .js lets the page work when opened as a file).
- 2026-12-10: Gag-page cleanup. Removed `beards.html` (owner: "Remove beards.html it was a quick gag"), then from a pass over the quick gag pages the owner picked `bear.html`, `hypnotic_with_bg.html`, `usps_mockery.html`, `yawn_pumpkin.html`, `mybibles.html`, `tierlist.html`, `space_transfer.html` (with `jazz-lounge-elevator-music.ogg`), `notepad-recreation.html`, `mtg-random-card.html`. Kept, offered but not picked: `recipes.html`, `cinco-de-mayo-nachos.html`, `the_eye.html`. Not offered (more than a gag): `donotresist.html`. Why: clean up the site. Do not re-propose removing the kept ones.
- 2026-12-10: Removed `bookchart.html` (Dusty's Reading Flow Tool) and its two icons. Owner: "Dusty's reading flow can be removed too". The Firebase project `dusty-s-reading-flow` was not touched.
- 2026-12-13: `pause.html` (Reddit redirect page, Drowse-style morning scene) keeps its animations (drifting clouds, steam, grain) as an exception to the no-extra-animations rule. Owner: "you can keep the animations for this one case". Why: it is a personal page reached only by LeechBlock redirect, not linked from the site; the exception covers this page only.
- 2026-12-10: Removed `instructionizer.html` and `donotresist.html` (with `images/starport/`, used only by it). Owner: "Inteuctionizwr and don't resist can go as well". README section for the Instructionizer removed with it.
