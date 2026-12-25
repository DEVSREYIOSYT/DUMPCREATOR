# -*- coding: utf-8 -*-
"""Entrada con key (principal), generador con licencia y panel admin oculto.

Modelo de datos en Realtime Database (keys/<KEY>):
  days, max (1-3 dispositivos), label, created (ms), paused (bool),
  devices {uid: ms}, activatedAt (ms), expires (ms), restante (ms, solo si está pausada),
  usedBy (solo claves del formato anterior).
"""

SHELL_HTML = r"""<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="color-scheme" content="dark">
<title>FORJA DRAKENX7</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Orbitron:wght@600;800&family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
<style>
:root{--bg:#05070d;--s:rgba(14,22,40,.74);--s2:#0a1222;--line:rgba(0,229,255,.2);--bd:#1d2c4d;--a:#00e5ff;--t:#e8f1ff;--m:#8ea3c7;--er:#ef4444;--warn:#f59e0b;--ok:#22c55e;color-scheme:dark}
*{box-sizing:border-box}
html,body{margin:0;min-height:100%;background:var(--bg);color:var(--t);font-family:Inter,system-ui,sans-serif;-webkit-text-size-adjust:100%}
.bg{position:fixed;inset:0;z-index:-1;background:radial-gradient(900px 520px at 10% -10%,#0b3b5c66,transparent 60%),radial-gradient(800px 600px at 110% 10%,#3b1d7a66,transparent 60%),#05070d;overflow:hidden}
.bg:before{content:"";position:absolute;inset:-50%;background-image:linear-gradient(rgba(0,229,255,.07) 1px,transparent 1px),linear-gradient(90deg,rgba(0,229,255,.07) 1px,transparent 1px);background-size:44px 44px;transform:perspective(600px) rotateX(62deg);animation:grid 14s linear infinite;mask-image:linear-gradient(transparent,#000 40%)}
@keyframes grid{to{transform:perspective(600px) rotateX(62deg) translateY(44px)}}
.hide{display:none!important}
svg.i{width:20px;height:20px;fill:none;stroke:currentColor;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round;flex:none}
h1,h2,h3{font-family:Orbitron,Inter,sans-serif;letter-spacing:.5px;margin:0}
.glass{background:var(--s);border:1px solid var(--line);border-radius:20px;backdrop-filter:blur(14px);box-shadow:0 20px 60px -20px #000,inset 0 1px 0 #ffffff0d}
.btn{display:inline-flex;align-items:center;gap:8px;justify-content:center;border:0;border-radius:14px;padding:12px 18px;font:600 14px Inter;color:#031018;background:linear-gradient(135deg,var(--a),#38bdf8);cursor:pointer;box-shadow:0 8px 24px -8px #00e5ff99;transition:.2s;white-space:nowrap}
.btn:hover{transform:translateY(-1px);filter:brightness(1.08)}
.btn:disabled{opacity:.6;cursor:wait}
.btn.g{background:transparent;color:var(--a);box-shadow:inset 0 0 0 1px var(--line)}
input,select,textarea{width:100%;background:#0a1222cc;border:1px solid var(--bd);border-radius:12px;padding:12px 14px;color:var(--t);font:500 16px Inter;outline:0;min-width:0}
input:focus,select:focus,textarea:focus{border-color:var(--a);box-shadow:0 0 0 3px #00e5ff22}
label.f{display:block;font-size:12px;color:var(--m);margin:0 0 6px;letter-spacing:.4px;text-transform:uppercase}
.field{margin-bottom:14px;min-width:0}
.muted{color:var(--m);font-size:13px}
.pill{display:inline-flex;align-items:center;gap:6px;padding:5px 10px;border-radius:99px;font-size:12px;font-weight:600;background:#00e5ff14;color:var(--a);box-shadow:inset 0 0 0 1px var(--line);white-space:nowrap}
.pill.ok{background:#22c55e18;color:#4ade80;box-shadow:inset 0 0 0 1px #22c55e44}
.pill.er{background:#ef444418;color:#f87171;box-shadow:inset 0 0 0 1px #ef444444}
.pill.wr{background:#f59e0b18;color:#fbbf24;box-shadow:inset 0 0 0 1px #f59e0b44}
/* pantalla de key */
#gate,#admLogin{min-height:100vh;min-height:100dvh;display:grid;place-items:center;padding:24px 16px}
.card-main{width:min(440px,100%);padding:36px 28px;text-align:center}
.logo{width:76px;height:76px;margin:0 auto 16px;border-radius:24px;display:grid;place-items:center;background:linear-gradient(135deg,#00e5ff22,#8b5cf622);box-shadow:inset 0 0 0 1px var(--line),0 0 40px -6px #00e5ff77;color:var(--a)}
.logo svg{width:38px;height:38px}
.card-main h1{font-size:22px}
.card-main p{color:var(--m);font-size:14px;margin:8px 0 22px}
.keyin{text-transform:uppercase;text-align:center;font:700 17px ui-monospace,monospace;letter-spacing:2px}
.msg{font-size:13px;min-height:18px;margin-top:12px;color:#f87171}
.msg.ok{color:#4ade80}
.notice{width:min(440px,100%);margin:0 auto 14px;padding:14px 16px;border-left:3px solid var(--warn);text-align:left}
.notice.urgent{border-left-color:var(--er)}
.notice.info{border-left-color:var(--a)}
.notice h3{font-size:13px;margin-bottom:4px}
.notice p{margin:0;color:#cbd5e1;font-size:14px;white-space:pre-wrap}
.back{background:none;border:0;color:var(--m);font:500 13px Inter;cursor:pointer;margin-top:16px}
.back:hover{color:var(--a)}
/* cabecera y navegación */
header{position:sticky;top:0;z-index:20;display:flex;align-items:center;gap:12px;padding:12px 18px;background:#05070ddd;backdrop-filter:blur(12px);border-bottom:1px solid var(--line);padding-top:calc(12px + env(safe-area-inset-top,0px));flex-wrap:wrap}
.brand{display:flex;align-items:center;gap:10px;font:800 15px Orbitron;letter-spacing:1px}
.brand .mini{width:34px;height:34px;border-radius:11px;display:grid;place-items:center;background:linear-gradient(135deg,#00e5ff33,#8b5cf633);color:var(--a)}
nav{display:flex;gap:6px;margin-left:auto;flex-wrap:wrap}
nav button{background:transparent;border:0;color:var(--m);padding:9px 12px;border-radius:12px;font:600 13px Inter;display:flex;gap:7px;align-items:center;cursor:pointer}
nav button.on,nav button:hover{color:var(--a);background:#00e5ff12;box-shadow:inset 0 0 0 1px var(--line)}
.icon-btn{background:var(--s2);border:1px solid var(--bd);color:var(--m);border-radius:10px;padding:8px;cursor:pointer;display:grid;place-items:center}
.icon-btn:hover{color:var(--a);border-color:var(--a)}
main{padding:20px;max-width:1180px;margin:0 auto}
.frame{width:100%;height:calc(100vh - 80px);height:calc(100dvh - 130px);min-height:520px;border:1px solid var(--line);border-radius:18px;background:#000}
/* tarjetas y estadísticas */
.stats{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:12px}
.stat{display:flex;gap:12px;align-items:center;padding:16px;min-width:0}
.stat .ic{width:42px;height:42px;border-radius:14px;display:grid;place-items:center;background:linear-gradient(135deg,#00e5ff22,#8b5cf622);color:var(--a);flex:none}
.stat b{font:800 20px Orbitron;display:block}
.stat small{color:var(--m);font-size:12px;white-space:nowrap}
.sec{margin-top:22px}
.sec>h2{font-size:15px;margin-bottom:12px;display:flex;align-items:center;gap:8px;color:var(--a)}
.card{padding:20px}
.gform{display:grid;gap:12px;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));align-items:end}
.gform .field{margin:0}
.gform .btn{width:100%;height:50px}
.chips{display:flex;gap:6px;flex-wrap:wrap;margin-top:8px}
.chip{background:var(--s2);border:1px solid var(--bd);color:var(--m);border-radius:99px;padding:5px 11px;font:600 12px Inter;cursor:pointer}
.chip:hover{color:var(--a);border-color:var(--a)}
.lastbox{margin-top:16px}
.lastHead{display:flex;align-items:center;justify-content:space-between;gap:8px;padding-bottom:8px;color:var(--a)}
.lrow{display:flex;flex-wrap:wrap;gap:8px 12px;align-items:center;padding:10px 0;border-top:1px solid var(--bd)}
.lrow code{font:700 14px ui-monospace,monospace;color:#e0faff;letter-spacing:1px;word-break:break-all;flex:1 1 220px}
.kgrid{display:grid;gap:14px;grid-template-columns:repeat(auto-fill,minmax(min(100%,290px),1fr))}
.kcard{padding:16px;display:flex;flex-direction:column;gap:12px;min-width:0}
.kh{display:flex;align-items:center;justify-content:space-between;gap:8px;flex-wrap:wrap}
.kh code{font:700 14px ui-monospace,monospace;letter-spacing:1px;color:#e0faff;word-break:break-all}
.kl{color:var(--m);font-size:13px;min-height:18px;margin-top:-6px}
.kinfo{display:grid;grid-template-columns:1fr 1fr;gap:8px;margin:0}
.kinfo>div{background:#0a1222aa;border:1px solid var(--bd);border-radius:12px;padding:8px 10px;min-width:0}
.kinfo>.full{grid-column:1/-1}
.kinfo dt{font-size:11px;color:var(--m);text-transform:uppercase;letter-spacing:.4px}
.kinfo dd{margin:3px 0 0;font-size:13px;font-weight:600;overflow-wrap:anywhere}
.sbtns{display:flex;flex-wrap:wrap;gap:6px}
.sbtn{display:inline-flex;align-items:center;gap:6px;background:var(--s2);border:1px solid var(--bd);color:var(--m);border-radius:10px;padding:7px 10px;font:600 12px Inter;cursor:pointer;white-space:nowrap}
.sbtn:hover{color:var(--a);border-color:var(--a)}
.sbtn.r:hover{color:#fca5a5;border-color:var(--er)}
.sbtn svg.i{width:15px;height:15px}
.up{border:1.5px dashed #00e5ff55;border-radius:16px;padding:26px;text-align:center;color:var(--m);cursor:pointer;display:block}
.up:hover{border-color:var(--a);color:var(--t)}
.urow{display:grid;gap:12px;grid-template-columns:minmax(0,1fr) minmax(0,2fr) auto;margin-top:14px;align-items:end}
.urow .field{margin:0}
.urow .btn{height:50px}
/* diálogo de edición */
dialog{background:#0b1424;color:var(--t);border:1px solid var(--line);border-radius:20px;width:min(440px,92vw);padding:22px;box-shadow:0 30px 80px -20px #000}
dialog::backdrop{background:#02040acc;backdrop-filter:blur(4px)}
.dlg-row{display:grid;grid-template-columns:1fr 1fr;gap:12px}
.dlg-row .field{margin:0}
.dlg-acts{display:flex;gap:10px;justify-content:flex-end;margin-top:14px;flex-wrap:wrap}
.toast{position:fixed;left:50%;bottom:calc(28px + env(safe-area-inset-bottom,0px));transform:translateX(-50%) translateY(20px);opacity:0;background:#0b1424;border:1px solid var(--line);padding:12px 18px;border-radius:14px;box-shadow:0 20px 50px -10px #000;transition:.3s;z-index:99;font-size:14px;max-width:92vw;pointer-events:none;text-align:center}
.toast.on{opacity:1;transform:translateX(-50%)}
.toast.er{border-color:#ef444466;color:#fca5a5}
/* adaptación a pantallas pequeñas */
@media(max-width:700px){
 header{padding:10px 12px;padding-top:calc(10px + env(safe-area-inset-top,0px))}
 nav{order:3;width:100%;margin:0}
 nav button{flex:1;justify-content:center;padding:9px 4px;font-size:12px;gap:5px}
 nav button svg.i{width:17px;height:17px}
 main{padding:12px}
 .sec{margin-top:18px}
 .card{padding:16px}
 .urow{grid-template-columns:1fr}
 .urow .btn{width:100%}
}
@media(max-width:560px){
 .stats{grid-template-columns:repeat(2,minmax(0,1fr))}
 .stat{padding:12px}
 .stat .ic{width:36px;height:36px;border-radius:12px}
 .stat b{font-size:17px}
 .gform .btn{height:48px}
 .kgrid{grid-template-columns:1fr}
 .dlg-row{grid-template-columns:1fr}
 .dlg-acts .btn{flex:1}
 .card-main{padding:28px 20px}
 .lrow code{flex-basis:100%}
}
/* generador a pantalla completa: sin marco doble */
#lic{height:100vh;height:100dvh;display:flex;flex-direction:column;overflow:hidden}
#lic>header{padding:8px 12px;padding-top:calc(8px + env(safe-area-inset-top,0px));gap:8px;flex:none}
#lic>header .brand{font-size:13px;min-width:0}
#lic>header .brand .mini{width:30px;height:30px;border-radius:10px;flex:none}
#lic>main{flex:1;min-height:0;display:flex;flex-direction:column;padding:0;max-width:none;width:100%}
#lic .frame{flex:1;min-height:0;height:auto;width:100%;border:0;border-radius:0;background:#080b18;min-height:0}
#licNotice{padding:10px 12px 0;flex:none}
#licNotice:empty{display:none}
#licNotice .notice{width:100%;margin:0 0 6px}
#licInfo{font-size:11px;padding:5px 10px;min-width:0;max-width:62vw;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}

/* ===== TEMA v2 · futurista profesional ===== */
:root{--a2:#8b5cf6;--ok2:#34d399;--glow:0 0 28px -6px #00e5ff66}
html,body{background:#03050a}
.bg:before{opacity:.45}
.glass{position:relative;background:linear-gradient(160deg,rgba(18,28,52,.86),rgba(7,12,24,.92));border:1px solid rgba(0,229,255,.14);border-radius:22px;box-shadow:0 26px 60px -24px #000,inset 0 1px 0 rgba(255,255,255,.05)}
.glass:before{content:"";position:absolute;left:18px;right:18px;top:0;height:1px;background:linear-gradient(90deg,transparent,#00e5ff88,#8b5cf688,transparent);pointer-events:none}
h1,h2,h3{font-family:Orbitron,Inter,sans-serif;font-weight:700;letter-spacing:1px}
.card-main{overflow:hidden}
.card-main h1{background:linear-gradient(90deg,#ffffff,#7dd3fc 60%,#c4b5fd);-webkit-background-clip:text;background-clip:text;color:transparent;font-size:24px}
.logo{width:88px;height:88px;border-radius:28px;background:radial-gradient(circle at 30% 20%,#00e5ff33,transparent 60%),linear-gradient(135deg,#0b1a33,#1c1243);box-shadow:inset 0 0 0 1px #00e5ff59,0 0 56px -8px #00e5ffaa;position:relative}
.logo:after{content:"";position:absolute;inset:-6px;border-radius:32px;border:1px dashed #00e5ff40;animation:spin 18s linear infinite}
@keyframes spin{to{transform:rotate(360deg)}}
.logo svg{width:40px;height:40px;filter:drop-shadow(0 0 8px #00e5ffaa)}
.keyin{background:#050a16cc;border:1px solid #17305a;border-radius:16px;padding:15px;font-size:16px}
.keyin:focus{border-color:#00e5ff;box-shadow:0 0 0 4px #00e5ff1f,0 0 24px -6px #00e5ff66}
.btn{background:linear-gradient(120deg,#00e5ff,#3b82f6 62%,#8b5cf6);color:#021018;border-radius:16px;padding:14px 20px;font-weight:700;letter-spacing:.2px;box-shadow:0 12px 30px -10px #00e5ffb0,inset 0 1px 0 #ffffff66}
.btn:hover{filter:brightness(1.1);box-shadow:0 16px 36px -10px #00e5ffcc,inset 0 1px 0 #ffffff66}
.btn.g{background:#0b1426;color:#7dd3fc;box-shadow:inset 0 0 0 1px #00e5ff40}
.btn.g:hover{background:#10203a}
input,select,textarea{background:#060c19d9;border:1px solid #1a2d52;border-radius:14px}
input:focus,select:focus,textarea:focus{border-color:#00e5ff;box-shadow:0 0 0 4px #00e5ff1c}
label.f{color:#7f95bb;font-size:11px;font-weight:600}
.msg{font-weight:500}
.pill{border-radius:99px;padding:6px 12px;background:linear-gradient(90deg,#00e5ff18,#8b5cf61a);box-shadow:inset 0 0 0 1px #00e5ff40}
.pill.ok{box-shadow:inset 0 0 0 1px #34d39966}
header{background:rgba(3,5,10,.78);border-bottom:1px solid rgba(0,229,255,.12)}
.brand{font:800 15px Orbitron;letter-spacing:1.5px}
.brand .mini{background:linear-gradient(135deg,#00e5ff2e,#8b5cf62e);box-shadow:inset 0 0 0 1px #00e5ff40,0 0 22px -4px #00e5ff88}
nav button{border-radius:14px;padding:10px 13px;font-weight:600}
nav button.on,nav button:hover{background:linear-gradient(135deg,#00e5ff1a,#8b5cf61a);box-shadow:inset 0 0 0 1px #00e5ff55,0 0 18px -6px #00e5ff77}
nav button.on svg.i{filter:drop-shadow(0 0 6px #00e5ffaa)}
.icon-btn{background:#0a1222;border-radius:12px}
.stat{padding:18px}
.stat .ic{width:48px;height:48px;border-radius:16px;background:linear-gradient(135deg,#00e5ff24,#8b5cf624);box-shadow:inset 0 0 0 1px #00e5ff33;color:#67e8f9}
.stat .ic svg.i{filter:drop-shadow(0 0 6px #00e5ff88)}
.stat b{font:800 22px Orbitron;background:linear-gradient(90deg,#ffffff,#7dd3fc);-webkit-background-clip:text;background-clip:text;color:transparent}
.stat small{text-transform:uppercase;letter-spacing:.8px;font-size:11px;font-weight:600}
.sec>h2{font:700 13px Orbitron;letter-spacing:1.4px;text-transform:uppercase;color:#7dd3fc}
.sec>h2 svg.i{filter:drop-shadow(0 0 6px #00e5ff99)}
.kcard{transition:transform .22s,box-shadow .22s,border-color .22s;border-color:#00e5ff22}
.kcard:hover{transform:translateY(-3px);box-shadow:0 24px 50px -22px #00e5ff55;border-color:#00e5ff55}
.kh code{font:700 14px ui-monospace,monospace;background:linear-gradient(90deg,#e0faff,#a5f3fc);-webkit-background-clip:text;background-clip:text;color:transparent}
.kinfo>div{background:#070d1ccc;border-radius:14px;border-color:#17305a}
.sbtn{background:#0a1426;border-color:#17305a;border-radius:12px}
.sbtn:hover{box-shadow:0 0 14px -4px #00e5ff77}
.chip{background:#0a1426;border-color:#17305a}
.chip:hover{box-shadow:0 0 12px -4px #00e5ff77}
.up{border-radius:20px;border-color:#00e5ff50;background:linear-gradient(160deg,#0a1426aa,#060b16aa)}
.up:hover{box-shadow:0 0 30px -8px #00e5ff66}
dialog{background:linear-gradient(160deg,#111c35,#070c18);border-radius:22px}
.toast{border-radius:16px;background:linear-gradient(160deg,#111c35,#070c18)}
.frame{border-radius:20px;border-color:#00e5ff33;box-shadow:0 0 40px -16px #00e5ff44}

/* formulario de keys ordenado */
.kform{display:grid;grid-template-columns:1fr 1fr;gap:16px}
.kform .field{margin:0;min-width:0}
.kform .full{grid-column:1/-1}
.kform input,.kform select{height:50px}
.kform .chips{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:8px;margin-top:10px}
.kform .chip{text-align:center;padding:9px 6px;border-radius:12px;font-size:13px}
.kform .chip.on{background:linear-gradient(135deg,#00e5ff26,#8b5cf626);color:#e0faff;box-shadow:inset 0 0 0 1px #00e5ff99}
.kform .btn{width:100%;height:52px;margin-top:4px}
@media(max-width:420px){.kform .chips{grid-template-columns:repeat(2,minmax(0,1fr))}}

#gate h1{text-align:center;letter-spacing:2px;color:#66f5e3;text-shadow:0 0 24px #66f5e355}
.glass{border-color:#66f5e34d;background-image:repeating-linear-gradient(135deg,#ffffff03 0 1px,transparent 1px 8px)}
.btn{transition:transform .2s,box-shadow .2s}.btn:hover{box-shadow:0 0 24px #00e5ff55}
@media(prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
</head>
<body>
<div class="bg"></div>

<svg width="0" height="0" style="position:absolute">
 <symbol id="i-shield" viewBox="0 0 24 24"><path d="M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6z"/><path d="M9 12l2 2 4-4"/></symbol>
 <symbol id="i-key" viewBox="0 0 24 24"><circle cx="8" cy="15" r="4"/><path d="M11 12l9-9M17 6l3 3M14 9l2 2"/></symbol>
 <symbol id="i-bell" viewBox="0 0 24 24"><path d="M6 8a6 6 0 1 1 12 0c0 7 3 8 3 8H3s3-1 3-8"/><path d="M10 21h4"/></symbol>
 <symbol id="i-up" viewBox="0 0 24 24"><path d="M12 16V4M7 9l5-5 5 5"/><path d="M4 16v3a1 1 0 0 0 1 1h14a1 1 0 0 0 1-1v-3"/></symbol>
 <symbol id="i-down" viewBox="0 0 24 24"><path d="M12 4v12M7 11l5 5 5-5"/><path d="M4 18v2h16v-2"/></symbol>
 <symbol id="i-cpu" viewBox="0 0 24 24"><rect x="6" y="6" width="12" height="12" rx="2"/><rect x="9" y="9" width="6" height="6"/><path d="M9 2v4M15 2v4M9 18v4M15 18v4M2 9h4M2 15h4M18 9h4M18 15h4"/></symbol>
 <symbol id="i-layers" viewBox="0 0 24 24"><path d="M12 2l10 5-10 5L2 7z"/><path d="M2 17l10 5 10-5M2 12l10 5 10-5"/></symbol>
 <symbol id="i-activity" viewBox="0 0 24 24"><path d="M22 12h-4l-3 9L9 3l-3 9H2"/></symbol>
 <symbol id="i-zap" viewBox="0 0 24 24"><path d="M13 2L3 14h9l-1 8 10-12h-9z"/></symbol>
 <symbol id="i-lock" viewBox="0 0 24 24"><rect x="4" y="11" width="16" height="10" rx="2"/><path d="M8 11V7a4 4 0 0 1 8 0v4"/></symbol>
 <symbol id="i-cloud" viewBox="0 0 24 24"><path d="M7 18a5 5 0 0 1-.9-9.9A7 7 0 0 1 20 10a4 4 0 0 1-1 8H7z"/></symbol>
 <symbol id="i-cube" viewBox="0 0 24 24"><path d="M12 2l9 5v10l-9 5-9-5V7z"/><path d="M3 7l9 5 9-5M12 12v10"/></symbol>
 <symbol id="i-user" viewBox="0 0 24 24"><circle cx="12" cy="8" r="4"/><path d="M4 21a8 8 0 0 1 16 0"/></symbol>
 <symbol id="i-logout" viewBox="0 0 24 24"><path d="M9 21H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h4M16 17l5-5-5-5M21 12H9"/></symbol>
 <symbol id="i-plus" viewBox="0 0 24 24"><path d="M12 5v14M5 12h14"/></symbol>
 <symbol id="i-copy" viewBox="0 0 24 24"><rect x="9" y="9" width="12" height="12" rx="2"/><path d="M5 15V5a2 2 0 0 1 2-2h10"/></symbol>
 <symbol id="i-trash" viewBox="0 0 24 24"><path d="M3 6h18M8 6V4h8v2M6 6l1 14h10l1-14"/></symbol>
 <symbol id="i-check" viewBox="0 0 24 24"><path d="M20 6L9 17l-5-5"/></symbol>
 <symbol id="i-users" viewBox="0 0 24 24"><circle cx="9" cy="8" r="4"/><path d="M2 21a7 7 0 0 1 14 0M16 3a4 4 0 0 1 0 8M22 21a7 7 0 0 0-4-6.3"/></symbol>
 <symbol id="i-spark" viewBox="0 0 24 24"><path d="M12 3l2 6 6 2-6 2-2 6-2-6-6-2 6-2z"/></symbol>
 <symbol id="i-wrench" viewBox="0 0 24 24"><path d="M14.7 6.3a4 4 0 0 0 5 5L21 13l-8 8-3-3 4-4-1-1a4 4 0 0 0-5-5l2-2a4 4 0 0 0 5 5"/></symbol>
 <symbol id="i-arrow" viewBox="0 0 24 24"><path d="M5 12h14M13 6l6 6-6 6"/></symbol>
 <symbol id="i-edit" viewBox="0 0 24 24"><path d="M12 20h9"/><path d="M16.5 3.5a2.1 2.1 0 0 1 3 3L7 19l-4 1 1-4z"/></symbol>
 <symbol id="i-refresh" viewBox="0 0 24 24"><path d="M21 12a9 9 0 1 1-2.6-6.3L21 8"/><path d="M21 3v5h-5"/></symbol>
 <symbol id="i-pause" viewBox="0 0 24 24"><rect x="6" y="4" width="4" height="16" rx="1"/><rect x="14" y="4" width="4" height="16" rx="1"/></symbol>
 <symbol id="i-play" viewBox="0 0 24 24"><path d="M7 4v16l13-8z"/></symbol>
 <symbol id="i-bell2" viewBox="0 0 24 24"><path d="M6 8a6 6 0 1 1 12 0c0 7 3 8 3 8H3s3-1 3-8"/><path d="M10 21h4"/></symbol>
</svg>

<!-- ===== 1. ENTRADA: KEY (pantalla principal) ===== -->
<section id="gate" class="hide">
 <div style="width:100%">
  <div id="gateNotice"></div>
  <div class="glass card-main">
   <div class="logo"><svg class="i" viewBox="0 0 24 24"><use href="#i-shield"/></svg></div>
   <h1>FORJA DRAKENX7</h1>
   <p>Ingresa tu key para entrar al generador</p>
   <form id="keyForm">
    <div class="field"><input id="keyIn" class="keyin" placeholder="FORJA-XXXX-XXXX-XXXX" autocapitalize="characters" spellcheck="false" autocomplete="off"></div>
    <button class="btn" style="width:100%" type="submit" id="keyBtn"><svg class="i" viewBox="0 0 24 24"><use href="#i-arrow"/></svg>Entrar</button>
   </form>
   <div class="msg" id="keyMsg"></div>
  </div>
 </div>
</section>

<!-- ===== 2. LOGIN ADMIN (oculto) ===== -->
<section id="admLogin" class="hide">
 <div class="glass card-main">
  <div class="logo"><svg class="i" viewBox="0 0 24 24"><use href="#i-shield"/></svg></div>
  <h1>Administración</h1>
  <p>Acceso solo para el administrador</p>
  <form id="admForm">
   <div class="field" style="text-align:left"><label class="f">Correo</label><input id="aEm" type="email" required autocomplete="username"></div>
   <div class="field" style="text-align:left"><label class="f">Contraseña</label><input id="aPw" type="password" required autocomplete="current-password"></div>
   <button class="btn" style="width:100%" type="submit"><svg class="i" viewBox="0 0 24 24"><use href="#i-key"/></svg>Entrar</button>
  </form>
  <div class="msg" id="admMsg"></div>
  <button class="back" id="admBack">← Volver a la entrada</button>
 </div>
</section>

<!-- ===== 3. GENERADOR (con licencia) ===== -->
<section id="lic" class="hide">
 <header>
  <div class="brand"><div class="mini"><svg class="i" viewBox="0 0 24 24"><use href="#i-shield"/></svg></div>DRAKENX7</div>
  <span id="licInfo" class="pill" style="margin-left:auto"></span>
  <button class="icon-btn" id="dlPill" title="Descargar actualización" style="display:none"><svg class="i" viewBox="0 0 24 24"><use href="#i-down"/></svg></button>
  <button class="icon-btn" id="logoutLic" title="Salir"><svg class="i" viewBox="0 0 24 24"><use href="#i-logout"/></svg></button>
 </header>
 <main><div id="licNotice"></div><iframe id="frame" class="frame" title="Generador FORJA"></iframe></main>
</section>

<!-- ===== 4. PANEL ADMIN ===== -->
<section id="adm" class="hide">
 <header>
  <div class="brand"><div class="mini"><svg class="i" viewBox="0 0 24 24"><use href="#i-zap"/></svg></div><span>ADMIN</span></div>
  <nav>
   <button data-tab="keys" class="on"><svg class="i" viewBox="0 0 24 24"><use href="#i-key"/></svg>Keys</button>
   <button data-tab="avisos"><svg class="i" viewBox="0 0 24 24"><use href="#i-bell"/></svg>Avisos</button>
   <button data-tab="update"><svg class="i" viewBox="0 0 24 24"><use href="#i-wrench"/></svg>Actualizar</button>
   <button data-tab="generador"><svg class="i" viewBox="0 0 24 24"><use href="#i-cpu"/></svg>Generador</button>
  </nav>
  <button class="icon-btn" id="logoutAdm" title="Salir"><svg class="i" viewBox="0 0 24 24"><use href="#i-logout"/></svg></button>
 </header>
 <main>
  <div id="t-keys">
   <div class="stats">
    <div class="glass card stat"><div class="ic"><svg class="i" viewBox="0 0 24 24"><use href="#i-layers"/></svg></div><div><small>Creadas</small><b id="stTot">0</b></div></div>
    <div class="glass card stat"><div class="ic"><svg class="i" viewBox="0 0 24 24"><use href="#i-activity"/></svg></div><div><small>En uso</small><b id="stUso">0</b></div></div>
    <div class="glass card stat"><div class="ic"><svg class="i" viewBox="0 0 24 24"><use href="#i-lock"/></svg></div><div><small>Libres</small><b id="stLib">0</b></div></div>
    <div class="glass card stat"><div class="ic"><svg class="i" viewBox="0 0 24 24"><use href="#i-pause"/></svg></div><div><small>Pausadas</small><b id="stPau">0</b></div></div>
   </div>

   <div class="sec"><h2><svg class="i" viewBox="0 0 24 24"><use href="#i-plus"/></svg>Crear keys</h2>
    <div class="glass card">
     <div class="kform">
      <div class="field"><label class="f">Cantidad</label><input id="kN" type="number" min="1" max="50" value="1" inputmode="numeric"></div>
      <div class="field"><label class="f">Dispositivos</label><select id="kM"><option value="1">1 dispositivo</option><option value="2">2 dispositivos</option><option value="3">3 dispositivos</option></select></div>
      <div class="field full"><label class="f">Duración (días)</label><input id="kD" type="number" min="1" max="3650" value="30" inputmode="numeric"><div class="chips" id="kChips"></div></div>
      <div class="field full"><label class="f">Etiqueta (opcional)</label><input id="kL" placeholder="Ej: Juan"></div>
      <button class="btn full" id="kMake"><svg class="i" viewBox="0 0 24 24"><use href="#i-spark"/></svg>Generar keys</button>
     </div>
     <div class="lastbox" id="lastBox"></div>
    </div>
   </div>

   <div class="sec"><h2><svg class="i" viewBox="0 0 24 24"><use href="#i-key"/></svg>Listado</h2>
    <div id="keyCards" class="kgrid"></div>
   </div>
  </div>

  <div id="t-avisos" class="hide">
   <div class="sec" style="margin-top:0"><h2><svg class="i" viewBox="0 0 24 24"><use href="#i-bell"/></svg>Enviar aviso a todos</h2>
    <div class="glass card">
     <div class="gform">
      <div class="field"><label class="f">Tipo</label><select id="nT"><option value="warn">Mantenimiento</option><option value="info">Aviso</option><option value="urgent">Urgente</option></select></div>
      <div class="field"><label class="f">Hasta (opcional)</label><input id="nH" type="datetime-local"></div>
     </div>
     <div class="field" style="margin-top:12px"><label class="f">Título</label><input id="nTi" placeholder="Mantenimiento programado"></div>
     <div class="field"><label class="f">Mensaje</label><textarea id="nM" rows="3" placeholder="Estaremos actualizando el servidor a las 22:00…"></textarea></div>
     <div class="row"><button class="btn" id="nSend"><svg class="i" viewBox="0 0 24 24"><use href="#i-bell2"/></svg>Publicar aviso</button><button class="btn g" id="nClear"><svg class="i" viewBox="0 0 24 24"><use href="#i-trash"/></svg>Quitar aviso activo</button></div>
    </div>
   </div>
  </div>

  <div id="t-update" class="hide">
   <div class="sec" style="margin-top:0"><h2><svg class="i" viewBox="0 0 24 24"><use href="#i-up"/></svg>Publicar nueva versión</h2>
    <div class="glass card">
     <label class="up" for="upFile"><svg class="i" style="width:34px;height:34px;margin:0 auto 8px;display:block" viewBox="0 0 24 24"><use href="#i-up"/></svg><b id="upName">Elige tu archivo .py</b><br><small>Se guarda para que los usuarios lo descarguen</small></label>
     <input id="upFile" type="file" accept=".py,.txt,.json,.zip" hidden>
     <div class="urow">
      <div class="field"><label class="f">Versión</label><input id="upVer" placeholder="v26"></div>
      <div class="field"><label class="f">Notas de cambios</label><input id="upNotes" placeholder="Qué cambió"></div>
      <button class="btn" id="upGo"><svg class="i" viewBox="0 0 24 24"><use href="#i-up"/></svg>Publicar</button>
     </div>
    </div>
   </div>
  </div>

  <div id="t-generador" class="hide"><iframe id="frameAdm" class="frame" title="Generador FORJA"></iframe></div>
 </main>
</section>

<!-- ===== Diálogo: editar key ===== -->
<dialog id="editDlg">
 <h2 style="font-size:16px;color:var(--a)">Editar key</h2>
 <p class="muted" id="eNote" style="margin:8px 0 16px"></p>
 <div class="field"><label class="f">Etiqueta</label><input id="eLabel" placeholder="Ej: Juan"></div>
 <div class="dlg-row">
  <div class="field"><label class="f">Días</label><input id="eDias" type="number" min="1" max="3650" inputmode="numeric"></div>
  <div class="field"><label class="f">Dispositivos máximos</label><select id="eMax"><option value="1">1</option><option value="2">2</option><option value="3">3</option></select></div>
 </div>
 <div class="dlg-acts">
  <button class="btn g" id="eCancel" type="button">Cancelar</button>
  <button class="btn" id="eSave" type="button">Guardar cambios</button>
 </div>
</dialog>

<div class="toast" id="toast"></div>

<script type="module">
import {initializeApp} from "https://www.gstatic.com/firebasejs/10.12.2/firebase-app.js";
import {getAuth,signInAnonymously,signInWithEmailAndPassword,signOut,onAuthStateChanged} from "https://www.gstatic.com/firebasejs/10.12.2/firebase-auth.js";
import {getDatabase,ref,get,set,remove,update,onValue} from "https://www.gstatic.com/firebasejs/10.12.2/firebase-database.js";

const firebaseConfig = {
  apiKey: "AIzaSyC6dxzGc_vjbQ3RVUIeEL6x1D7L1747TZQ",
  authDomain: "web-dump-creator.firebaseapp.com",
  databaseURL: "https://web-dump-creator-default-rtdb.firebaseio.com",
  projectId: "web-dump-creator",
  storageBucket: "web-dump-creator.firebasestorage.app",
  messagingSenderId: "203429724329",
  appId: "1:203429724329:web:da8099f29a94bb082d69b8",
  measurementId: "G-JSVVFNGQ8L"
};
const ADMIN_UID = "yblhPd5u7mT11cVnlXVuAotMTr73";
const DAY = 864e5;

const fbApp = initializeApp(firebaseConfig);
const auth = getAuth(fbApp);
const db = getDatabase(fbApp);

const $ = id => document.getElementById(id);
const ICON = n => `<svg class="i" viewBox="0 0 24 24"><use href="#i-${n}"/></svg>`;
const esc = s => String(s ?? "").replace(/[&<>"']/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
const fmt = t => t ? new Date(t).toLocaleString("es", {dateStyle:"medium", timeStyle:"short"}) : "—";
const plural = (n, s, p) => n + " " + (n === 1 ? s : p);
const dias = n => plural(n, "día", "días");
const clamp = (v, a, b) => Math.min(b, Math.max(a, Math.floor(+v) || a));
const show = (id, on = true) => $(id).classList.toggle("hide", !on);
const ERR = {"auth/invalid-credential":"Correo o contraseña incorrectos","auth/invalid-email":"Correo no válido","auth/too-many-requests":"Demasiados intentos, espera un momento","auth/network-request-failed":"Sin conexión","auth/operation-not-allowed":"Activa el inicio de sesión en Firebase (Authentication)"};
const devCount = d => d.devices ? Object.keys(d.devices).length : (d.usedBy ? 1 : 0);
const maxOf = d => d.max || 1;

let U = null, isAdmin = false, lic = null, keyK = null, keyD = undefined, unsubKey = null;
let frameSet = false, admFrameSet = false, watching = false, admWatch = false, updMeta = null;
let keysData = {}, editK = null, lastMap = {}, upText = null, upName = "";

function toast(msg, kind = "ok") {
  const t = $("toast"); t.textContent = msg; t.className = "toast " + kind;
  requestAnimationFrame(() => t.classList.add("on"));
  clearTimeout(toast._t); toast._t = setTimeout(() => t.classList.remove("on"), 3400);
}
function views(name) {
  ["gate","admLogin","lic","adm"].forEach(v => show(v, v === name));
}
function copiar(txt, msg) {
  if (!navigator.clipboard) return toast("Tu navegador no permite copiar", "er");
  navigator.clipboard.writeText(txt).then(() => toast(msg), () => toast("No se pudo copiar", "er"));
}

/* ---------- sesión ---------- */
const onAdminPage = location.pathname.replace(/\/+$/, "") === "/admin";

onAuthStateChanged(auth, async user => {
  if (!user) {
    if (onAdminPage) { views("admLogin"); return; }
    try { await signInAnonymously(auth); }
    catch (err) { $("keyMsg").textContent = ERR[err.code] || "No se pudo conectar (activa Authentication → Anónimo en Firebase)"; views("gate"); }
    return;
  }
  U = user;
  isAdmin = !user.isAnonymous && user.uid === ADMIN_UID;
  if (isAdmin) { enterAdmin(); return; }
  if (!user.isAnonymous) { await signOut(auth); return; }
  if (onAdminPage) { views("admLogin"); return; }
  watchUser();
});

/* ---------- entrada con key ---------- */
$("keyForm").addEventListener("submit", async e => {
  e.preventDefault();
  const k = $("keyIn").value.trim().toUpperCase();
  $("keyMsg").className = "msg"; $("keyMsg").textContent = "";
  if (!k) return $("keyMsg").textContent = "Escribe tu key";
  if (!U) return $("keyMsg").textContent = "Conectando, espera un momento…";
  $("keyBtn").disabled = true;
  try {
    const s = await get(ref(db, "keys/" + k));
    if (!s.exists()) throw new Error("Esa key no existe");
    const d = s.val(), now = Date.now();
    const legacy = !d.devices;                       // formato anterior (usedBy)
    if (d.paused) throw new Error("Esta key está pausada por el administrador");
    if (d.expires && d.expires <= now) throw new Error("Esta key ya venció");
    if (legacy && d.usedBy && d.usedBy !== U.uid) throw new Error("Esa key ya está en uso en otro dispositivo");

    // 1) ocupar un lugar libre (s1, s2 o s3) si este dispositivo aún no está en la key
    const mine = !legacy && Object.values(d.devices).includes(U.uid);
    if (!mine) {
      const ocupados = legacy ? 0 : Object.keys(d.devices).length;
      const max = maxOf(d);
      if (ocupados >= max) throw new Error(max === 1 ? "Esa key ya está en uso en otro dispositivo" : `Esa key ya está usada en sus ${max} dispositivos`);
      const libre = ["s1","s2","s3"].slice(0, max).find(s => !(d.devices && d.devices[s]));
      await set(ref(db, `keys/${k}/devices/${libre}`), U.uid);
    }

    // 2) la primera vez que se usa, empieza a contar sus días
    if (!d.activatedAt) {
      const days = d.days || 30;
      let act = now, exp = now + days * DAY;
      if (legacy) { // conserva el vencimiento que ya tenía la key anterior
        const L = (await get(ref(db, "users/" + U.uid + "/license"))).val();
        if (L && L.expires) { act = L.activado || now; exp = L.expires; }
      }
      await set(ref(db, `keys/${k}/activatedAt`), act);
      await set(ref(db, `keys/${k}/expires`), exp);
    }

    // 3) liberar el lugar que este dispositivo ocupaba en la key anterior
    if (lic && lic.key && lic.key !== k) {
      const viejos = (await get(ref(db, `keys/${lic.key}/devices`))).val() || {};
      for (const [slot, uid] of Object.entries(viejos)) {
        if (uid === U.uid) await remove(ref(db, `keys/${lic.key}/devices/${slot}`)).catch(() => {});
      }
    }
    await set(ref(db, "users/" + U.uid + "/license"), {key: k, activado: now});

    $("keyIn").value = "";
    $("keyMsg").className = "msg ok"; $("keyMsg").textContent = "Key válida. Entrando…";
  } catch (err) {
    $("keyMsg").textContent = err.message && !err.code ? err.message : "No se pudo validar: " + (err.code || "error");
  } finally { $("keyBtn").disabled = false; }
});

/* ---------- usuario con licencia ---------- */
function watchUser() {
  if (watching) return; watching = true;
  onValue(ref(db, "users/" + U.uid + "/license"), s => {
    lic = s.val();
    if (!lic || !lic.key) { lic = null; unwatchKey(); return applyLicense(); }
    watchKey(lic.key);
  });
  onValue(ref(db, "notices/current"), s => renderNotice(s.val(), ["gateNotice","licNotice"]));
  onValue(ref(db, "updates/meta"), s => renderUpdate(s.val()));
  // re-evalúa cada minuto para que la licencia se bloquee al vencer sin recargar
  setInterval(() => { if (lic && !isAdmin) applyLicense(); }, 60000);
}
function unwatchKey() {
  if (unsubKey) { unsubKey(); unsubKey = null; }
  keyK = null; keyD = undefined;
}
function watchKey(k) {
  if (keyK === k) return applyLicense();
  unwatchKey(); keyK = k;
  unsubKey = onValue(ref(db, "keys/" + k), s => { keyD = s.val(); applyLicense(); });
}
// Estado de la key para este dispositivo. Pausa y vencimiento se revisan en vivo.
function checkKey(d) {
  const now = Date.now();
  if (!d) return {ok: false, msg: "Esa key ya no existe. Ingresa una key válida."};
  if (!d.devices) {                                  // formato anterior
    if (d.usedBy !== U.uid) return {ok: false, msg: "Tu key ya no está asignada a este dispositivo. Ingresa la key de nuevo."};
    if (d.paused) return {ok: false, msg: "Tu key está pausada por el administrador."};
    const exp = lic && lic.expires;
    if (!exp || exp <= now) return {ok: false, msg: "Tu licencia venció. Ingresa una key nueva."};
    return {ok: true, expires: exp};
  }
  if (!Object.values(d.devices).includes(U.uid)) return {ok: false, msg: "Este dispositivo fue liberado por el administrador. Ingresa la key de nuevo."};
  if (d.paused) return {ok: false, msg: "Tu key está pausada por el administrador."};
  if (!d.expires) return {ok: true, expires: null};
  if (d.expires <= now) return {ok: false, msg: "Tu licencia venció. Ingresa una key nueva."};
  return {ok: true, expires: d.expires};
}
function applyLicense() {
  if (!lic) return views("gate");
  if (keyD === undefined) return;                    // todavía cargando la key
  const r = checkKey(keyD);
  if (r.ok) return showLicensed(r.expires);
  views("gate");
  $("keyMsg").className = "msg"; $("keyMsg").textContent = r.msg;
}
function showLicensed(exp) {
  $("licInfo").textContent = exp
    ? dias(Math.max(0, Math.ceil((exp - Date.now()) / DAY))) + " · vence " + fmt(exp)
    : "Key activa";
  if (!frameSet) { $("frame").src = "/app"; frameSet = true; }
  views("lic");
}

function renderNotice(n, ids) {
  ids.forEach(id => {
    const box = $(id);
    if (!n || (n.hasta && n.hasta < Date.now())) { box.innerHTML = ""; return; }
    const cls = n.tipo === "urgent" ? "urgent" : n.tipo === "info" ? "info" : "";
    const label = {warn:"Mantenimiento", info:"Aviso", urgent:"Urgente"}[n.tipo] || "Aviso";
    box.innerHTML = `<div class="glass notice ${cls}"><h3></h3><p></p></div>`;
    box.querySelector("h3").textContent = (n.titulo || label) + " · " + label;
    box.querySelector("p").textContent = n.mensaje || "";
  });
}
function renderUpdate(m) {
  updMeta = m;
  $("dlPill").style.display = m ? "" : "none";
  $("dlPill").title = m ? "Descargar " + m.version : "";
}
$("dlPill").onclick = async () => {
  try {
    const s = await get(ref(db, "updates/content"));
    if (!s.exists()) return toast("El archivo ya no está disponible", "er");
    const a = document.createElement("a");
    a.href = URL.createObjectURL(new Blob([s.val()], {type: "text/plain;charset=utf-8"}));
    a.download = (updMeta && updMeta.name) || "actualizacion.py";
    document.body.appendChild(a); a.click(); a.remove();
  } catch (err) { toast("No se pudo descargar", "er"); }
};
$("logoutLic").onclick = async () => { await signOut(auth); location.href = "/"; };

/* ---------- admin oculto ---------- */
$("admBack").onclick = () => { location.href = "/"; };
$("admForm").addEventListener("submit", async e => {
  e.preventDefault(); $("admMsg").textContent = "";
  try {
    const cred = await signInWithEmailAndPassword(auth, $("aEm").value.trim(), $("aPw").value);
    if (cred.user.uid !== ADMIN_UID) { await signOut(auth); $("admMsg").textContent = "Esta cuenta no es administradora"; }
  } catch (err) { $("admMsg").textContent = ERR[err.code] || "No se pudo iniciar sesión"; }
});
$("logoutAdm").onclick = async () => { await signOut(auth); location.href = "/"; };

function enterAdmin() {
  views("adm");
  if (!admWatch) {
    admWatch = true;
    onValue(ref(db, "keys"), s => renderKeys(s.val() || {}));
    onValue(ref(db, "updates/meta"), s => renderUpdate(s.val()));
  }
}
document.querySelectorAll("#adm nav button").forEach(b => b.onclick = () => {
  document.querySelectorAll("#adm nav button").forEach(x => x.classList.toggle("on", x === b));
  ["keys","avisos","update","generador"].forEach(t => show("t-" + t, t === b.dataset.tab));
  if (b.dataset.tab === "generador" && !admFrameSet) { $("frameAdm").src = "/app"; admFrameSet = true; }
});

/* ---------- generar keys ---------- */
function genKey() {
  const c = "ABCDEFGHJKLMNPQRSTUVWXYZ23456789";
  const r = crypto.getRandomValues(new Uint32Array(12));
  let s = ""; for (const n of r) s += c[n % c.length];
  return "FORJA-" + s.slice(0,4) + "-" + s.slice(4,8) + "-" + s.slice(8,12);
}
const CHIPS = [[1,"1 día"],[7,"7 días"],[30,"1 mes"],[90,"3 meses"],[180,"6 meses"],[365,"1 año"]];
$("kChips").innerHTML = CHIPS.map(([v, t]) => `<button type="button" class="chip" data-d="${v}">${t}</button>`).join("");
$("kChips").onclick = e => { const b = e.target.closest("[data-d]"); if (!b) return; $("kD").value = b.dataset.d; markChip(); };
function markChip() { document.querySelectorAll("#kChips .chip").forEach(c => c.classList.toggle("on", c.dataset.d === $("kD").value)); }
$("kD").addEventListener("input", markChip); markChip();

$("kMake").onclick = async () => {
  const n = clamp($("kN").value, 1, 50), days = clamp($("kD").value, 1, 3650), max = clamp($("kM").value, 1, 3);
  const label = $("kL").value.trim(), now = Date.now(), obj = {};
  for (let i = 0; i < n; i++) {
    const data = {days, max, created: now, paused: false};
    if (label) data.label = label;
    obj[genKey()] = data;
  }
  try {
    await update(ref(db, "keys"), obj);
    lastMap = obj;
    $("kL").value = "";
    renderLast();
    toast(plural(n, "key creada", "keys creadas"));
  } catch (err) { toast("No se pudieron crear: " + (err.code || err.message), "er"); }
};

function renderLast() {
  const box = $("lastBox"), ks = Object.keys(lastMap);
  if (!ks.length) { box.innerHTML = ""; return; }
  box.innerHTML = `<div class="lastHead"><b>Keys recién creadas</b><button class="sbtn" id="lastClose">Cerrar</button></div>` +
    ks.map(k => `<div class="lrow"><code>${esc(k)}</code><span class="sbtns"><button class="sbtn" data-cp="${esc(k)}">${ICON("copy")}Copiar key</button><button class="sbtn" data-cd="${esc(k)}">${ICON("copy")}Copiar datos</button></span></div>`).join("");
  $("lastClose").onclick = () => { lastMap = {}; renderLast(); };
  box.querySelectorAll("[data-cp]").forEach(b => b.onclick = () => copiar(b.dataset.cp, "Key copiada"));
  box.querySelectorAll("[data-cd]").forEach(b => b.onclick = () => {
    const k = b.dataset.cd;
    copiar(textoKey(k, keysData[k] || lastMap[k]), "Datos copiados");
  });
}

/* ---------- listado y acciones ---------- */
function textoKey(k, d) {
  if (!d) return k;
  const now = Date.now();
  let fin;
  if (d.paused) fin = "pausada" + (d.restante != null ? " (quedan " + dias(Math.ceil(d.restante / DAY)) + ")" : "");
  else if (d.expires) fin = fmt(d.expires);
  else fin = d.activatedAt ? "—" : "se cuenta desde el primer uso (" + dias(d.days || 0) + ")";
  return [
    "Key: " + k,
    "Duración: " + dias(d.days || 0),
    "Dispositivos: " + maxOf(d) + " máx.",
    "Creada: " + fmt(d.created),
    "Activada: " + (d.activatedAt ? fmt(d.activatedAt) : "sin activar"),
    "Termina: " + fin
  ].join("\n");
}
function renderKeys(keys) {
  keysData = keys;
  const list = Object.entries(keys).sort((a, b) => (b[1].created || 0) - (a[1].created || 0));
  let uso = 0, pau = 0;
  list.forEach(([, d]) => { if (d.paused) pau++; else if (devCount(d) > 0) uso++; });
  $("stTot").textContent = list.length;
  $("stUso").textContent = uso;
  $("stPau").textContent = pau;
  $("stLib").textContent = list.length - uso - pau;
  const box = $("keyCards");
  if (!list.length) { box.innerHTML = '<p class="muted">Aún no hay keys.</p>'; return; }
  box.innerHTML = list.map(([k, d]) => cardKey(k, d)).join("");
}
function cardKey(k, d) {
  const n = devCount(d), mx = maxOf(d), now = Date.now();
  let est, cls;
  if (d.paused) { est = "Pausada"; cls = "wr"; }
  else if (d.expires && d.expires <= now) { est = "Vencida"; cls = "er"; }
  else if (n > 0) { est = "En uso"; cls = "ok"; }
  else { est = "Libre"; cls = ""; }
  let termina;
  if (d.paused) termina = d.restante != null ? "Pausada · quedan " + dias(Math.ceil(d.restante / DAY)) : "Pausada";
  else if (d.expires) termina = fmt(d.expires) + (d.expires > now ? " · quedan " + dias(Math.ceil((d.expires - now) / DAY)) : "");
  else termina = d.activatedAt ? "—" : "Se cuenta desde el primer uso";
  return `<div class="glass card kcard" data-k="${esc(k)}">
    <div class="kh"><code>${esc(k)}</code><span class="pill ${cls}">${est}</span></div>
    <div class="kl">${esc(d.label || "Sin etiqueta")}</div>
    <dl class="kinfo">
      <div><dt>Duración</dt><dd>${esc(dias(d.days || 0))}</dd></div>
      <div><dt>Dispositivos</dt><dd>${n} / ${mx}</dd></div>
      <div><dt>Creada</dt><dd>${esc(fmt(d.created))}</dd></div>
      <div><dt>Activada</dt><dd>${d.activatedAt ? esc(fmt(d.activatedAt)) : "Sin activar"}</dd></div>
      <div class="full"><dt>Termina</dt><dd>${esc(termina)}</dd></div>
    </dl>
    <div class="sbtns">
      <button class="sbtn" data-a="copy">${ICON("copy")}Copiar key</button>
      <button class="sbtn" data-a="datos">${ICON("copy")}Copiar datos</button>
      <button class="sbtn" data-a="edit">${ICON("edit")}Editar</button>
      <button class="sbtn" data-a="reset">${ICON("refresh")}Reset</button>
      <button class="sbtn" data-a="pause">${ICON(d.paused ? "play" : "pause")}${d.paused ? "Reanudar" : "Pausar"}</button>
      <button class="sbtn r" data-a="del">${ICON("trash")}Eliminar</button>
    </div>
  </div>`;
}
$("keyCards").addEventListener("click", e => {
  const b = e.target.closest("button[data-a]"); if (!b) return;
  const k = b.closest("[data-k]").dataset.k, d = keysData[k];
  if (!d) return;
  const acciones = {
    copy: () => copiar(k, "Key copiada"),
    datos: () => copiar(textoKey(k, d), "Datos copiados"),
    edit: () => openEdit(k),
    reset: () => resetKey(k),
    pause: () => togglePause(k),
    del: () => delKey(k)
  };
  acciones[b.dataset.a]?.();
});

async function resetKey(k) {
  if (!confirm("¿Liberar los dispositivos de la key " + k + "? Quien la use tendrá que volver a ingresarla.")) return;
  try { await update(ref(db, "keys/" + k), {devices: null, usedBy: null}); toast("Dispositivos liberados"); }
  catch (err) { toast("No se pudo resetear", "er"); }
}
async function togglePause(k) {
  const d = keysData[k]; if (!d) return;
  const now = Date.now(), patch = {};
  if (!d.paused) {
    patch.paused = true;
    if (d.expires) { patch.restante = Math.max(0, d.expires - now); patch.expires = null; }
  } else {
    patch.paused = false; patch.restante = null;
    if (d.restante != null) patch.expires = now + d.restante;
  }
  try { await update(ref(db, "keys/" + k), patch); toast(d.paused ? "Key reanudada" : "Key pausada"); }
  catch (err) { toast("No se pudo cambiar el estado", "er"); }
}
async function delKey(k) {
  if (!confirm("¿Eliminar la key " + k + "?")) return;
  try { await remove(ref(db, "keys/" + k)); toast("Key eliminada"); }
  catch (err) { toast("No se pudo eliminar", "er"); }
}

/* ---------- editar ---------- */
function openEdit(k) {
  const d = keysData[k]; if (!d) return;
  editK = k;
  $("eLabel").value = d.label || "";
  $("eDias").value = d.days || 30;
  $("eMax").value = String(maxOf(d));
  [...$("eMax").options].forEach(o => o.disabled = +o.value < devCount(d));
  $("eNote").textContent = d.activatedAt
    ? "Ya está activada: si cambias los días, se ajusta su vencimiento."
    : "Aún no está activada: los días se cuentan desde el primer uso.";
  $("editDlg").showModal();
}
$("eCancel").onclick = () => $("editDlg").close();
$("eSave").onclick = async () => {
  const d = keysData[editK]; if (!d) return $("editDlg").close();
  if (!$("eDias").value) return toast("Escribe los días", "er");
  const days = clamp($("eDias").value, 1, 3650), max = clamp($("eMax").value, 1, 3);
  if (max < devCount(d)) return toast("Hay " + devCount(d) + " dispositivo(s) conectados; elige un máximo mayor", "er");
  const diff = (days - (d.days || days)) * DAY;
  const patch = {days, max, label: $("eLabel").value.trim() || null};
  if (d.activatedAt) {
    if (d.paused) { if (d.restante != null) patch.restante = Math.max(0, d.restante + diff); }
    else if (d.expires) patch.expires = d.expires + diff;
  }
  try { await update(ref(db, "keys/" + editK), patch); $("editDlg").close(); toast("Key actualizada"); }
  catch (err) { toast("No se pudo guardar", "er"); }
};

/* ---------- avisos ---------- */
$("nSend").onclick = async () => {
  const titulo = $("nTi").value.trim(), mensaje = $("nM").value.trim();
  if (!titulo && !mensaje) return toast("Escribe un título o mensaje", "er");
  const h = $("nH").value;
  try {
    await set(ref(db, "notices/current"), {tipo: $("nT").value, titulo, mensaje, hasta: h ? Date.parse(h) : null, enviado: Date.now()});
    toast("Aviso publicado para todos");
  } catch (err) { toast("No se pudo publicar", "er"); }
};
$("nClear").onclick = async () => { await remove(ref(db, "notices/current")); toast("Aviso quitado"); };

/* ---------- actualizaciones ---------- */
$("upFile").onchange = e => {
  const f = e.target.files[0]; if (!f) return;
  if (f.size > 9_000_000) return toast("El archivo supera 9 MB", "er");
  upName = f.name; $("upName").textContent = f.name + " · " + (f.size / 1024).toFixed(0) + " KB";
  const r = new FileReader(); r.onload = () => upText = r.result; r.readAsText(f, "utf-8");
};
$("upGo").onclick = async () => {
  const ver = $("upVer").value.trim();
  if (upText === null) return toast("Elige un archivo primero", "er");
  if (!ver) return toast("Escribe la versión", "er");
  try {
    await set(ref(db, "updates/content"), upText);
    await set(ref(db, "updates/meta"), {version: ver, notes: $("upNotes").value.trim(), name: upName, fecha: Date.now()});
    toast("Versión " + ver + " publicada");
  } catch (err) { toast("No se pudo publicar: " + (err.code || err.message), "er"); }
};

// /admin abre directo el acceso de administración; la entrada normal abre la key
views(onAdminPage ? "admLogin" : "gate");
</script>
</body>
</html>
"""
