// Loads a Birb Engine game into its page and runs it: downloads the files, calls one frame per screen refresh, keeps the
// picture as sharp as the screen, and holds the saves. The game's index.html needs <canvas id="canvas"> and can have
// #loading (hidden when the game starts), #bar (its width follows the download), #crash with #crash-text inside, and
// #busy with a button #busy-play inside: shown when the game is already open in another tab. Two more optional boxes:
// #forgets (a link #forgets-open, a button #forgets-play): shown before the game where Safari would forget the save.
// #code (a text box #code-text, buttons #code-copy, #code-use, #code-close, a line #code-says): the save code.
// Put data-big-pixels on the canvas for a game with small letters: on a screen with very small pixels (a phone, a 4K
// screen) it then draws fewer, bigger ones instead of a picture too small to read.
import { dotnet } from './_framework/dotnet.js';

const byId = id => document.getElementById(id);
const canvas = byId('canvas');
let host = null, stopped = false, leaving = false, finger = false, coded = '';
// Fires before the browser cuts off running downloads
window.addEventListener('beforeunload', () => { leaving = true; });

// Shows what went wrong instead of a frozen picture. The game stops; the last save is kept.
function crash(error) {
    // A download cut off because the player closes or reloads the page is not a crash
    if (stopped || leaving && error && (error.name === 'AbortError' || error.name === 'TypeError')) return;
    stopped = true;
    console.error(error);
    let state = '';
    try { state = host ? host.State() : ''; } catch { }
    if (byId('loading')) byId('loading').hidden = true;
    if (!byId('crash')) return;
    byId('crash-text').textContent = `${error && error.message || error}\n\n${state}`.trim();
    byId('crash').hidden = false;
}

// The canvas's size in the screen's real pixels, so nothing is blurred on a scaled display. With data-big-pixels one game
// pixel covers a whole number of real ones: 1 up to 150%, 2 around 200%, 3 on most phones.
function size() {
    const real = window.devicePixelRatio || 1, big = 'bigPixels' in canvas.dataset ? Math.max(1, Math.round(real - 0.1)) : 1;
    const box = canvas.getBoundingClientRect(), scale = real / big;
    return [Math.max(1, Math.round(box.width * scale)), Math.max(1, Math.round(box.height * scale))];
}

// The browser's storage, called from WebSaves.cs. A browser that blocks it throws on every touch.
const storage = {
    names: prefix => { try { return Object.keys(localStorage).filter(k => k.startsWith(prefix)).map(k => k.slice(prefix.length)).join('\n'); } catch { return ''; } },
    get: key => { try { return localStorage.getItem(key) ?? ''; } catch { return ''; } },
    // Tries it once, so the game knows before the first save
    works: () => { try { localStorage.setItem('birb-engine/try', '1'); localStorage.removeItem('birb-engine/try'); return true; } catch { return false; } },
    put: (key, text) => { try { localStorage.setItem(key, text); return true; } catch { return false; } },
    drop: key => { try { localStorage.removeItem(key); } catch { } },
};

// Full screen, called from AppWindow.cs. A refusal (no click just before, or the site forbids it) changes nothing. An
// iPhone has no full screen for a page at all, so there the call itself is missing.
const screenMode = {
    canFullscreen: () => !!document.documentElement.requestFullscreen && document.fullscreenEnabled !== false,
    isFullscreen: () => !!document.fullscreenElement,
    setFullscreen: on => { if (screenMode.canFullscreen()) (on ? document.documentElement.requestFullscreen() : document.exitFullscreen())?.catch(e => console.warn('full screen: ' + e.message)); },
};

// Whether this browser drops the save when it closes. Safari does that to a game inside another site's page, as on
// itch.io, while every call to save still succeeds. Every browser on an iPhone or iPad is Safari inside, and an iPad calls
// itself a Mac, so this goes by the browser's maker and not by its name.
function forgets() {
    if (window.top === window || !/^Apple/.test(navigator.vendor)) return false;
    try { return !window.top.location.href; } catch { return true; }    // another site's page may not be read
}

// Where the save would be forgotten: offers the game in a tab of its own, where Safari does keep it, before anything loads.
function warned() {
    return new Promise(start => {
        if (!byId('forgets') || !forgets()) return start();
        byId('forgets-open').href = location.href;
        byId('forgets').hidden = false;
        byId('forgets-play').onclick = () => { byId('forgets').hidden = true; start(); };
    });
}

// The save as a line of text to copy, and a place to paste one back (WebHost.ShowSaveCode).
function showCode(code) {
    const text = byId('code-text'), says = byId('code-says');
    let sure = false;
    coded = text.value = code;
    says.textContent = '';
    byId('code').hidden = false;
    text.onfocus = () => text.select();
    text.oninput = () => { sure = false; says.textContent = ''; };
    byId('code-close').onclick = closeCode;
    byId('code-copy').onclick = async () => {
        text.value = coded;
        text.select();
        // The new way is often forbidden inside another site's page; the old one still works there
        let done = false;
        try { await navigator.clipboard.writeText(coded); done = true; } catch { done = document.execCommand('copy'); }
        says.textContent = done ? 'Copied. Paste it somewhere safe.' : 'Copy the marked text yourself: the browser would not.';
    };
    byId('code-use').onclick = () => {
        if (text.value.trim() === coded) { says.textContent = 'That is the code you have now. Paste another one over it.'; return; }
        // Asks once more, because it replaces what is there
        if (!sure) { sure = true; says.textContent = 'This replaces your progress here. Press it again to go on.'; return; }
        sure = false;
        let wrong;
        try { wrong = host.UseCode(text.value); } catch (e) { crash(e); return; }
        if (wrong) says.textContent = wrong; else closeCode();
    };
}
function closeCode() { byId('code').hidden = true; canvas.focus(); }

// Keys typed in the save code box must not reach the game, which listens to the whole page and swallows them.
// This runs before the game's own listeners because it is added first.
for (const kind of ['keydown', 'keyup', 'keypress']) window.addEventListener(kind, e => {
    if (!byId('code') || byId('code').hidden) return;
    e.stopImmediatePropagation();
    if (kind === 'keydown' && e.key === 'Escape') closeCode();
}, true);

// Two tabs of one game would overwrite each other's save, so only one plays: this waits for the turn. The other tab shows
// #busy and starts by itself once the first one closes; its button takes over at once. The lock goes by the page's title,
// because every game on itch.io shares one site. Without #busy or without locks in the browser there is no protection.
function myTurn() {
    return new Promise(start => {
        if (!navigator.locks || !byId('busy')) return start();
        const name = 'birb-engine/' + document.title;
        let playing = false;
        const play = () => { playing = true; byId('busy').hidden = true; start(); return new Promise(() => { }); };    // held until the page goes
        // Another tab took over: stop without saving, and load again to wait here
        const lost = () => { if (playing) { stopped = true; location.reload(); } };
        navigator.locks.request(name, { ifAvailable: true }, lock => {
            if (lock) return play();
            const queue = new AbortController();
            byId('busy').hidden = false;
            byId('busy-play').onclick = () => { queue.abort(); navigator.locks.request(name, { steal: true }, play).catch(lost); };
            navigator.locks.request(name, { signal: queue.signal }, play).catch(lost);
        }).catch(() => playing ? lost() : start());    // refused before it began (a locked-down frame): play unprotected
    });
}

// Downloads the files the game can start without, one at a time so they never slow the game down.
async function downloadLater() {
    let names = [];
    try { names = await (await fetch(new URL('later.json', import.meta.url))).json(); } catch (e) { console.warn(`later.json: ${e.message}`); }
    for (const name of names) {
        try {
            const answer = await fetch(new URL('later/' + name.split('/').map(encodeURIComponent).join('/'), import.meta.url));
            if (answer.ok) host.AddFile(name, new Uint8Array(await answer.arrayBuffer()));
            else console.warn(`${name}: ${answer.status}`);
        } catch (e) { console.warn(`${name}: ${e.message}`); }
    }
}

function frame() {
    if (stopped) return;
    const [wide, high] = size();
    // On a scaled screen the window code sets the canvas back to its unscaled size, which crops the picture and moves the mouse
    if (canvas.width !== wide) canvas.width = wide;
    if (canvas.height !== high) canvas.height = high;
    try { host.Frame(wide, high, wide / canvas.getBoundingClientRect().width, finger); } catch (e) { crash(e); return; }
    requestAnimationFrame(frame);
}

try {
    await warned();
    await myTurn();
    const { getAssemblyExports, setModuleImports, runMain, Module } = await dotnet
        .withModuleConfig({
            canvas,
            onDownloadResourceProgress: (done, all) => { if (byId('bar') && all) byId('bar').style.width = `${100 * done / all}%`; },
        })
        .create();
    Module.canvas = canvas;
    setModuleImports('birb-engine', { ...storage, ...screenMode, forgets, showCode, openPage: address => { window.open(address, '_blank', 'noopener'); } });
    host = (await getAssemblyExports('BirbEngine')).BirbEngine.WebHost;
    host.Resize(...size());
    await runMain();

    canvas.addEventListener('contextmenu', e => e.preventDefault());
    canvas.addEventListener('pointerdown', () => canvas.focus());
    // The game looks different under a finger (WebHost.Finger), and raylib gives its place in other units than the mouse's
    for (const kind of ['pointerdown', 'pointermove']) canvas.addEventListener(kind, e => { finger = e.pointerType === 'touch'; }, true);
    const hidden = () => { if (!stopped) try { host.Hidden(); } catch (e) { crash(e); } };
    document.addEventListener('visibilitychange', () => { if (document.hidden) hidden(); });
    window.addEventListener('pagehide', hidden);

    if (byId('loading')) byId('loading').hidden = true;
    canvas.focus();
    // For check scripts, and for the page's own buttons (WebGame.Command)
    window.birbEngine = { state: () => host.State(), send: word => { try { host.Command(word); } catch (e) { crash(e); } } };
    requestAnimationFrame(frame);
    downloadLater();
} catch (e) { crash(e); }
