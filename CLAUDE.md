# CLAUDE.md

The shared rules in `D:\My Documents\rpret\GitHub\CLAUDE.md` also apply when that folder is present; this file wins where they disagree.

## What this is
Static HTML pages based on a WordPress site (top-level pages plus `fhr/`, `cards/`, `names/`, `town/`, `images/`, `tools/`).

## Version
A hidden `<span class="ver">` at the end of `index.html`.

## Project rules
- WordPress-bound: no extra animations, no heavy assets or libraries.
- `dotburg/index.html`, `birbcube/index.html` and `housewives_journey.html` are written by other projects' build scripts: never edit them here.
- `booster.html` must stay smooth in Firefox without a graphics card (`claude/lessons.md`); update `claude/design-doc.html` when its mechanics change.

<!-- CORE RULES START -->
## Core rules
A short copy of the owner's shared rules, for a session that has only this repo. Where the full shared rules are loaded, they win over this block; this project's own rules win over both. Don't edit it here (master: `claude/core-rules.md` in the owner's root folder).
- **Start:** read the last rows of `claude/session-log.md`, plus `claude/decisions.md` and `claude/lessons.md` if they exist. Never re-propose something the decisions list as rejected.
- **Asking:** ask only what changes the result, as multiple choice with the recommended option first. If it is obvious or easy to change later, decide and say what you chose.
- **Scope:** change only what was asked. List other problems instead of fixing them; ideas go in `claude/ideas.md`. Never change a test just to make it pass.
- **Focus:** before starting something new while the current phase is unfinished, say so in one line and ask whether it waits. Push back on a bad or oversized plan before building, not after.
- **Proof:** find the cause before fixing. Look at screenshots of visual changes. Say which checks ran, what they gave, and what could not be checked.
- **Git:** commit and push only when asked, unless this project's rules say otherwise. Stage files by name; never `git add -A`, `git add .`, `git commit -a`, amend, `--no-verify` or `git stash`.
- **Style:** no emojis anywhere (icons are inline SVG). Plain language, and one plain comment per method or block. Don't sugarcoat problems.
- **Versions:** `claude/versioning.md`, `claude/changelog-format.md` and `claude/readme-format.md`.
- **Finish:** say in a few lines what changed, why, and which files. On "wrap up": add a row to `claude/session-log.md`, write down decisions and lessons, and list loose ends.
<!-- CORE RULES END -->
