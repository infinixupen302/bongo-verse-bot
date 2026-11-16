<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no, viewport-fit=cover">
<meta name="referrer" content="no-referrer">
<meta name="theme-color" content="#07070B">
<title id="page-title">Channel Not Found</title>

<script>document.documentElement.classList.add('js-anim');</script>

<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800;900&family=DM+Mono:wght@400;500&family=Sora:wght@700;800&family=Rubik:wght@500;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.1/css/all.min.css"/>
<link rel="stylesheet" href="https://sterniterslive.com/css/player.css">

<script src="https://cdn.dashjs.org/latest/dash.all.min.js"></script>
<script src="https://content.jwplatform.com/libraries/IDzF9Zmk.js"></script>
<script>
  if (window.jwplayer) jwplayer.key = 'Khpp2dHxlBJHC8MCmLnBuV2jK/DwDnJMniwF6EO9HC/riJ712ZmbHg==';
</script>

<style>
:root {
  --red:        #FF1E3C;
  --red-hi:     #FF4D66;
  --red-lo:     #C70021;
  --red-glow:   rgba(255,30,60,0.42);
  --red-soft:   rgba(255,30,60,0.10);
  --red-mid:    rgba(255,30,60,0.28);
  --ember:      #FF7A3C;

  --bg:         #07070B;
  --surface:    #12121B;
  --surface-2:  #171722;
  --surface-3:  #1E1E2B;

  --border:     rgba(255,255,255,0.07);
  --border-2:   rgba(255,255,255,0.12);
  --border-3:   rgba(255,255,255,0.18);

  --text:       #FFFFFF;
  --text-2:     #A8A8B8;
  --text-3:     #6E6E80;
  --text-4:     #4A4A5A;

  --live-dot:   #FF2442;
  --ok:         #22C55E;

  --r-card:  22px;
  --r-md:    14px;
  --r-sm:    10px;

  --sh-card:    0 1px 0 rgba(255,255,255,0.03) inset, 0 20px 48px rgba(0,0,0,0.55), 0 2px 8px rgba(0,0,0,0.4);
  --sh-glow:    0 10px 30px rgba(255,30,60,0.35);

  --ease-pop:   cubic-bezier(.34,1.56,.64,1);
  --ease-sm:    cubic-bezier(.4,0,.2,1);
}
*, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }
html, body { height: 100%; }
body {
  font-family: 'Inter', system-ui, -apple-system, sans-serif;
  background:
    radial-gradient(1100px 600px at 12% -8%,  rgba(255,30,60,0.10) 0%, transparent 55%),
    radial-gradient(900px 500px at 100% 0%,   rgba(80,40,255,0.06) 0%, transparent 55%),
    radial-gradient(1000px 700px at 50% 110%, rgba(255,30,60,0.06) 0%, transparent 60%),
    var(--bg);
  color: var(--text);
  -webkit-font-smoothing: antialiased;
  -moz-osx-font-smoothing: grayscale;
  min-height: 100vh;
  overflow-x: hidden;
}
a { text-decoration: none; color: inherit; }
button { font-family: inherit; cursor: pointer; border: none; background: none; color: inherit; }
img { display: block; max-width: 100%; }

::-webkit-scrollbar { width: 8px; height: 8px; }
::-webkit-scrollbar-track { background: transparent; }
::-webkit-scrollbar-thumb { background: rgba(255,255,255,0.10); border-radius: 99px; }
::-webkit-scrollbar-thumb:hover { background: rgba(255,255,255,0.18); }

/* ═══════════ AMBIENT BACKDROP ═══════════ */
#ambient {
  position: fixed; inset: 0; z-index: 0; pointer-events: none;
}
.aurora {
  position: fixed; border-radius: 50%; filter: blur(90px);
  pointer-events: none; z-index: 0; opacity: 0.55;
  will-change: transform;
}
.aurora-a {
  width: 52vw; height: 52vw; left: -14vw; top: -18vw;
  background: radial-gradient(circle at 40% 40%, rgba(255,30,60,0.30), transparent 65%);
  animation: drift-a 26s ease-in-out infinite alternate;
}
.aurora-b {
  width: 44vw; height: 44vw; right: -12vw; top: 8vh;
  background: radial-gradient(circle at 60% 50%, rgba(90,50,255,0.18), transparent 65%);
  animation: drift-b 32s ease-in-out infinite alternate;
}
.aurora-c {
  width: 60vw; height: 40vw; left: 22vw; bottom: -22vw;
  background: radial-gradient(circle at 50% 50%, rgba(255,90,60,0.14), transparent 62%);
  animation: drift-c 38s ease-in-out infinite alternate;
}
@keyframes drift-a { to { transform: translate3d(9vw, 6vh, 0) scale(1.15); } }
@keyframes drift-b { to { transform: translate3d(-7vw, 10vh, 0) scale(1.1); } }
@keyframes drift-c { to { transform: translate3d(-10vw, -7vh, 0) scale(1.08); } }

.grain {
  position: fixed; inset: -50%; z-index: 0; pointer-events: none; opacity: 0.035;
  background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='140' height='140'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='0.85' numOctaves='3'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23n)'/%3E%3C/svg%3E");
  animation: grain-shift 7s steps(6) infinite;
}
@keyframes grain-shift {
  0%,100% { transform: translate(0,0); }
  20% { transform: translate(-4%, 3%); }
  40% { transform: translate(3%, -4%); }
  60% { transform: translate(-3%, -2%); }
  80% { transform: translate(4%, 2%); }
}

/* ═══════════ CINEMATIC LOADER ═══════════ */
.loader { display: none; }
.js-anim .loader {
  position: fixed; inset: 0; z-index: 10000;
  display: flex; align-items: center; justify-content: center;
  background:
    radial-gradient(800px 500px at 50% 45%, rgba(255,30,60,0.14) 0%, transparent 60%),
    rgba(5,5,9,0.97);
  backdrop-filter: blur(14px); -webkit-backdrop-filter: blur(14px);
  transition: opacity 0.7s var(--ease-sm), visibility 0.7s;
}
.loader.hide { opacity: 0; visibility: hidden; pointer-events: none; }
.loader-core { text-align: center; padding: 0 24px; }
.loader-mark {
  width: 84px; height: 84px; margin: 0 auto 20px;
  border-radius: 24px;
  background: linear-gradient(135deg, var(--red) 0%, var(--red-lo) 100%);
  display: flex; align-items: center; justify-content: center;
  color: #fff; font-weight: 900; font-size: 38px; letter-spacing: -1.5px;
  font-family: 'Sora', 'Inter', sans-serif;
  box-shadow: 0 18px 50px var(--red-glow), inset 0 1px 0 rgba(255,255,255,0.25);
  animation: mark-float 2.4s ease-in-out infinite, mark-glow 2.4s ease-in-out infinite;
}
@keyframes mark-float {
  0%,100% { transform: translateY(0) rotate(-2deg); }
  50%     { transform: translateY(-9px) rotate(2deg); }
}
@keyframes mark-glow {
  0%,100% { box-shadow: 0 18px 50px rgba(255,30,60,0.35), inset 0 1px 0 rgba(255,255,255,0.25); }
  50%     { box-shadow: 0 26px 70px rgba(255,30,60,0.65), inset 0 1px 0 rgba(255,255,255,0.25); }
}
.loader-name {
  font-family: 'Sora', 'Inter', sans-serif;
  font-weight: 800; font-size: 24px; letter-spacing: 2.5px; margin-bottom: 22px;
}
.loader-name span { color: var(--red); }
.loader-track {
  width: 220px; height: 3px; margin: 0 auto 14px;
  background: rgba(255,255,255,0.08); border-radius: 99px; overflow: hidden;
}
.loader-bar {
  height: 100%; width: 40%; border-radius: 99px;
  background: linear-gradient(90deg, transparent, var(--red), var(--red-hi), transparent);
  animation: loader-slide 1.15s cubic-bezier(.55,0,.35,1) infinite;
}
@keyframes loader-slide {
  0%   { transform: translateX(-120%); }
  100% { transform: translateX(320%); }
}
.loader-status {
  font-family: 'DM Mono', monospace; font-size: 11.5px;
  color: var(--text-3); letter-spacing: 0.14em; text-transform: uppercase;
  min-height: 16px;
}

/* ═══════════ REVEAL SYSTEM ═══════════ */
.js-anim .anim-in { opacity: 0; transform: translateY(22px); }
.js-anim .anim-in.revealed {
  opacity: 1; transform: translateY(0);
  transition: opacity 0.7s var(--ease-sm), transform 0.8s var(--ease-pop);
}
.js-anim .kin span {
  display: inline-block; opacity: 0;
  transform: translateY(0.5em) rotateX(-55deg);
  animation: kin-in 0.6s var(--ease-pop) forwards;
}
@keyframes kin-in {
  to { opacity: 1; transform: translateY(0) rotateX(0); }
}

/* ═══════════ SWITCH FLASH FX ═══════════ */
#fx-flash {
  position: fixed; inset: 0; z-index: 9000; pointer-events: none;
  background: radial-gradient(circle at 50% 45%, rgba(255,255,255,0.55), rgba(255,30,60,0.25) 45%, transparent 75%);
  opacity: 0;
}
#fx-flash.go { animation: fx-flash 0.65s var(--ease-sm); }
@keyframes fx-flash {
  0% { opacity: 0; } 22% { opacity: 0.9; } 100% { opacity: 0; }
}

/* ═══════════ SHORTCUTS HINT ═══════════ */
#shortcuts-hint {
  position: fixed; left: 22px; bottom: 22px; z-index: 8000;
  display: none; align-items: center; gap: 10px;
  padding: 10px 15px; border-radius: 13px;
  background: rgba(14,14,20,0.85);
  border: 1px solid var(--border-2);
  backdrop-filter: blur(18px) saturate(160%); -webkit-backdrop-filter: blur(18px) saturate(160%);
  box-shadow: 0 18px 44px rgba(0,0,0,0.55);
  font-size: 11.5px; color: var(--text-2); font-weight: 600;
  opacity: 0; transform: translateY(14px);
  transition: opacity 0.5s var(--ease-sm), transform 0.6s var(--ease-pop);
}
@media (min-width: 1101px) { #shortcuts-hint { display: flex; } }
#shortcuts-hint.show { opacity: 1; transform: translateY(0); }
#shortcuts-hint.gone { opacity: 0; transform: translateY(14px); pointer-events: none; }
.kbd {
  font-family: 'DM Mono', monospace; font-size: 10.5px; font-weight: 500;
  background: rgba(255,255,255,0.06); border: 1px solid var(--border-2);
  border-bottom-width: 2px;
  padding: 2px 7px; border-radius: 6px; color: var(--text);
}

/* ═══════════════ NAV ═══════════════ */
.nav {
  position: sticky; top: 0; z-index: 100;
  background: rgba(7,7,11,0.88);
  border-bottom: 1px solid var(--border);
  height: 62px; display: flex; align-items: center;
  transition: background 0.35s var(--ease-sm), box-shadow 0.35s var(--ease-sm), border-color 0.35s;
}
.nav.scrolled {
  background: rgba(7,7,11,0.94);
  box-shadow: 0 12px 34px rgba(0,0,0,0.55), 0 1px 0 rgba(255,30,60,0.18);
  border-color: rgba(255,30,60,0.16);
}
@media (min-width: 721px) {
  .nav {
    background: rgba(7,7,11,0.72);
    backdrop-filter: blur(24px) saturate(180%);
    -webkit-backdrop-filter: blur(24px) saturate(180%);
  }
}
.nav::after {
  content: ''; position: absolute; left: 0; right: 0; bottom: -1px; height: 1px;
  background: linear-gradient(90deg, transparent, rgba(255,30,60,0.45), transparent);
  opacity: 0; transition: opacity 0.4s;
}
.nav.scrolled::after { opacity: 1; }
.nav-inner {
  max-width: 1720px; width: 100%; margin: 0 auto; padding: 0 22px;
  display: flex; align-items: center; justify-content: space-between; gap: 12px;
}
.nav-logo-group { display: flex; align-items: center; gap: 12px; min-width: 0; }
.nav-back {
  display: inline-flex; align-items: center; gap: 7px;
  padding: 7px 13px; border-radius: var(--r-sm);
  border: 1px solid var(--border-2); background: rgba(255,255,255,0.03);
  font-size: 12px; font-weight: 600; color: var(--text-2);
  transition: all 0.2s var(--ease-pop);
  position: relative; overflow: hidden;
}
.nav-back:hover { border-color: var(--red); color: var(--red); background: var(--red-soft); transform: translateY(-1px); }
.nav-divider { width: 1px; height: 22px; background: var(--border-2); margin: 0 4px; }
.nav-brand { display: flex; align-items: center; gap: 10px; min-width: 0; }
.nav-brand-mark {
  width: 36px; height: 36px; border-radius: 11px;
  background: linear-gradient(135deg, var(--red) 0%, var(--red-lo) 100%);
  display: flex; align-items: center; justify-content: center;
  color: #fff; font-weight: 900; font-size: 16px; letter-spacing: -0.6px;
  box-shadow: 0 6px 18px var(--red-glow), inset 0 1px 0 rgba(255,255,255,0.2);
  flex-shrink: 0;
  transition: transform 0.4s var(--ease-pop), box-shadow 0.4s;
}
.nav-brand:hover .nav-brand-mark {
  transform: rotate(-8deg) scale(1.08);
  box-shadow: 0 10px 26px var(--red-glow), inset 0 1px 0 rgba(255,255,255,0.2);
}
.nav-brand-text {
  font-family: 'Sora', 'Inter', sans-serif;
  font-weight: 800; font-size: 15px; letter-spacing: -0.3px; white-space: nowrap;
}
.nav-brand-text span { color: var(--red); }
.nav-center { display: flex; align-items: center; gap: 10px; min-width: 0; }
.live-badge {
  display: inline-flex; align-items: center; gap: 7px;
  background: var(--red-soft); border: 1px solid var(--red-mid);
  color: var(--red-hi); font-size: 10.5px; font-weight: 800; letter-spacing: 0.10em;
  padding: 5px 11px; border-radius: 99px; flex-shrink: 0;
  text-transform: uppercase;
  animation: badge-breathe 3s ease-in-out infinite;
}
@keyframes badge-breathe {
  0%,100% { box-shadow: 0 0 0 0 rgba(255,30,60,0); }
  50%     { box-shadow: 0 0 18px 0 rgba(255,30,60,0.28); }
}
.live-dot {
  width: 7px; height: 7px; border-radius: 50%; background: var(--live-dot);
  box-shadow: 0 0 0 0 var(--live-dot);
  animation: pulse-dot 1.6s cubic-bezier(.66,0,0,1) infinite;
  flex-shrink: 0;
}
@keyframes pulse-dot {
  0%   { box-shadow: 0 0 0 0 rgba(255,36,66,.75); }
  70%  { box-shadow: 0 0 0 8px rgba(255,36,66,0); }
  100% { box-shadow: 0 0 0 0 rgba(255,36,66,0); }
}
.nav-channel-name {
  font-size: 13px; font-weight: 700; color: var(--text);
  max-width: 280px; overflow: hidden; text-overflow: ellipsis; white-space: nowrap;
  letter-spacing: -0.1px;
}
.nav-actions { display: flex; gap: 8px; flex-shrink: 0; }
.nav-icon-btn {
  width: 36px; height: 36px; border-radius: 10px;
  display: inline-flex; align-items: center; justify-content: center;
  border: 1px solid var(--border-2); background: rgba(255,255,255,0.03);
  font-size: 12px; color: var(--text-2);
  transition: all 0.2s var(--ease-pop);
  position: relative; overflow: hidden;
}
.nav-icon-btn:hover { border-color: var(--red); color: var(--red); background: var(--red-soft); transform: translateY(-1px); }

/* ═══════════════ UNIVERSAL RESPONSIVE LAYOUT ═══════════════ */
.main {
  position: relative; z-index: 1;
  max-width: 1460px;
  margin: 0 auto;
  padding: 22px 22px 64px;
  display: grid;
  grid-template-columns: minmax(0, 1fr) 380px;
  gap: 20px;
  align-items: start;
}
.left-col { display:flex; flex-direction:column; gap:16px; min-width:0; }
.right-col {
  display:flex; flex-direction:column; gap:16px;
  position:sticky; top:82px;
  max-height:calc(100vh - 100px);
}
@media (max-width: 1100px) {
  .main {
    grid-template-columns:1fr;
    max-width:1000px;
    padding:16px 14px 48px;
    gap:14px;
  }
  .right-col { position:static; max-height:none; }
}
@media (max-width: 720px), (max-width: 960px) and (hover: none) and (pointer: coarse) {
  .main { padding:14px 12px 44px; gap:12px; }
  .left-col, .right-col { gap:12px; }
}

/* ═══════════════ PLAYER ═══════════════ */
.player-wrap {
  position: relative; width: 100%;
  border-radius: var(--r-card);
  background: #0a0a12;
  padding: 2px;
}
@media (min-width: 721px) {
  .player-wrap {
    padding: 3px;
    background: #0a0a12;
    box-shadow: 0 24px 60px rgba(0,0,0,0.6), 0 0 50px rgba(255,30,60,0.08);
    transition: transform 0.5s var(--ease-sm), box-shadow 0.5s var(--ease-sm);
  }
  .player-wrap:hover {
    transform: translateY(-3px);
    box-shadow: 0 34px 76px rgba(0,0,0,0.66), 0 0 70px rgba(255,30,60,0.16);
  }
  .player-wrap::after {
    content: ''; position: absolute; inset: -3px; border-radius: calc(var(--r-card) + 3px);
    padding: 1.5px;
    background: conic-gradient(from var(--sweep, 0deg),
      rgba(255,30,60,0) 0deg, rgba(255,30,60,0) 250deg,
      rgba(255,77,102,0.85) 305deg, rgba(255,255,255,0.65) 330deg,
      rgba(255,30,60,0.9) 345deg, rgba(255,30,60,0) 360deg);
    -webkit-mask: linear-gradient(#000 0 0) content-box, linear-gradient(#000 0 0);
    mask: linear-gradient(#000 0 0) content-box, linear-gradient(#000 0 0);
    -webkit-mask-composite: xor; mask-composite: exclude;
    pointer-events: none;
    animation: sweep-rot 5.5s linear infinite;
    opacity: 0.9;
  }
  .player-wrap::before {
    content: ''; position: absolute; inset: 0; border-radius: var(--r-card);
    padding: 1px;
    background: linear-gradient(135deg, rgba(255,30,60,0.32), rgba(255,255,255,0.05) 40%, rgba(255,255,255,0.02) 60%, rgba(255,30,60,0.18));
    -webkit-mask: linear-gradient(#000 0 0) content-box, linear-gradient(#000 0 0);
    mask: linear-gradient(#000 0 0) content-box, linear-gradient(#000 0 0);
    -webkit-mask-composite: xor; mask-composite: exclude;
    pointer-events: none;
  }
}
@property --sweep {
  syntax: '<angle>'; inherits: false; initial-value: 0deg;
}
@keyframes sweep-rot { to { --sweep: 360deg; } }

/* ── PATCH 1: Bulletproof 16:9 player card ──
   padding-bottom trick resolves height at first paint.
   aspect-ratio can defer on mobile WebKit, leaving JW
   with no bounding box and causing the oversized layout. */
.player-card {
  position: relative; width: 100%;
  height: 0;
  padding-bottom: 56.25%;
  background: #000; border-radius: calc(var(--r-card) - 2px);
  overflow: hidden;
}

@media (max-width: 700px) { .player-wrap, .player-card { border-radius: 14px; } }

/* ── PATCH 2: Lock JW inside the card ──
   Explicit height:100% so JW never escapes the padding-bottom box. */
#jw-player {
  position: absolute !important;
  top: 0 !important;
  left: 0 !important;
  right: 0 !important;
  bottom: 0 !important;
  width: 100% !important;
  height: 100% !important;
  max-width: 100% !important;
  min-width: 0 !important;
  min-height: 0 !important;
  overflow: hidden !important;
}
#jw-player .jw-wrapper {
  width: 100% !important;
  height: 100% !important;
  max-width: 100% !important;
  min-width: 0 !important;
  min-height: 0 !important;
}
#jw-player .jw-media,
#jw-player video {
  max-width: 100% !important;
  width: 100% !important;
  height: 100% !important;
  object-position: center center !important;
}
#jw-player video {
  object-fit: var(--plugx-object-fit, fill) !important;
  object-position: center center !important;
  transform: var(--plugx-screen-transform, none) !important;
  transform-origin: center center !important;
}
#jw-player .jw-media,
#jw-player .jw-video {
  transform: var(--plugx-screen-transform, none) !important;
  transform-origin: center center !important;
}
#jw-player .jw-media,
#jw-player .jw-video,
#jw-player video,
#jw-player [class*="jw-media"] video,
#jw-player [class*="jw-video"] video {
  width: 100% !important;
  height: 100% !important;
  max-width: 100% !important;
  max-height: 100% !important;
  object-fit: fill !important;
  object-position: center center !important;
  transform: none !important;
  transform-origin: center center !important;
  background: transparent !important;
}
#jw-player [class*="jw-media"] video,
#jw-player [class*="jw-video"] video {
  object-fit: var(--plugx-object-fit, fill) !important;
  object-position: center center !important;
  transform: var(--plugx-screen-transform, none) !important;
  transform-origin: center center !important;
}
@media (max-width: 720px), (max-width: 960px) and (hover: none) and (pointer: coarse) {
  #jw-player {
    height: 100% !important;
  }
  #jw-player video {
    display: block !important;
    visibility: visible !important;
    opacity: 1 !important;
    background: #000 !important;
    /* Inline playback on iOS — never let Safari promote to native player */
    -webkit-playsinline: '' !important;
  }
}
#jw-player .jw-logo { display: none !important; }

/* subtle vignette + top light on the video frame */
.player-card::after {
  content: ''; position: absolute; inset: 0; z-index: 30; pointer-events: none;
  background:
    linear-gradient(180deg, rgba(0,0,0,0.35) 0%, transparent 16%),
    radial-gradient(130% 130% at 50% 50%, transparent 58%, rgba(0,0,0,0.42) 100%);
  opacity: 0.85;
}

/* ═══════════════ NETFLIX PAUSE CARD ═══════════════ */
.pause-card {
  position: absolute; left: 0; right: 0; top: 0; bottom: 56px;
  z-index: 35; pointer-events: none;
  opacity: 0; visibility: hidden;
  transition: opacity 0.45s var(--ease-sm), visibility 0.45s;
}
.pause-card.show { opacity: 1; visibility: visible; }
.pause-bg {
  position: absolute; inset: -46px;
  background-size: cover; background-position: center;
  filter: blur(34px) saturate(1.55) brightness(0.5);
  transform: scale(1.12);
  will-change: filter;
}
.pause-shade {
  position: absolute; inset: 0;
  background:
    linear-gradient(90deg, rgba(0,0,0,0.88) 0%, rgba(0,0,0,0.55) 45%, rgba(0,0,0,0.20) 100%),
    linear-gradient(0deg, rgba(0,0,0,0.85) 0%, transparent 58%);
}
.pause-content {
  position: absolute;
  left: clamp(20px, 4vw, 54px);
  right: clamp(20px, 8vw, 110px);
  bottom: clamp(14px, 3vh, 40px);
  display: flex; flex-direction: column; gap: 9px;
}
.pause-logo {
  width: clamp(70px, 11vw, 142px);
  max-height: clamp(46px, 9vh, 92px);
  object-fit: contain;
  filter: drop-shadow(0 12px 34px rgba(0,0,0,0.65));
  margin-bottom: 4px;
}
.pause-kicker {
  font-family: 'Rubik', 'Inter', sans-serif;
  font-weight: 500;
  font-size: clamp(10.5px, 1.3vw, 14px);
  letter-spacing: 0.34em; text-transform: uppercase;
  color: var(--nf-white, #f7f7f7);
  opacity: 0.88;
  display: flex; align-items: center; gap: 10px;
}
.pause-kicker::before {
  content: ''; width: 8px; height: 8px; border-radius: 50%;
  background: var(--nf-red, #e50914);
  box-shadow: 0 0 12px rgba(229,9,20,0.85);
  flex-shrink: 0;
}
.pause-name {
  font-family: 'Rubik', 'Inter', sans-serif;
  font-weight: 700; text-transform: uppercase;
  font-size: clamp(26px, 5vw, 62px);
  line-height: 1.03; letter-spacing: -0.5px;
  color: #fff;
  text-shadow: 0 8px 44px rgba(0,0,0,0.75);
  overflow: hidden;
}
.pause-name .kin span { display: inline-block; }
.pause-meta {
  font-family: 'Rubik', 'Inter', sans-serif;
  font-size: clamp(10.5px, 1.1vw, 13px);
  font-weight: 500; letter-spacing: 0.16em;
  text-transform: uppercase;
  color: rgba(247,247,247,0.72);
}
@media (max-width: 720px), (max-width: 960px) and (hover: none) and (pointer: coarse) {
  .pause-card { bottom: 50px; }
  .pause-bg { filter: blur(20px) saturate(1.4) brightness(0.5); inset: -30px; }
  .pause-content { gap: 7px; bottom: 12px; }
}

/* ═══════════════ MOBILE TAP-TO-PLAY GATE ═══════════════ */
.tap-play {
  position: absolute; inset: 0; z-index: 46;
  display: none;
  flex-direction: column; align-items: center; justify-content: center; gap: 14px;
  background: radial-gradient(circle at 50% 45%, rgba(0,0,0,0.30) 0%, rgba(0,0,0,0.78) 100%);
  cursor: pointer; pointer-events: auto;
  -webkit-tap-highlight-color: transparent;
}
.player-card.needs-tap .tap-play { display: flex; }
.player-card.needs-tap .pause-card { opacity: 0 !important; visibility: hidden !important; }
.tap-play-ring {
  width: 76px; height: 76px; border-radius: 50%;
  background: linear-gradient(135deg, var(--red) 0%, var(--red-lo) 100%);
  box-shadow: 0 10px 34px var(--red-glow), inset 0 1px 0 rgba(255,255,255,0.25);
  display: flex; align-items: center; justify-content: center;
  color: #fff; font-size: 26px; padding-left: 4px;
  animation: tap-pulse 2s ease-in-out infinite;
  transition: transform 0.2s var(--ease-pop);
}
.tap-play:active .tap-play-ring { transform: scale(0.92); }
@keyframes tap-pulse {
  0%, 100% { transform: scale(1);    box-shadow: 0 10px 34px var(--red-glow), inset 0 1px 0 rgba(255,255,255,0.25); }
  50%      { transform: scale(1.08); box-shadow: 0 14px 46px rgba(255,30,60,0.70), inset 0 1px 0 rgba(255,255,255,0.25); }
}
.tap-play-label {
  font-family: 'Inter', sans-serif;
  font-size: 11.5px; font-weight: 800;
  letter-spacing: 0.24em; text-transform: uppercase;
  color: #fff; opacity: 0.85;
}
@media (max-width: 720px), (max-width: 960px) and (hover: none) and (pointer: coarse) {
  .tap-play-ring { width: 66px; height: 66px; font-size: 22px; }
  .tap-play-label { font-size: 10.5px; letter-spacing: 0.2em; }
}

/* ═══════════════ PREMIUM CONTROL BUTTONS ═══════════════ */
#jw-player .jw-icon-jw-aspect,
#jw-player .jw-icon-jw-boost {
  --btn-icon: none;
  position: relative; overflow: hidden;
  border-radius: 10px;
  background-repeat: no-repeat, no-repeat;
  background-position: center, center;
  transition: transform 0.18s var(--ease-pop), box-shadow 0.25s, filter 0.25s, border-color 0.25s;
}
#jw-player .jw-icon-jw-aspect {
  background-image: var(--btn-icon),
    linear-gradient(135deg, #FF7BA6 0%, #FF3D63 42%, #FF1E3C 68%, #C70021 100%);
  background-size: 20px 20px, cover;
  box-shadow: 0 4px 14px rgba(255,30,60,0.50),
              inset 0 1px 0 rgba(255,255,255,0.45),
              inset 0 -2px 6px rgba(0,0,0,0.28);
}
#jw-player .jw-icon-jw-aspect::before {
  content: ''; position: absolute; inset: 0;
  background: linear-gradient(180deg, rgba(255,255,255,0.32) 0%, transparent 46%);
  pointer-events: none;
}
#jw-player .jw-icon-jw-aspect::after {
  content: ''; position: absolute; inset: 0;
  background: linear-gradient(115deg, transparent 34%, rgba(255,255,255,0.60) 50%, transparent 66%);
  transform: translateX(-140%); pointer-events: none;
  transition: transform 0.75s var(--ease-sm);
}
#jw-player .jw-icon-jw-aspect:hover::after { transform: translateX(140%); }
#jw-player .jw-icon-jw-aspect:hover {
  transform: scale(1.10);
  box-shadow: 0 6px 24px rgba(255,30,60,0.80),
              inset 0 1px 0 rgba(255,255,255,0.55),
              inset 0 -2px 6px rgba(0,0,0,0.28);
  filter: brightness(1.07);
}
#jw-player .jw-icon-jw-aspect:active { transform: scale(0.94); }
/* Screen-size toggle: compact square control immediately left of Settings. */
#jw-player .jw-icon-jw-aspect {
  width: 36px !important;
  height: 36px !important;
  min-width: 36px !important;
  min-height: 36px !important;
  border-radius: 9px !important;
  flex: 0 0 36px !important;
}
#jw-player .jw-icon-jw-aspect::marker { display:none; }
#jw-player .jw-icon-jw-boost {
  background-image: var(--btn-icon),
    linear-gradient(180deg, rgba(255,255,255,0.14), rgba(255,255,255,0.05));
  background-size: 20px 20px, cover;
  border: 1px solid rgba(255,255,255,0.16);
  box-shadow: 0 3px 10px rgba(0,0,0,0.40);
}
#jw-player .jw-icon-jw-boost:hover {
  transform: scale(1.08);
  border-color: rgba(255,30,60,0.60);
  box-shadow: 0 5px 18px rgba(255,30,60,0.45);
}

/* ── Stretch toggle button (mobile only) ── */
.stretch-bar {
  display: none;
  align-items: center; justify-content: space-between;
  gap: 8px;
  padding: 0 2px;
  margin-top: 8px;
}
.stretch-btn {
  flex: 1;
  display: inline-flex; align-items: center; justify-content: center; gap: 7px;
  height: 38px; border-radius: 11px;
  border: 1px solid var(--border-2); background: rgba(255,255,255,0.035);
  font-size: 11.5px; font-weight: 700; color: var(--text-2);
  letter-spacing: 0.04em; text-transform: uppercase;
  transition: all 0.18s var(--ease-pop);
  cursor: pointer;
  position: relative; overflow: hidden;
}
.stretch-btn i { font-size: 12px; }
.stretch-btn.active {
  background: linear-gradient(180deg, var(--red) 0%, var(--red-lo) 100%);
  color: #fff; border-color: transparent;
  box-shadow: 0 6px 18px var(--red-glow);
}
.stretch-btn:active { transform: scale(0.96); }
@media (max-width: 720px), (max-width: 960px) and (hover: none) and (pointer: coarse) {
  /* Mobile uses the in-player real IMG screen-size button only. */
  .stretch-bar { display: none !important; }
}

/* ── STABLE SCREEN-SIZE CONTROL ─────────────────────────────
   A real button is created in the page markup and then moved into the
   SAME JW control-bar container as Settings. This avoids relying on
   JWPlayer's addButton() registration timing, which can make the icon
   appear only after a keyboard/action refresh.
*/
#player-card .plugx-screen-size-btn,
#jw-player .plugx-screen-size-btn {
  width: 36px !important;
  height: 36px !important;
  min-width: 36px !important;
  min-height: 36px !important;
  padding: 0 !important;
  margin: 0 4px !important;
  display: inline-flex !important;
  align-items: center !important;
  justify-content: center !important;
  flex: 0 0 36px !important;
  box-sizing: border-box !important;
  border-radius: 9px !important;
  border: 1px solid rgba(255,255,255,0.16) !important;
  background: rgba(10,10,14,0.78) !important;
  color: #fff !important;
  box-shadow: 0 4px 16px rgba(0,0,0,0.42) !important;
  backdrop-filter: blur(14px) saturate(160%);
  -webkit-backdrop-filter: blur(14px) saturate(160%);
  z-index: 9999 !important;
  opacity: 1 !important;
  visibility: visible !important;
  pointer-events: auto !important;
  touch-action: manipulation;
  -webkit-tap-highlight-color: transparent;
  cursor: pointer;
  position: relative;
  order: 90;
  transform: none;
  transition: background .18s ease, border-color .18s ease, box-shadow .18s ease, transform .18s var(--ease-pop);
}
#player-card > .plugx-screen-size-btn {
  position: absolute !important;
  right: 148px !important;
  bottom: 7px !important;
}
#jw-player .plugx-screen-size-btn { position: absolute !important; }
#player-card .plugx-screen-size-btn:hover,
#jw-player .plugx-screen-size-btn:hover {
  background: var(--red) !important;
  border-color: var(--red-hi) !important;
  box-shadow: 0 6px 20px var(--red-glow) !important;
  transform: scale(1.07);
}
#player-card .plugx-screen-size-btn:active,
#jw-player .plugx-screen-size-btn:active { transform: scale(.92); }
#player-card .plugx-screen-size-btn.is-active,
#jw-player .plugx-screen-size-btn.is-active {
  background: linear-gradient(180deg, var(--red) 0%, var(--red-lo) 100%) !important;
  border-color: transparent !important;
  box-shadow: 0 6px 20px var(--red-glow) !important;
}
#player-card .plugx-screen-size-btn img,
#jw-player .plugx-screen-size-btn img {
  width: 20px !important;
  height: 20px !important;
  max-width: 20px !important;
  max-height: 20px !important;
  display: block !important;
  object-fit: contain !important;
  pointer-events: none !important;
  opacity: 1 !important;
  visibility: visible !important;
}
@media (max-width: 720px), (max-width: 960px) and (hover: none) and (pointer: coarse) {
  #player-card .plugx-screen-size-btn,
  #jw-player .plugx-screen-size-btn {
    width: 34px !important;
    height: 34px !important;
    min-width: 34px !important;
    min-height: 34px !important;
    flex-basis: 34px !important;
    margin: 0 3px !important;
    border-radius: 8px !important;
  }
  #player-card > .plugx-screen-size-btn {
    right: 142px !important;
    bottom: 6px !important;
  }
  #player-card .plugx-screen-size-btn img,
  #jw-player .plugx-screen-size-btn img {
    width: 19px !important;
    height: 19px !important;
  }
}

/* ═══════ NETFLIX-LIKE BUFFERING OVERLAY ═══════ */
#px-netflix-buffer {
  position: absolute;
  inset: 0;
  z-index: 44;
  display: flex;
  align-items: center;
  justify-content: center;
  pointer-events: none;
  opacity: 0;
  visibility: hidden;
  transition: opacity .16s ease, visibility .16s ease;
}
#px-netflix-buffer.show {
  opacity: 1;
  visibility: visible;
}
#px-netflix-buffer::before {
  content: '';
  position: absolute;
  inset: 0;
  background: rgba(0,0,0,.10);
  pointer-events: none;
}
.px-buffer-spinner {
  width: 42px;
  height: 42px;
  border-radius: 50%;
  border: 4px solid rgba(255,255,255,.22);
  border-top-color: #fff;
  border-right-color: rgba(255,255,255,.78);
  animation: px-buffer-spin .72s linear infinite;
  filter: drop-shadow(0 2px 7px rgba(0,0,0,.65));
}
@keyframes px-buffer-spin {
  to { transform: rotate(360deg); }
}
@media (prefers-reduced-motion: reduce) {
  .px-buffer-spinner { animation-duration: 1.6s; }
}

.ov-btns {
  position: absolute; top: 12px; right: 12px; z-index: 40;
  display: flex; gap: 6px; align-items: center;
  opacity: 0; transform: translateY(-6px);
  transition: opacity 0.28s ease, transform 0.28s ease;
}
.ov-btns.visible { opacity: 1; transform: translateY(0); }
.ov-btn {
  display: inline-flex; align-items: center; justify-content: center; gap: 5px;
  background: rgba(10,10,14,0.72);
  border: 1px solid rgba(255,255,255,0.14);
  color: #fff; font-size: 11px; font-weight: 700;
  min-width: 34px; height: 34px; padding: 0 10px; border-radius: 10px;
  transition: all 0.18s;
  position: relative; overflow: hidden;
}
@media (min-width: 721px) {
  .ov-btn {
    background: rgba(10,10,14,0.62);
    backdrop-filter: blur(20px) saturate(160%); -webkit-backdrop-filter: blur(20px) saturate(160%);
  }
}
.ov-btn:hover { background: var(--red); border-color: var(--red); transform: translateY(-1px); box-shadow: 0 6px 18px var(--red-glow); }
.ov-btn i { font-size: 12px; }

/* ═══════════ RIPPLE ═══════════ */
.ripple {
  position: absolute; border-radius: 50%; pointer-events: none;
  background: radial-gradient(circle, rgba(255,255,255,0.5) 0%, rgba(255,255,255,0) 70%);
  transform: scale(0); animation: ripple-out 0.62s var(--ease-sm) forwards;
  mix-blend-mode: screen;
}
@keyframes ripple-out { to { transform: scale(2.6); opacity: 0; } }

/* ═══════════ SPOTLIGHT CARDS ═══════════ */
.spot { position: relative; }
.spot::after {
  content: ''; position: absolute; inset: 0; border-radius: inherit;
  background: radial-gradient(420px circle at var(--mx, 50%) var(--my, 50%),
              rgba(255,30,60,0.14), transparent 62%);
  opacity: 0; transition: opacity 0.35s var(--ease-sm);
  pointer-events: none;
}
.spot:hover::after { opacity: 1; }

/* ═══════════ CHANNEL INFO ═══════════ */
.ch-card {
  background: linear-gradient(180deg, var(--surface) 0%, var(--surface-2) 100%);
  border: 1px solid var(--border);
  border-radius: var(--r-card);
  box-shadow: var(--sh-card);
  padding: 22px 24px;
  display: flex; align-items: center; gap: 20px;
  position: relative; overflow: hidden;
  transition: transform 0.4s var(--ease-sm), box-shadow 0.4s var(--ease-sm), border-color 0.4s;
}
.ch-card:hover {
  transform: translateY(-2px);
  border-color: rgba(255,30,60,0.22);
  box-shadow: var(--sh-card), 0 26px 60px rgba(0,0,0,0.6), 0 0 44px rgba(255,30,60,0.10);
}
.ch-card::before {
  content: ''; position: absolute; top: 0; left: 0; right: 0; height: 1px;
  background: linear-gradient(90deg, transparent, rgba(255,30,60,0.35), transparent);
}
.ch-card::after {
  content: ''; position: absolute; left: 0; top: 0; bottom: 0; width: 3px;
  background: linear-gradient(180deg, var(--red) 0%, var(--red-lo) 100%);
  opacity: 0; transition: opacity 0.3s;
}
.ch-card:hover::after { opacity: 1; }

.ch-logo-box {
  width: 96px; height: 96px; border-radius: 20px;
  background: linear-gradient(180deg, rgba(255,255,255,0.045) 0%, rgba(255,255,255,0.01) 100%);
  border: 1px solid var(--border-2);
  display: flex; align-items: center; justify-content: center;
  overflow: hidden; flex-shrink: 0; padding: 12px;
  box-shadow: 0 10px 28px rgba(0,0,0,0.4), inset 0 1px 0 rgba(255,255,255,0.06);
  transition: transform 0.35s var(--ease-pop), box-shadow 0.35s;
}
.ch-card:hover .ch-logo-box {
  transform: scale(1.06) rotate(-2deg);
  box-shadow: 0 16px 36px rgba(0,0,0,0.5), 0 0 30px rgba(255,30,60,0.18), inset 0 1px 0 rgba(255,255,255,0.06);
}
.ch-logo-box img { max-height: 100%; max-width: 100%; object-fit: contain; }

.ch-meta { flex: 1; min-width: 0; }
.ch-meta-top { display: flex; align-items: center; gap: 8px; margin-bottom: 8px; flex-wrap: wrap; }
.ch-title {
  font-family: 'Sora', 'Inter', sans-serif;
  font-size: 26px; font-weight: 800; letter-spacing: -0.8px; line-height: 1.12;
  margin-bottom: 10px;
  color: #fff;
  overflow: hidden; text-overflow: ellipsis;
  display: -webkit-box; -webkit-line-clamp: 2; -webkit-box-orient: vertical;
  text-shadow: 0 2px 24px rgba(255,30,60,0.22);
}
.ch-title .kin span { display: inline-block; }
.ch-tags { display: flex; gap: 7px; flex-wrap: wrap; }
.tag {
  font-size: 10.5px; font-weight: 700; letter-spacing: 0.05em;
  padding: 4px 11px; border-radius: 8px;
  display: inline-flex; align-items: center; gap: 5px;
  text-transform: uppercase; white-space: nowrap;
  transition: transform 0.2s var(--ease-pop), box-shadow 0.2s;
}
.tag:hover { transform: translateY(-2px); }
.tag-red    { background: var(--red-soft); color: var(--red-hi); border: 1px solid var(--red-mid); }
.tag-grey   { background: rgba(255,255,255,0.05); color: var(--text-2); border: 1px solid var(--border-2); }
.tag-mono   { font-family: 'DM Mono', monospace; font-size: 10.5px; background: rgba(255,255,255,0.04); color: var(--text-3); border: 1px solid var(--border); }

.ch-actions { display: flex; gap: 9px; flex-shrink: 0; align-items: center; }
.action-btn {
  display: inline-flex; align-items: center; justify-content: center; gap: 8px;
  padding: 11px 18px; border-radius: var(--r-md);
  border: 1px solid var(--border-2); background: rgba(255,255,255,0.035);
  font-size: 12.5px; font-weight: 700; color: var(--text-2);
  transition: all 0.2s var(--ease-pop);
  white-space: nowrap;
  position: relative; overflow: hidden;
}
.action-btn:hover { border-color: var(--red); color: var(--red-hi); background: var(--red-soft); transform: translateY(-1px); }
.action-btn.fav-on {
  background: linear-gradient(180deg, var(--red) 0%, var(--red-lo) 100%);
  color: #fff; border-color: transparent;
  box-shadow: 0 8px 22px var(--red-glow), inset 0 1px 0 rgba(255,255,255,0.18);
}
.action-btn.fav-on:hover { filter: brightness(1.08); transform: translateY(-1px); }
.action-btn i { font-size: 13px; }
#fav-icon { transition: transform 0.35s var(--ease-pop); }
.action-btn.fav-on #fav-icon { animation: heart-pop 0.5s var(--ease-pop); }
@keyframes heart-pop {
  0% { transform: scale(0.4); } 55% { transform: scale(1.45); } 100% { transform: scale(1); }
}

@media (max-width: 720px), (max-width: 960px) and (hover: none) and (pointer: coarse) {
  .ch-card {
    flex-wrap: wrap;
    padding: 14px;
    gap: 12px;
    align-items: center;
  }
  .ch-logo-box {
    width: 58px; height: 58px;
    border-radius: 14px;
    padding: 8px;
    flex-shrink: 0;
    box-shadow: 0 6px 16px rgba(0,0,0,0.35), inset 0 1px 0 rgba(255,255,255,0.05);
  }
  .ch-meta { flex: 1 1 0; min-width: 0; }
  .ch-meta-top { margin-bottom: 5px; gap: 6px; }
  .ch-meta-top .live-badge { font-size: 9.5px; padding: 3px 9px; }
  .ch-title { font-size: 17px; letter-spacing: -0.4px; margin-bottom: 7px; -webkit-line-clamp: 2; }
  .ch-tags { gap: 5px; }
  .tag { font-size: 9px; padding: 3px 8px; letter-spacing: 0.04em; }
  .ch-actions { width: 100%; margin-top: 2px; }
  .action-btn { flex: 1; padding: 10px 14px; font-size: 12px; }
}

/* ═══════════ EPG ═══════════ */
.epg-card {
  background: linear-gradient(180deg, var(--surface) 0%, var(--surface-2) 100%);
  border: 1px solid var(--border);
  border-radius: var(--r-card);
  box-shadow: var(--sh-card);
  overflow: hidden;
  transition: border-color 0.4s;
}
.epg-card:hover { border-color: rgba(255,30,60,0.16); }
.epg-header {
  padding: 18px 24px 16px;
  border-bottom: 1px solid var(--border);
  display: flex; align-items: center; justify-content: space-between; gap: 12px;
  position: relative;
}
.epg-header::after {
  content: ''; position: absolute; left: 24px; right: 24px; bottom: -1px; height: 1px;
  background: linear-gradient(90deg, rgba(255,30,60,0.35), transparent 70%);
}
.epg-header-left { display: flex; align-items: center; gap: 13px; min-width: 0; }
.epg-header-icon {
  width: 38px; height: 38px; border-radius: 12px;
  background: linear-gradient(135deg, var(--red-soft) 0%, rgba(255,30,60,0.18) 100%);
  border: 1px solid var(--red-mid);
  display: flex; align-items: center; justify-content: center;
  color: var(--red-hi); font-size: 14px; flex-shrink: 0;
  animation: icon-sway 4.5s ease-in-out infinite;
}
@keyframes icon-sway {
  0%,100% { transform: rotate(-4deg); }
  50%     { transform: rotate(4deg); }
}
.epg-header-title { font-size: 15px; font-weight: 800; letter-spacing: -0.2px; }
.epg-header-sub { font-size: 11px; color: var(--text-3); font-weight: 600; margin-top: 3px; letter-spacing: 0.02em; }
.epg-count {
  font-size: 11px; font-weight: 700; color: var(--text-3);
  background: rgba(255,255,255,0.04); padding: 5px 12px; border-radius: 99px;
  border: 1px solid var(--border); font-family: 'DM Mono', monospace;
  white-space: nowrap; flex-shrink: 0;
}

.epg-live-hero {
  margin: 18px 22px 0;
  background:
    radial-gradient(120% 200% at 0% 0%, rgba(255,30,60,0.16) 0%, transparent 55%),
    linear-gradient(135deg, var(--surface-3) 0%, var(--surface-2) 100%);
  border: 1px solid var(--red-mid);
  border-radius: 18px;
  padding: 20px 22px;
  position: relative; overflow: hidden;
  animation: hero-breathe 4.2s ease-in-out infinite;
}
@keyframes hero-breathe {
  0%,100% { box-shadow: 0 0 0 0 rgba(255,30,60,0); }
  50%     { box-shadow: 0 0 34px -6px rgba(255,30,60,0.30); }
}
.epg-live-hero::before {
  content: ''; position: absolute; top: 0; left: 0; right: 0; height: 3px;
  background: linear-gradient(90deg, var(--red), var(--red-hi), var(--red), var(--red-hi));
  background-size: 300% 100%;
  animation: shimmer-bar 3.2s linear infinite;
  border-radius: 18px 18px 0 0;
}
@keyframes shimmer-bar {
  0%   { background-position: 0% 0%; }
  100% { background-position: 300% 0%; }
}
.epg-live-hero-top { display: flex; align-items: center; justify-content: space-between; gap: 10px; margin-bottom: 14px; }
.live-pill {
  display: inline-flex; align-items: center; gap: 7px;
  background: linear-gradient(135deg, var(--red) 0%, var(--red-lo) 100%);
  color: #fff;
  font-size: 10.5px; font-weight: 800; letter-spacing: 0.12em;
  padding: 5px 13px; border-radius: 99px;
  box-shadow: 0 6px 18px var(--red-glow), inset 0 1px 0 rgba(255,255,255,0.2);
  text-transform: uppercase;
}
.live-pill .live-dot { width: 6px; height: 6px; background: #fff; box-shadow: none; }
.epg-live-time { font-family: 'DM Mono', monospace; font-size: 12px; color: var(--text-2); font-weight: 600; letter-spacing: 0.02em; }

.epg-live-body { display: flex; gap: 16px; align-items: flex-start; }
.epg-live-thumb {
  width: 96px; height: 96px; border-radius: 15px; flex-shrink: 0;
  overflow: hidden; object-fit: cover;
  border: 1px solid var(--red-mid);
  background: var(--surface);
  transition: transform 0.4s var(--ease-pop);
}
.epg-live-hero:hover .epg-live-thumb { transform: scale(1.05) rotate(1.5deg); }
.epg-live-main { flex: 1; min-width: 0; }
.epg-live-title {
  font-size: 19px; font-weight: 900; letter-spacing: -0.4px;
  line-height: 1.25; margin-bottom: 8px;
  overflow: hidden; display: -webkit-box; -webkit-line-clamp: 2; -webkit-box-orient: vertical;
}
.epg-live-desc {
  font-size: 12.5px; color: var(--text-2); line-height: 1.55; font-weight: 500;
  overflow: hidden; display: -webkit-box; -webkit-line-clamp: 2; -webkit-box-orient: vertical;
}

.epg-progress-wrap { margin-top: 16px; }
.epg-progress-bar {
  width: 100%; height: 6px;
  background: rgba(255,255,255,0.08); border-radius: 99px; overflow: hidden;
}
.epg-progress-fill {
  height: 100%; border-radius: 99px; position: relative;
  background: linear-gradient(90deg, var(--red) 0%, var(--red-hi) 100%);
  transition: width 0.9s var(--ease-sm);
  box-shadow: 0 0 14px var(--red-glow);
}
.epg-progress-fill::after {
  content: ''; position: absolute; inset: 0;
  background: linear-gradient(105deg, transparent 30%, rgba(255,255,255,0.55) 50%, transparent 70%);
  background-size: 220% 100%;
  animation: fill-shine 2.4s linear infinite;
}
@keyframes fill-shine {
  0% { background-position: 140% 0; } 100% { background-position: -60% 0; }
}
.epg-progress-meta {
  display: flex; align-items: center; justify-content: space-between;
  margin-top: 9px; font-size: 11px; font-family: 'DM Mono', monospace;
  color: var(--text-3); font-weight: 600;
}
.epg-progress-meta .red { color: var(--red-hi); font-weight: 800; }

@media (max-width: 620px) {
  .epg-live-hero { margin: 14px 14px 0; padding: 16px; border-radius: 16px; }
  .epg-live-thumb { width: 66px; height: 66px; border-radius: 12px; }
  .epg-live-title { font-size: 16px; }
  .epg-live-desc { font-size: 11.5px; }
  .epg-live-body { gap: 12px; }
}

.epg-upcoming-label {
  padding: 20px 22px 10px;
  font-size: 11px; font-weight: 800; letter-spacing: 0.14em;
  color: var(--text-3); text-transform: uppercase;
  display: flex; align-items: center; gap: 9px;
}
.epg-upcoming-label::before {
  content: ''; width: 14px; height: 2px; border-radius: 2px;
  background: linear-gradient(90deg, var(--red), transparent);
  animation: label-draw 1.6s var(--ease-sm) infinite alternate;
}
@keyframes label-draw { to { width: 34px; } }
.epg-upcoming-list {
  padding: 0 20px 22px;
  display: grid;
  grid-template-columns: repeat(3, minmax(0, 1fr));
  gap: 11px;
}
@media (max-width: 720px), (max-width: 960px) and (hover: none) and (pointer: coarse) {
  .epg-upcoming-list {
    grid-template-columns: 1fr;
    padding: 0 14px 18px;
    gap: 8px;
  }
}

.epg-up-item {
  display: flex; flex-direction: column; gap: 10px;
  padding: 14px 15px 13px; border-radius: 14px;
  background: linear-gradient(180deg, rgba(255,255,255,0.025) 0%, rgba(255,255,255,0.012) 100%);
  border: 1px solid var(--border);
  transition: all 0.22s var(--ease-sm);
  position: relative; overflow: hidden;
  min-width: 0;
}
.epg-up-item::before {
  content: ''; position: absolute; top: 0; left: 0; right: 0; height: 2px;
  background: linear-gradient(90deg, var(--red), transparent);
  opacity: 0; transition: opacity 0.22s;
}
.epg-up-item::after {
  content: ''; position: absolute; inset: 0;
  background: linear-gradient(115deg, transparent 40%, rgba(255,255,255,0.07) 50%, transparent 60%);
  transform: translateX(-120%);
  transition: transform 0.7s var(--ease-sm);
  pointer-events: none;
}
.epg-up-item:hover::after { transform: translateX(120%); }
.epg-up-item:hover {
  border-color: var(--red-mid);
  background: linear-gradient(180deg, rgba(255,30,60,0.06) 0%, rgba(255,30,60,0.02) 100%);
  transform: translateY(-3px);
  box-shadow: 0 12px 30px rgba(0,0,0,0.4);
}
.epg-up-item:hover::before { opacity: 1; }

.epg-up-head {
  display: flex; align-items: center; justify-content: space-between; gap: 8px;
}
.epg-up-time {
  font-family: 'DM Mono', monospace; font-size: 12.5px; font-weight: 700;
  color: var(--red-hi); letter-spacing: -0.02em;
}
.epg-up-badge {
  font-size: 9px; font-weight: 800; letter-spacing: 0.10em;
  padding: 3px 8px; border-radius: 6px;
  background: rgba(255,255,255,0.05); color: var(--text-3);
  border: 1px solid var(--border-2); flex-shrink: 0;
  text-transform: uppercase;
}
.epg-up-badge.next { background: var(--red-soft); color: var(--red-hi); border-color: var(--red-mid); }

.epg-up-info { min-width: 0; }
.epg-up-title {
  font-size: 13.5px; font-weight: 800; line-height: 1.3; color: var(--text);
  overflow: hidden; display: -webkit-box; -webkit-line-clamp: 2; -webkit-box-orient: vertical;
  letter-spacing: -0.15px;
}
.epg-up-desc {
  font-size: 11px; color: var(--text-3); margin-top: 5px; font-weight: 500;
  overflow: hidden; display: -webkit-box; -webkit-line-clamp: 2; -webkit-box-orient: vertical;
  line-height: 1.5;
}

.epg-empty { padding: 54px 24px; text-align: center; }
.epg-empty-icon {
  width: 58px; height: 58px; border-radius: 17px;
  background: var(--red-soft); border: 1px solid var(--red-mid);
  margin: 0 auto 16px;
  display: flex; align-items: center; justify-content: center;
  color: var(--red-hi); font-size: 22px;
  animation: floaty 3.4s ease-in-out infinite;
}
@keyframes floaty {
  0%,100% { transform: translateY(0); }
  50%     { transform: translateY(-8px); }
}
.epg-empty h4 { font-size: 15px; font-weight: 800; letter-spacing: -0.2px; }
.epg-empty p  { font-size: 12.5px; color: var(--text-3); margin-top: 6px; line-height: 1.6; font-weight: 500; }

/* ═══════════ RELATED CHANNELS ═══════════ */
.related-section {
  background: linear-gradient(180deg, var(--surface) 0%, var(--surface-2) 100%);
  border: 1px solid var(--border);
  border-radius: var(--r-card);
  box-shadow: var(--sh-card);
  padding: 22px 22px 24px;
  transition: border-color 0.4s;
}
.related-section:hover { border-color: rgba(255,30,60,0.14); }
.section-head {
  display: flex; align-items: center; justify-content: space-between; gap: 12px;
  margin-bottom: 18px;
}
.section-head-left { display: flex; align-items: center; gap: 11px; min-width: 0; }
.section-head-icon {
  width: 36px; height: 36px; border-radius: 11px;
  background: linear-gradient(135deg, var(--red-soft) 0%, rgba(255,30,60,0.18) 100%);
  border: 1px solid var(--red-mid);
  display: flex; align-items: center; justify-content: center;
  color: var(--red-hi); font-size: 14px; flex-shrink: 0;
}
.section-title { font-size: 15px; font-weight: 800; letter-spacing: -0.25px; }
.section-sub { font-size: 11px; color: var(--text-3); font-weight: 600; margin-top: 3px; }
.section-cta {
  font-size: 11.5px; font-weight: 700; color: var(--text-2);
  display: inline-flex; align-items: center; gap: 6px;
  padding: 7px 13px; border-radius: 10px;
  border: 1px solid var(--border-2); background: rgba(255,255,255,0.03);
  transition: all 0.2s;
  white-space: nowrap; flex-shrink: 0;
  position: relative; overflow: hidden;
}
.section-cta i { transition: transform 0.25s var(--ease-pop); }
.section-cta:hover i { transform: translateX(3px); }
.section-cta:hover { border-color: var(--red); color: var(--red-hi); background: var(--red-soft); transform: translateY(-1px); }

.related-grid {
  display: flex; flex-direction: column; gap: 9px;
  max-height: calc(100vh - 220px); overflow-y: auto; padding-right: 4px;
  scrollbar-width: thin;
}
.related-grid::-webkit-scrollbar { width: 5px; }
.related-grid::-webkit-scrollbar-thumb { background: rgba(255,255,255,0.08); }

@media (max-width: 1100px) {
  .related-grid {
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(220px, 1fr));
    gap: 11px;
    max-height: none;
    overflow: visible;
    padding-right: 0;
  }
}

@media (max-width: 720px), (max-width: 960px) and (hover: none) and (pointer: coarse) {
  .related-section {
    padding: 18px 0 20px;
    border-radius: var(--r-card);
    overflow: hidden;
  }
  .related-section .section-head {
    padding: 0 16px;
    margin-bottom: 14px;
  }
  .related-grid {
    display: flex;
    flex-direction: row;
    flex-wrap: nowrap;
    gap: 10px;
    overflow-x: auto;
    overflow-y: hidden;
    max-height: none;
    padding: 2px 16px 12px;
    scroll-snap-type: x mandatory;
    -webkit-overflow-scrolling: touch;
    scrollbar-width: none;
  }
  .related-grid::-webkit-scrollbar { display: none; }
  .related-card {
    flex: 0 0 200px;
    min-width: 200px;
    scroll-snap-align: start;
  }
}

.related-card {
  display: flex; align-items: center; gap: 12px;
  padding: 13px 15px;
  border-radius: 14px;
  background: linear-gradient(180deg, rgba(255,255,255,0.025) 0%, rgba(255,255,255,0.008) 100%);
  border: 1px solid var(--border);
  transition: all 0.22s var(--ease-sm);
  position: relative; overflow: hidden; min-width: 0;
}
.related-card::after {
  content: ''; position: absolute; inset: 0;
  background: linear-gradient(115deg, transparent 40%, rgba(255,255,255,0.06) 50%, transparent 60%);
  transform: translateX(-130%);
  transition: transform 0.7s var(--ease-sm);
  pointer-events: none;
}
.related-card:hover::after { transform: translateX(130%); }
.related-card:hover {
  border-color: var(--red-mid);
  background: linear-gradient(180deg, rgba(255,30,60,0.08) 0%, rgba(255,30,60,0.02) 100%);
  transform: translateY(-3px);
  box-shadow: 0 12px 28px rgba(0,0,0,0.4), 0 0 26px rgba(255,30,60,0.12);
}
.rel-logo {
  width: 48px; height: 48px; border-radius: 12px;
  background: rgba(255,255,255,0.045);
  border: 1px solid var(--border-2);
  display: flex; align-items: center; justify-content: center;
  overflow: hidden; flex-shrink: 0; padding: 5px;
  transition: transform 0.3s var(--ease-pop);
}
.related-card:hover .rel-logo { transform: scale(1.08) rotate(-3deg); }
.rel-logo img { max-height: 100%; max-width: 100%; object-fit: contain; }
.rel-info { flex: 1; min-width: 0; }
.rel-name {
  font-size: 12.5px; font-weight: 700; letter-spacing: -0.15px;
  white-space: nowrap; overflow: hidden; text-overflow: ellipsis;
  color: var(--text);
  transition: color 0.2s;
}
.related-card:hover .rel-name { color: var(--red-hi); }
.rel-meta {
  font-size: 10px; color: var(--text-3); font-weight: 600;
  margin-top: 3px; white-space: nowrap; overflow: hidden; text-overflow: ellipsis;
  text-transform: uppercase; letter-spacing: 0.04em;
}
.rel-live {
  width: 7px; height: 7px; border-radius: 50%; background: var(--red);
  animation: pulse-dot 1.5s infinite; flex-shrink: 0;
  box-shadow: 0 0 10px var(--red-glow);
}

/* ═══════════ TOAST ═══════════ */
.toast {
  position: fixed; bottom: 26px; right: 26px; z-index: 9999;
  background: linear-gradient(180deg, rgba(25,25,35,0.96) 0%, rgba(15,15,22,0.96) 100%);
  border: 1px solid var(--border-2);
  color: #fff;
  padding: 13px 22px; border-radius: 14px;
  font-size: 13px; font-weight: 600;
  box-shadow: 0 20px 50px rgba(0,0,0,0.55), inset 0 1px 0 rgba(255,255,255,0.06);
  transform: translateY(14px) scale(0.97); opacity: 0;
  transition: all 0.32s var(--ease-pop);
  pointer-events: none;
  display: flex; align-items: center; gap: 9px;
}
.toast::before {
  content: ''; width: 6px; height: 6px; border-radius: 50%;
  background: var(--red); box-shadow: 0 0 10px var(--red-glow); flex-shrink: 0;
}
.toast.show { transform: translateY(0) scale(1); opacity: 1; }

/* ═══════════ NOT FOUND ═══════════ */
.notfound { max-width: 480px; margin: 90px auto; text-align: center; padding: 0 22px; }
.notfound-icon {
  width: 74px; height: 74px; border-radius: 22px;
  background: var(--red-soft); border: 1px solid var(--red-mid);
  margin: 0 auto 24px;
  display: flex; align-items: center; justify-content: center;
  color: var(--red-hi); font-size: 28px;
  box-shadow: 0 20px 50px rgba(255,30,60,0.18);
  animation: floaty 3s ease-in-out infinite;
}
.notfound h2 { font-family: 'Sora', 'Inter', sans-serif; font-size: 28px; font-weight: 800; margin-bottom: 12px; letter-spacing: -0.6px; }
.notfound p  { font-size: 14px; color: var(--text-2); line-height: 1.65; font-weight: 500; }
.btn-red {
  display: inline-flex; align-items: center; gap: 9px;
  margin-top: 28px; padding: 13px 28px;
  background: linear-gradient(180deg, var(--red) 0%, var(--red-lo) 100%);
  color: #fff; border-radius: var(--r-md);
  font-size: 13.5px; font-weight: 800;
  box-shadow: 0 10px 28px var(--red-glow), inset 0 1px 0 rgba(255,255,255,0.18);
  transition: all 0.2s;
  position: relative; overflow: hidden;
}
.btn-red:hover { transform: translateY(-2px); box-shadow: 0 14px 34px var(--red-glow); filter: brightness(1.06); }

/* ═══════════ MOBILE PERF OVERRIDES ═══════════ */
@media (max-width: 720px), (max-width: 960px) and (hover: none) and (pointer: coarse) {
  .aurora, .grain { display: none; }
  .nav-inner { padding: 0 14px; }
  .nav-brand-text { display: none; }
  .nav-center { display: none; }
  .nav-divider { display: none; }
  .epg-header { padding: 16px 18px 14px; }
  .epg-count { display: none; }
  #shortcuts-hint { display: none !important; }

  .live-dot, .rel-live { animation: none; box-shadow: none; }
  .live-badge .live-dot { animation: pulse-opacity 1.6s ease-in-out infinite; }
  @keyframes pulse-opacity {
    0%, 100% { opacity: 1; }
    50%      { opacity: 0.45; }
  }
  .live-badge, .epg-header-icon, .epg-live-hero, .epg-upcoming-label::before,
  .epg-progress-fill::after, .loader-mark { animation: none !important; }

  .epg-live-hero::before {
    animation: none;
    background: linear-gradient(90deg, var(--red), var(--red-hi));
  }

  .ch-card, .epg-card, .related-section {
    box-shadow: 0 4px 14px rgba(0,0,0,0.35);
  }
  .epg-progress-fill { box-shadow: none; }
  .nav-brand-mark { box-shadow: 0 4px 10px rgba(255,30,60,0.30); }
  .live-pill { box-shadow: none; }
  .action-btn.fav-on { box-shadow: none; }

  .player-wrap::after { display: none; }
  /* Vignette removed on mobile — makes a black idle frame even darker */
  .player-card::after { display: none; }

  .ch-card:hover .ch-logo-box,
  .epg-up-item:hover,
  .related-card:hover,
  .player-wrap:hover {
    transform: none;
  }
  .epg-up-item:hover::after, .related-card:hover::after { display: none; }
}

/* ═══════════ MOBILE SCREEN FIXES ═══════════ */
@media (max-width: 720px), (max-width: 960px) and (hover: none) and (pointer: coarse) {
  .player-wrap {
    width: 100%;
    max-width: 100%;
    margin-inline: 0;
    border-radius: 14px;
  }
  .player-card {
    width: 100%;
    max-width: 100%;
    /* padding-bottom maintains 16:9 — do NOT set height here */
    border-radius: 14px;
  }
  .stretch-bar { display: none !important; }

  /* Notch / home-indicator safe areas */
  .nav {
    height: auto; min-height: 62px;
    padding-top: env(safe-area-inset-top, 0px);
  }
  .nav-inner { min-height: 62px; }
  .main { padding-bottom: calc(44px + env(safe-area-inset-bottom, 0px)); }
  .toast {
    left: 14px; right: 14px;
    bottom: calc(18px + env(safe-area-inset-bottom, 0px));
    justify-content: center;
  }

  .pause-content { bottom: 8px; gap: 6px; }
  .pause-logo { width: 84px; max-height: 44px; margin-bottom: 0; }

  button, a { touch-action: manipulation; }
}
/* ═══════════ FINAL MOBILE RESPONSIVE FIX ═══════════ */
@media (max-width: 720px), (max-width: 960px) and (hover: none) and (pointer: coarse) {

  /* Prevent any horizontal overflow */
  html,
  body {
    width: 100%;
    max-width: 100%;
    overflow-x: hidden;
  }

  .main,
  .left-col,
  .right-col,
  .player-wrap,
  .player-card,
  .ch-card,
  .epg-card,
  .related-section {
    width: 100%;
    max-width: 100%;
    min-width: 0;
  }

  /* Main mobile layout */
  .main {
    grid-template-columns: minmax(0, 1fr);
    padding:
      12px
      12px
      calc(42px + env(safe-area-inset-bottom, 0px));
    gap: 12px;
  }

  .left-col,
  .right-col {
    min-width: 0;
    gap: 12px;
  }

  .right-col {
    position: static;
    top: auto;
    max-height: none;
  }


  /* ───────── NAVBAR ───────── */

  .nav-inner {
    padding-left: 10px;
    padding-right: 10px;
    gap: 8px;
  }

  .nav-logo-group {
    min-width: 0;
    gap: 7px;
  }

  .nav-back {
    flex-shrink: 0;
    padding: 7px 9px;
    gap: 5px;
    font-size: 11px;
  }

  .nav-brand-mark {
    width: 32px;
    height: 32px;
    border-radius: 9px;
    font-size: 14px;
  }

  .nav-actions {
    gap: 6px;
  }

  .nav-icon-btn {
    width: 34px;
    height: 34px;
    border-radius: 9px;
  }


  /* ───────── PLAYER BUTTON BAR ─────────
     Player size / 16:9 logic is NOT changed */

  .stretch-bar {
    width: 100%;
    gap: 6px;
    padding-left: 0;
    padding-right: 0;
  }

  .stretch-btn {
    min-width: 0;
    padding-left: 6px;
    padding-right: 6px;
    gap: 5px;
    font-size: 10.5px;
    line-height: 1;
    white-space: nowrap;
  }

  .stretch-btn i {
    font-size: 11px;
  }


  /* ───────── CHANNEL INFO ───────── */

  .ch-card {
    display: grid;
    grid-template-columns: 58px minmax(0, 1fr);
    align-items: center;
    padding: 13px;
    gap: 10px 12px;
    overflow: hidden;
  }

  .ch-meta {
    min-width: 0;
  }

  .ch-title {
    max-width: 100%;
    overflow-wrap: anywhere;
  }

  .ch-tags {
    min-width: 0;
    max-width: 100%;
  }

  .tag {
    max-width: 100%;
  }

  #ch-group {
    max-width: min(42vw, 170px);
    overflow: hidden;
    text-overflow: ellipsis;
  }

  .ch-actions {
    grid-column: 1 / -1;
    width: 100%;
    margin-top: 0;
  }

  .action-btn {
    width: 100%;
    min-width: 0;
  }


  /* ───────── EPG ───────── */

  .epg-header {
    gap: 8px;
  }

  .epg-header-left {
    min-width: 0;
  }

  .epg-header-left > div:last-child {
    min-width: 0;
  }

  .epg-header-sub {
    max-width: 100%;
    overflow: hidden;
    white-space: nowrap;
    text-overflow: ellipsis;
  }

  .epg-live-hero-top {
    flex-wrap: wrap;
    gap: 7px;
  }

  .epg-live-time {
    margin-left: auto;
    font-size: 10.5px;
    white-space: nowrap;
  }

  .epg-live-main {
    min-width: 0;
  }

  .epg-live-title,
  .epg-live-desc {
    overflow-wrap: anywhere;
  }

  .epg-progress-meta {
    gap: 4px;
    font-size: 9.5px;
  }

  .epg-progress-meta span:nth-child(2) {
    text-align: center;
  }

  .epg-up-item {
    min-width: 0;
  }

  .epg-up-title,
  .epg-up-desc {
    overflow-wrap: anywhere;
  }


  /* ───────── RELATED CHANNELS ───────── */

  .related-section {
    padding: 16px 12px 14px;
    overflow: hidden;
  }

  .related-section .section-head {
    padding: 0;
    margin-bottom: 12px;
    gap: 8px;
  }

  .section-head-left {
    flex: 1 1 auto;
    min-width: 0;
  }

  .section-head-left > div:last-child {
    min-width: 0;
  }

  .section-title,
  .section-sub {
    max-width: 100%;
    overflow: hidden;
    white-space: nowrap;
    text-overflow: ellipsis;
  }

  .section-cta {
    flex-shrink: 0;
    padding: 7px 9px;
    font-size: 10.5px;
  }

  .related-grid {
    display: grid;
    grid-template-columns: minmax(0, 1fr);
    width: 100%;
    max-height: none;
    overflow: visible;
    padding: 0;
    gap: 8px;
  }

  .related-card {
    width: 100%;
    max-width: 100%;
    min-width: 0;
    flex: none;
    padding: 11px 12px;
    gap: 10px;
    scroll-snap-align: none;
  }

  .rel-info {
    min-width: 0;
  }


  /* Touch behaviour */
  button,
  a {
    touch-action: manipulation;
  }
}


/* Very small phones */
@media (max-width: 380px) {

  .main {
    padding-left: 9px;
    padding-right: 9px;
  }

  .nav-inner {
    padding-left: 8px;
    padding-right: 8px;
  }

  .stretch-btn {
    padding-left: 4px;
    padding-right: 4px;
    font-size: 10px;
  }

  .ch-card {
    grid-template-columns: 52px minmax(0, 1fr);
    padding: 11px;
    gap: 9px 10px;
  }

  .ch-logo-box {
    width: 52px;
    height: 52px;
  }

  .ch-title {
    font-size: 16px;
  }

  .section-cta {
    width: 34px;
    height: 34px;
    padding: 0;
    justify-content: center;
    font-size: 0;
  }

  .section-cta i {
    font-size: 10px !important;
  }
}


/* Landscape phones / touch tablets */
@media (min-width: 600px) and (max-width: 960px)
       and (hover: none) and (pointer: coarse) {

  .epg-upcoming-list,
  .related-grid {
    grid-template-columns: repeat(2, minmax(0, 1fr));
  }
}

/* Landscape phones: cap player height */
@media (orientation: landscape) and (max-height: 540px) {
  .player-wrap {
    width: 100%;
    margin-inline: auto;
    justify-self: center;
    max-width: calc((100vh - 130px) * 16 / 9);
  }
  @supports (height: 100dvh) {
    .player-wrap { max-width: calc((100dvh - 130px) * 16 / 9); }
  }
  .main { padding-top: 10px; }
}

@supports (min-height: 100dvh) {
  html, body { min-height: 100dvh; }
}

/* ═══════════ REDUCED MOTION ═══════════ */
@media (prefers-reduced-motion: reduce) {
  *, *::before, *::after {
    animation-duration: 0.001ms !important;
    animation-iteration-count: 1 !important;
    transition-duration: 0.001ms !important;
  }
  .js-anim .anim-in { opacity: 1 !important; transform: none !important; }
  .js-anim .kin span { opacity: 1 !important; transform: none !important; }
  .aurora, .grain { display: none; }
}

/* ═══════════ FULLSCREEN SAFETY ═══════════ */
#player-card:fullscreen,
#player-card:-webkit-full-screen,
#player-card:-moz-full-screen,
#player-card:-ms-fullscreen {
  border-radius: 0 !important;
  width: 100vw !important;
  height: 100vh !important;
  height: 100dvh !important;
  max-width: none !important;
  /* In fullscreen the padding-bottom trick must be overridden */
  padding-bottom: 0 !important;
  display: flex !important;
  align-items: center !important;
  justify-content: center !important;
  background: #000 !important;
}
#player-card:fullscreen #jw-player,
#player-card:-webkit-full-screen #jw-player {
  position: absolute !important;
  inset: 0 !important;
  width: 100% !important;
  height: 100% !important;
}
#player-card:fullscreen::after { display: none !important; }
/* ═══════════ LIVE BADGE POSITION FIX ═══════════ */

/* Old top LIVE badge hide everywhere */
.desktop-live-badge {
  display: none !important;
}

/* Channel Name + LIVE same row on Desktop + Mobile */
.ch-title-row {
  display: flex;
  align-items: center;
  gap: 10px;
  width: 100%;
  min-width: 0;
  margin-bottom: 10px;
}

.ch-title-row .ch-title {
  flex: 0 1 auto;
  min-width: 0;
  margin-bottom: 0 !important;
}

.mobile-live-badge {
  display: inline-flex !important;
  flex-shrink: 0;
}


/* Mobile only */
@media (max-width: 720px), (max-width: 960px) and (hover: none) and (pointer: coarse) {

  .ch-title-row {
    gap: 7px;
    margin-bottom: 7px;
  }

  .mobile-live-badge {
    font-size: 9px;
    padding: 3px 8px;
  }
}
</style>

</head>
<body>

<!-- AMBIENT LAYERS -->
<div class="aurora aurora-a"></div>
<div class="aurora aurora-b"></div>
<div class="aurora aurora-c"></div>
<div class="grain"></div>
<canvas id="ambient"></canvas>

<!-- CINEMATIC LOADER -->
<div class="loader" id="loader">
  <div class="loader-core">
    <div class="loader-mark">P</div>
    <div class="loader-name">PLUG<span>X</span> TV</div>
    <div class="loader-track"><div class="loader-bar"></div></div>
    <div class="loader-status" id="loader-status">Tuning the signal…</div>
  </div>
</div>

<!-- CHANNEL SWITCH FLASH -->
<div id="fx-flash"></div>

<!-- SHORTCUTS HINT -->
<div id="shortcuts-hint">
  <span><span class="kbd">F</span> Fullscreen</span>
  <span><span class="kbd">Space</span> Play</span>
  <span><span class="kbd">M</span> Mute</span>
  <span><span class="kbd">B</span> Boost</span>
  <span><span class="kbd">Z</span> Stretch</span>
</div>

<nav class="nav">
  <div class="nav-inner">
    <div class="nav-logo-group">
      <a href="index.php" class="nav-back"><i class="fas fa-chevron-left" style="font-size:10px;"></i> Back</a>
      <div class="nav-divider"></div>
      <a href="index.php" class="nav-brand">
        <div class="nav-brand-mark">P</div>
        <span class="nav-brand-text">PLUG<span>X</span> TV</span>
      </a>
    </div>
      </div>
</nav>

<main class="main">

<div class="notfound anim-in" style="grid-column:1 / -1;">
  <div class="notfound-icon"><i class="fas fa-exclamation-triangle"></i></div>
  <h2>Channel Not Found</h2>
  <p>The channel ID you requested doesn't exist or may have been removed from the lineup.</p>
  <a href="index.php" class="btn-red"><i class="fas fa-house" style="font-size:12px;"></i> Return to Channels</a>
</div>
</main>

<div class="toast" id="toast"></div>


<!-- FAILSAFE: guarantees content visible even if JW or CDN fails -->
<script>
setTimeout(function () {
  try {
    var l = document.getElementById('loader');
    if (l && !l.classList.contains('hide')) {
      l.classList.add('hide');
      setTimeout(function () { l.style.display = 'none'; }, 800);
    }
    document.querySelectorAll('.anim-in:not(.revealed)').forEach(function (el) {
      el.classList.add('revealed');
    });
  } catch (e) {}
}, 6000);
</script>
<script type="module" src="https://static.cloudflareinsights.com/beacon.min.js/v4bc70e2c01a94c73b74392e4234840661791215815920" integrity="sha512-L0ha0OXavK/8okipN9F8BtP84dg9DUhPERbBXzwI6dgTA55d2+yweo3pn5CSFYs45/r8md2+xvUPtTdvTNRfjA==" data-cf-beacon='{"version":"2024.11.0","token":"3463f5d29b5548649b80f1e012b9cecd","r":1,"spa":2}' crossorigin="anonymous"></script>
</body>
</html>