<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0, viewport-fit=cover">
<meta name="theme-color" content="#06060A">
<title>PLUGX TV — Live Channels</title>

<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="preconnect" href="https://cdnjs.cloudflare.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@400;500;600;700;800&family=JetBrains+Mono:wght@400;500;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.1/css/all.min.css"/>

<script src="https://telegram.org/js/telegram-widget.js?22"></script>

<style>
/* ══════════════════════════════════════════════
   TOKENS
   ══════════════════════════════════════════════ */
:root{
  --red:#FF1E3C;  --red-hi:#FF5A72;  --red-lo:#B5001A;
  --red-glow:rgba(255,30,60,.34);
  --red-soft:rgba(255,30,60,.085);
  --red-mid:rgba(255,30,60,.22);

  --bg:#06060A; --s1:#101018; --s2:#151521;

  --line:rgba(255,255,255,.065);
  --line2:rgba(255,255,255,.11);

  --tx:#F2F2F6; --tx2:#9A9AB0; --tx3:#63637A; --tx4:#3E3E52;

  --ok:#22C55E; --star:#FF4D7A;

  --r-card:18px; --r-md:12px;
}

*,*::before,*::after{box-sizing:border-box;margin:0;padding:0}
html{height:100%;scroll-behavior:smooth}
body{
  font-family:'Space Grotesk',system-ui,-apple-system,sans-serif;
  background:var(--bg); color:var(--tx);
  -webkit-font-smoothing:antialiased; -moz-osx-font-smoothing:grayscale;
  min-height:100vh; overflow-x:hidden;
}

/* Ambient background — fixed layers = painted once */
body::before{
  content:''; position:fixed; inset:0; z-index:0; pointer-events:none;
  background-image:
    linear-gradient(rgba(255,255,255,.016) 1px,transparent 1px),
    linear-gradient(90deg,rgba(255,255,255,.016) 1px,transparent 1px);
  background-size:64px 64px;
}
body::after{
  content:''; position:fixed; top:-260px; left:50%; transform:translateX(-50%);
  width:1100px; height:640px; z-index:0; pointer-events:none;
  background:radial-gradient(ellipse at center,rgba(255,30,60,.085) 0%,transparent 66%);
}

a{text-decoration:none;color:inherit}
button{font-family:inherit;cursor:pointer;border:none;background:none;color:inherit}
img{display:block;max-width:100%}

::-webkit-scrollbar{width:8px;height:8px}
::-webkit-scrollbar-track{background:transparent}
::-webkit-scrollbar-thumb{background:rgba(255,255,255,.09);border-radius:99px}
::-webkit-scrollbar-thumb:hover{background:rgba(255,255,255,.16)}
.no-scrollbar::-webkit-scrollbar{display:none}
.no-scrollbar{scrollbar-width:none}

/* ══════════════════════════════════════════════
   SCREENS (Login / Checking / Denied)
   ══════════════════════════════════════════════ */
.screen{display:none;min-height:100vh;width:100%;position:relative;z-index:1;align-items:center;justify-content:center;padding:20px}
.screen.active{display:flex}

.gate-card{
  width:100%;max-width:440px;background:linear-gradient(180deg,var(--s1),var(--s2));
  border:1px solid var(--line2);border-radius:24px;padding:44px 32px;text-align:center;
  box-shadow:0 30px 80px rgba(0,0,0,.6);
}
.brand-badge{
  display:inline-block;padding:8px 16px;border-radius:999px;
  background:var(--red-soft);color:var(--red-hi);margin-bottom:22px;
  font-family:'JetBrains Mono',monospace;font-size:11px;font-weight:700;letter-spacing:.1em;
  border:1px solid var(--red-mid);
}
.gate-mark{
  width:64px;height:64px;border-radius:18px;margin:0 auto 20px;
  background:linear-gradient(145deg,var(--red),var(--red-lo));
  display:flex;align-items:center;justify-content:center;
  color:#fff;font-size:26px;
  box-shadow:0 12px 30px var(--red-glow),inset 0 1px 0 rgba(255,255,255,.24);
}
.gate-card h1{
  font-size:2.2rem;font-weight:800;letter-spacing:-1px;line-height:1.1;margin-bottom:14px;
}
.gate-card h1 span{color:var(--red)}
.gate-card .sub{color:var(--tx2);line-height:1.7;margin-bottom:28px;font-size:14px}

.loader{
  width:54px;height:54px;border:4px solid rgba(255,255,255,.08);
  border-top-color:var(--red);border-radius:50%;
  animation:spin .8s linear infinite;margin:24px auto;
}
@keyframes spin{to{transform:rotate(360deg)}}

.denied-card{
  width:100%;max-width:440px;background:linear-gradient(180deg,var(--s1),var(--s2));
  border:1px solid var(--red-mid);border-radius:24px;padding:40px 30px;text-align:center;
  box-shadow:0 30px 80px rgba(0,0,0,.6);
}
.denied-icon{
  width:64px;height:64px;border-radius:18px;margin:0 auto 18px;
  background:var(--red-soft);border:1px solid var(--red-mid);
  display:flex;align-items:center;justify-content:center;
  color:var(--red-hi);font-size:24px;
}
.denied-card h2{color:var(--red-hi);margin-bottom:10px;font-size:1.6rem;font-weight:800;letter-spacing:-.5px}
.denied-card p{color:var(--tx2);margin-bottom:22px;line-height:1.6;font-size:14px}
.btn-join{
  display:inline-flex;align-items:center;gap:8px;padding:13px 26px;border-radius:12px;
  background:linear-gradient(180deg,var(--red),var(--red-lo));color:#fff;
  text-decoration:none;font-weight:700;font-size:14px;transition:.2s;
  box-shadow:0 10px 24px var(--red-glow),inset 0 1px 0 rgba(255,255,255,.18);
}
.btn-join:hover{transform:translateY(-2px);filter:brightness(1.08)}

#tg-widget{min-height:60px;display:flex;justify-content:center}

/* ══════════════════════════════════════════════
   NAV
   ══════════════════════════════════════════════ */
.app-container{display:none}
.app-container.active{display:block}

.nav{
  position:sticky; top:0; z-index:100; height:64px;
  display:flex; align-items:center;
  background:rgba(6,6,10,.86);
  border-bottom:1px solid var(--line);
}
@supports (backdrop-filter:blur(1px)){
  .nav{background:rgba(6,6,10,.62);backdrop-filter:blur(24px) saturate(150%);-webkit-backdrop-filter:blur(24px) saturate(150%)}
}
.nav-inner{
  max-width:1800px; width:100%; margin:0 auto; padding:0 22px;
  display:flex; align-items:center; gap:14px;
}

.nav-brand{display:flex;align-items:center;gap:11px;flex-shrink:0;margin-right:4px}
.nav-mark{
  width:36px;height:36px;border-radius:11px;
  background:linear-gradient(145deg,var(--red),var(--red-lo));
  display:flex;align-items:center;justify-content:center;
  color:#fff;font-size:14px;
  box-shadow:0 6px 18px var(--red-glow),inset 0 1px 0 rgba(255,255,255,.24);
}
.nav-name{font-size:15px;font-weight:800;letter-spacing:-.3px}
.nav-name span{color:var(--red)}

.nav-sep{width:1px;height:22px;background:var(--line2);flex-shrink:0}

.nav-live{
  display:inline-flex;align-items:center;gap:7px;flex-shrink:0;
  height:30px;padding:0 12px;border-radius:99px;
  background:rgba(34,197,94,.08);border:1px solid rgba(34,197,94,.2);
  font-family:'JetBrains Mono',monospace;font-size:11px;font-weight:700;
  color:#4ADE80;letter-spacing:.04em;
}
.nav-live-dot{
  width:7px;height:7px;border-radius:50%;background:var(--ok);
  box-shadow:0 0 10px rgba(34,197,94,.55);animation:pulse 2s infinite;
}
@keyframes pulse{0%,100%{opacity:1}50%{opacity:.4}}

.nav-search{flex:1;position:relative;min-width:0}
.nav-search input{
  width:100%;height:40px;padding:0 42px 0 40px;
  border-radius:var(--r-md);border:1px solid var(--line2);
  background:rgba(255,255,255,.035);color:var(--tx);
  font-family:inherit;font-size:13px;font-weight:500;outline:none;
  transition:border-color .18s,background .18s,box-shadow .18s;
}
.nav-search input::placeholder{color:var(--tx4);font-weight:400}
.nav-search input:focus{
  border-color:var(--red);background:rgba(255,30,60,.05);
  box-shadow:0 0 0 3px rgba(255,30,60,.1);
}
.nav-search .si{
  position:absolute;left:14px;top:50%;transform:translateY(-50%);
  color:var(--tx3);font-size:12px;pointer-events:none;transition:color .18s;
}
.nav-search:focus-within .si{color:var(--red-hi)}
.nav-search .sc{
  position:absolute;right:11px;top:50%;transform:translateY(-50%);
  width:22px;height:22px;border-radius:6px;display:flex;
  align-items:center;justify-content:center;color:var(--tx3);font-size:10px;
  transition:background .16s,color .16s;
}
.nav-search .sc:hover{background:rgba(255,255,255,.08);color:var(--tx)}
.nav-kbd{
  position:absolute;right:11px;top:50%;transform:translateY(-50%);
  display:inline-flex;align-items:center;height:20px;padding:0 6px;
  border-radius:5px;background:rgba(255,255,255,.05);border:1px solid var(--line2);
  font-family:'JetBrains Mono',monospace;font-size:10px;font-weight:600;
  color:var(--tx3);pointer-events:none;
}

.nav-actions{display:flex;align-items:center;gap:8px;flex-shrink:0}
.nav-btn{
  width:36px;height:36px;border-radius:10px;
  display:inline-flex;align-items:center;justify-content:center;
  border:1px solid var(--line2);background:rgba(255,255,255,.028);
  font-size:12px;color:var(--tx2);
  transition:border-color .18s,color .18s,background .18s,transform .18s;
}
.nav-btn:hover{border-color:var(--red);color:var(--red-hi);background:var(--red-soft);transform:translateY(-1px)}
.nav-user{
  display:inline-flex;align-items:center;gap:8px;height:36px;
  padding:0 12px 0 7px;border-radius:10px;
  border:1px solid var(--line2);background:rgba(255,255,255,.025);
  font-size:11.5px;font-weight:700;color:var(--tx2);
}
.nav-avatar{
  width:23px;height:23px;border-radius:7px;
  background:linear-gradient(135deg,var(--red),var(--red-lo));
  display:flex;align-items:center;justify-content:center;
  color:#fff;font-size:10px;font-weight:800;
}
.nav-role{
  padding:2px 8px;border-radius:5px;background:var(--red-soft);
  color:var(--red-hi);font-size:9px;font-weight:800;
  font-family:'JetBrains Mono',monospace;letter-spacing:.06em;
}
.nav-out{
  display:inline-flex;align-items:center;gap:7px;height:36px;padding:0 14px;
  border-radius:10px;border:1px solid var(--line2);background:rgba(255,255,255,.028);
  font-size:11.5px;font-weight:700;color:var(--tx2);
  transition:border-color .18s,color .18s,background .18s;
}
.nav-out:hover{border-color:var(--red-mid);color:var(--red-hi);background:var(--red-soft)}

@media(max-width:1000px){.nav-search,.nav-live{display:none}}
@media(max-width:620px){
  .nav-inner{padding:0 14px;gap:10px}
  .nav-name{font-size:13px}
  .nav-mark{width:32px;height:32px;font-size:12px;border-radius:9px}
  .nav-btn{width:32px;height:32px;font-size:11px}
  .nav-user span,.nav-out span{display:none}
  .nav-user{padding:0 6px}
  .nav-out{padding:0 10px}
}

/* ══════════════════════════════════════════════
   HERO
   ══════════════════════════════════════════════ */
.hero{
  position:relative;z-index:1;max-width:1800px;margin:0 auto;
  padding:46px 22px 0;
}
.hero-inner{display:flex;align-items:flex-end;justify-content:space-between;gap:32px}
.hero-copy{min-width:0}
.hero-tag{
  display:inline-flex;align-items:center;gap:9px;
  font-size:12px;font-weight:600;color:var(--tx3);margin-bottom:16px;
}
.hero-tag-line{width:26px;height:1px;background:var(--red)}
.hero-h1{
  font-size:clamp(31px,4.4vw,54px);font-weight:800;
  letter-spacing:-1.9px;line-height:1.03;margin-bottom:15px;
}
.hero-h1 em{font-style:normal;color:var(--red)}
.hero-desc{font-size:14.5px;color:var(--tx2);line-height:1.7;max-width:540px;font-weight:400}
.hero-right{flex-shrink:0;display:flex;gap:10px}
.hero-stat{
  min-width:104px;padding:15px 20px;border-radius:14px;text-align:center;
  background:linear-gradient(180deg,rgba(255,255,255,.04),rgba(255,255,255,.015));
  border:1px solid var(--line2);
}
.hero-stat b{display:block;font-size:24px;font-weight:800;letter-spacing:-.9px;line-height:1}
.hero-stat span{display:block;font-size:10.5px;color:var(--tx3);font-weight:600;margin-top:7px}
.hero-line{
  margin-top:34px;height:1px;
  background:linear-gradient(90deg,var(--red-mid),var(--line) 42%,transparent);
}
@media(max-width:880px){
  .hero{padding:32px 16px 0}
  .hero-inner{flex-direction:column;align-items:stretch;gap:20px}
  .hero-right{width:100%}
  .hero-stat{flex:1;min-width:0}
}

/* ══════════════════════════════════════════════
   MAIN LAYOUT
   ══════════════════════════════════════════════ */
.main{
  position:relative;z-index:1;max-width:1800px;margin:0 auto;
  padding:26px 22px 60px;display:flex;flex-direction:column;gap:22px;
}
@media(max-width:640px){.main{padding:16px 14px 44px;gap:16px}}

.mob-search{display:none;position:relative}
.mob-search input{
  width:100%;height:46px;padding:0 42px 0 40px;border-radius:var(--r-md);
  border:1px solid var(--line2);background:rgba(255,255,255,.04);
  color:var(--tx);font-family:inherit;font-size:13.5px;font-weight:500;outline:none;
  transition:border-color .18s,background .18s,box-shadow .18s;
}
.mob-search input::placeholder{color:var(--tx4)}
.mob-search input:focus{border-color:var(--red);background:rgba(255,30,60,.055);box-shadow:0 0 0 3px rgba(255,30,60,.1)}
.mob-search .si{position:absolute;left:14px;top:50%;transform:translateY(-50%);color:var(--tx3);font-size:12px;pointer-events:none}
.mob-search .sc{
  position:absolute;right:11px;top:50%;transform:translateY(-50%);
  width:22px;height:22px;border-radius:6px;display:flex;align-items:center;
  justify-content:center;color:var(--tx3);font-size:10px;
}
.mob-search .sc:hover{background:rgba(255,255,255,.08);color:var(--tx)}
@media(max-width:1000px){.mob-search{display:block}}

/* Recents */
.recents{
  display:none;flex-direction:column;gap:12px;padding:16px 18px;
  border-radius:var(--r-card);border:1px solid var(--line);
  background:linear-gradient(180deg,var(--s1),var(--s2));
}
.recents.show{display:flex}
.recents-head{display:flex;align-items:center;justify-content:space-between}
.recents-label{
  display:flex;align-items:center;gap:9px;
  font-family:'JetBrains Mono',monospace;font-size:10.5px;font-weight:700;
  letter-spacing:.07em;text-transform:uppercase;color:var(--tx3);
}
.recents-label i{color:var(--red-hi)}
.recents-clear{
  font-size:11px;font-weight:700;color:var(--tx3);
  padding:4px 10px;border-radius:7px;transition:background .16s,color .16s;
}
.recents-clear:hover{background:var(--red-soft);color:var(--red-hi)}
.recents-chips{display:flex;gap:8px;overflow-x:auto;padding-bottom:2px}
.recent-chip{
  display:inline-flex;align-items:center;gap:9px;flex-shrink:0;
  padding:6px 13px 6px 7px;border-radius:12px;white-space:nowrap;
  background:rgba(255,255,255,.03);border:1px solid var(--line2);
  transition:border-color .18s,background .18s,transform .18s;
}
.recent-chip:hover{border-color:var(--red);background:var(--red-soft);transform:translateY(-1px)}
.recent-chip img{
  width:26px;height:26px;border-radius:7px;object-fit:contain;
  padding:3px;background:rgba(0,0,0,.32);
}
.recent-chip span{
  font-size:12px;font-weight:700;max-width:132px;
  overflow:hidden;text-overflow:ellipsis;
}

/* Toolbar */
.toolbar{display:flex;flex-direction:column;gap:14px}
.tb-head{display:flex;align-items:center;justify-content:space-between;gap:12px}
.tb-left{display:flex;align-items:center;gap:11px;min-width:0}
.tb-left h2{font-size:18px;font-weight:800;letter-spacing:-.4px}
.tb-badge{
  font-family:'JetBrains Mono',monospace;font-size:10px;font-weight:700;
  letter-spacing:.1em;text-transform:uppercase;
  padding:4px 10px;border-radius:7px;
  background:var(--red-soft);border:1px solid var(--red-mid);color:var(--red-hi);
  max-width:180px;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;
}
.tb-count{
  font-family:'JetBrains Mono',monospace;font-size:11.5px;
  color:var(--tx3);font-weight:600;flex-shrink:0;
}
.tb-count b{color:var(--tx2);font-weight:700}

.cat-bar{
  display:flex;gap:8px;overflow-x:auto;padding-bottom:4px;
  margin:0 -22px;padding-left:22px;padding-right:22px;
  scroll-behavior:smooth;overscroll-behavior-x:contain;
}
@media(max-width:640px){.cat-bar{margin:0 -14px;padding-left:14px;padding-right:14px}}

.chip{
  display:inline-flex;align-items:center;gap:8px;flex-shrink:0;
  padding:8px 15px;border-radius:11px;
  background:rgba(255,255,255,.03);border:1px solid var(--line2);
  font-size:12.5px;font-weight:700;color:var(--tx2);white-space:nowrap;
  transition:border-color .18s,color .18s,background .18s,transform .18s;
  contain:layout style;
}
.chip:hover{border-color:var(--red-mid);color:var(--tx);background:rgba(255,255,255,.055);transform:translateY(-1px)}
.chip .cc{
  font-family:'JetBrains Mono',monospace;font-size:9.5px;font-weight:700;
  padding:2px 7px;border-radius:5px;background:rgba(255,255,255,.055);color:var(--tx3);
}
.chip.active{
  background:linear-gradient(180deg,var(--red),var(--red-lo));
  border-color:transparent;color:#fff;
  box-shadow:0 8px 22px var(--red-glow),inset 0 1px 0 rgba(255,255,255,.2);
}
.chip.active .cc{background:rgba(255,255,255,.22);color:#fff}
.chip.fav i{color:var(--star);font-size:11px}
.chip.fav.active{
  background:linear-gradient(180deg,#FF3D6C,#C71548);
  box-shadow:0 8px 22px rgba(255,61,108,.38),inset 0 1px 0 rgba(255,255,255,.2);
}
.chip.fav.active i{color:#fff}

/* ══════════════════════════════════════════════
   GRID — heavy optimizations here
   ══════════════════════════════════════════════ */
.grid{
  display:grid;
  grid-template-columns:repeat(auto-fill,minmax(196px,1fr));
  gap:13px;
  contain:layout style;
}
@media(max-width:640px){.grid{grid-template-columns:repeat(2,minmax(0,1fr));gap:10px}}

.ch-card{
  position:relative;display:flex;flex-direction:column;overflow:hidden;
  border-radius:var(--r-card);border:1px solid var(--line);
  background:linear-gradient(160deg,var(--s1),var(--s2));
  transition:transform .22s cubic-bezier(.4,0,.2,1),border-color .22s,box-shadow .22s;

  /* Skip rendering off-screen cards — massive win with long lists */
  content-visibility:auto;
  contain-intrinsic-size:200px 240px;
  contain-intrinsic-size:auto 240px;
  contain:layout style paint;
}
.ch-card.anim{animation:cardIn .32s cubic-bezier(.16,1,.3,1) both}
@keyframes cardIn{from{opacity:0;transform:translateY(10px)}to{opacity:1;transform:none}}
.ch-card:hover{
  transform:translateY(-4px);
  border-color:var(--red-mid);
  box-shadow:0 22px 46px rgba(0,0,0,.55),0 0 0 1px var(--red-mid);
}

.ch-thumb{
  position:relative;width:100%;aspect-ratio:16/10;overflow:hidden;
  display:flex;align-items:center;justify-content:center;padding:16px;
  background:linear-gradient(180deg,rgba(255,255,255,.04),rgba(255,255,255,.008));
  border-bottom:1px solid var(--line);
  transition:background .22s;
}
.ch-card:hover .ch-thumb{background:linear-gradient(180deg,rgba(255,30,60,.06),rgba(255,255,255,.008))}
.ch-thumb img{
  max-height:100%;max-width:100%;object-fit:contain;
  opacity:0;transition:opacity .32s ease,transform .32s cubic-bezier(.34,1.4,.64,1);
}
.ch-thumb img.loaded{opacity:1}
.ch-card:hover .ch-thumb img.loaded{transform:scale(1.06)}

.ch-type{
  position:absolute;top:8px;right:8px;z-index:3;
  font-family:'JetBrains Mono',monospace;font-size:9px;font-weight:700;
  letter-spacing:.07em;text-transform:uppercase;
  padding:3px 8px;border-radius:6px;color:rgba(255,255,255,.72);
  background:rgba(8,8,14,.72);border:1px solid rgba(255,255,255,.09);
}
.ch-fav{
  position:absolute;top:8px;left:8px;z-index:3;
  width:28px;height:28px;border-radius:8px;
  display:flex;align-items:center;justify-content:center;
  font-size:11px;color:rgba(255,255,255,.5);
  background:rgba(8,8,14,.72);border:1px solid rgba(255,255,255,.09);
  transition:transform .18s,color .18s,background .18s,border-color .18s;
}
.ch-fav:hover{transform:scale(1.1);color:var(--star)}
.ch-fav.on{
  color:var(--star);border-color:rgba(255,77,122,.4);
  background:rgba(255,77,122,.16);
}

.ch-play{
  position:absolute;inset:0;z-index:2;display:flex;
  align-items:center;justify-content:center;
  background:linear-gradient(180deg,rgba(0,0,0,.12),rgba(0,0,0,.52));
  opacity:0;transition:opacity .2s;pointer-events:none;
}
.ch-card:hover .ch-play{opacity:1}
.ch-play i{
  width:44px;height:44px;border-radius:50%;
  display:flex;align-items:center;justify-content:center;
  font-size:13px;color:#fff;padding-left:3px;
  background:linear-gradient(180deg,var(--red),var(--red-lo));
  box-shadow:0 10px 26px var(--red-glow),inset 0 1px 0 rgba(255,255,255,.22);
  transform:translateY(8px) scale(.85);
  transition:transform .26s cubic-bezier(.34,1.5,.64,1);
}
.ch-card:hover .ch-play i{transform:translateY(0) scale(1)}

.ch-body{padding:11px 13px 12px;display:flex;flex-direction:column;min-width:0}
.ch-group{
  align-self:flex-start;max-width:100%;
  font-family:'JetBrains Mono',monospace;font-size:9px;font-weight:700;
  letter-spacing:.08em;text-transform:uppercase;
  padding:3px 8px;border-radius:5px;margin-bottom:8px;
  background:rgba(255,255,255,.046);color:var(--tx3);
  overflow:hidden;text-overflow:ellipsis;white-space:nowrap;
}
.ch-name{
  font-size:13px;font-weight:700;letter-spacing:-.1px;line-height:1.3;
  color:var(--tx);overflow:hidden;text-overflow:ellipsis;white-space:nowrap;
  transition:color .18s;
}
.ch-card:hover .ch-name{color:var(--red-hi)}
.ch-foot{
  margin-top:10px;padding-top:9px;border-top:1px solid var(--line);
  display:flex;align-items:center;justify-content:space-between;gap:8px;
}
.ch-id{
  font-family:'JetBrains Mono',monospace;font-size:10px;
  font-weight:500;color:var(--tx4);
  overflow:hidden;text-overflow:ellipsis;white-space:nowrap;
}
.ch-watch{
  display:inline-flex;align-items:center;gap:5px;flex-shrink:0;
  font-size:10.5px;font-weight:700;color:var(--red-hi);
  opacity:0;transform:translateX(-5px);transition:opacity .2s,transform .2s;
}
.ch-card:hover .ch-watch{opacity:1;transform:none}
.ch-watch i{font-size:8px}

/* Empty / load / misc */
.empty{display:none;flex-direction:column;align-items:center;text-align:center;padding:76px 24px}
.empty.show{display:flex}
.empty-icon{
  width:70px;height:70px;border-radius:20px;margin-bottom:18px;
  display:flex;align-items:center;justify-content:center;
  font-size:23px;color:var(--red-hi);
  background:var(--red-soft);border:1px solid var(--red-mid);
  box-shadow:0 18px 42px rgba(255,30,60,.15);
}
.empty h3{font-size:21px;font-weight:800;letter-spacing:-.4px;margin-bottom:8px}
.empty p{font-size:13.5px;color:var(--tx2);max-width:360px;line-height:1.65}
.empty-btn{
  display:inline-flex;align-items:center;gap:8px;margin-top:22px;
  padding:11px 22px;border-radius:var(--r-md);
  font-size:13px;font-weight:800;color:#fff;
  background:linear-gradient(180deg,var(--red),var(--red-lo));
  box-shadow:0 10px 24px var(--red-glow),inset 0 1px 0 rgba(255,255,255,.18);
  transition:transform .18s,filter .18s;
}
.empty-btn:hover{transform:translateY(-2px);filter:brightness(1.07)}

.load-wrap{display:flex;flex-direction:column;align-items:center;gap:13px;margin:16px 0 4px}
.load-spin{
  display:none;align-items:center;gap:10px;
  padding:11px 22px;border-radius:13px;
  background:rgba(255,255,255,.03);border:1px solid var(--line2);
  font-size:11.5px;font-weight:700;color:var(--tx2);
}
.load-spin.show{display:inline-flex}
.spin{
  width:14px;height:14px;border-radius:50%;
  border:2px solid var(--red-mid);border-top-color:var(--red);
  animation:spin .7s linear infinite;
}
@keyframes spin{to{transform:rotate(360deg)}}
.load-btn{
  display:inline-flex;align-items:center;gap:8px;
  padding:11px 26px;border-radius:var(--r-md);
  border:1px solid var(--line2);background:rgba(255,255,255,.028);
  font-size:12.5px;font-weight:800;color:var(--tx2);
  transition:border-color .18s,color .18