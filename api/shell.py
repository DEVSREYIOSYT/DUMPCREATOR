# -*- coding: utf-8 -*-
"""Pantalla de acceso, panel de administración y avisos (Firebase)."""

SHELL_HTML = r"""<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>FORJA DRAKENX7 · Acceso</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Orbitron:wght@600;800&family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
<style>
:root{--bg:#05070d;--s:rgba(14,22,40,.72);--line:rgba(0,229,255,.18);--a:#00e5ff;--b:#8b5cf6;--t:#e8f1ff;--m:#8ea3c7;--ok:#22c55e;--warn:#f59e0b;--er:#ef4444;color-scheme:dark}
*{box-sizing:border-box}
html,body{margin:0;min-height:100%;background:var(--bg);color:var(--t);font-family:Inter,system-ui,sans-serif}
body{padding:env(safe-area-inset-top,0) 0 env(safe-area-inset-bottom,0)}
.bg{position:fixed;inset:0;z-index:-1;background:radial-gradient(900px 500px at 10% -10%,#0b3b5c55,transparent 60%),radial-gradient(800px 600px at 110% 10%,#3b1d7a55,transparent 60%),linear-gradient(#05070d,#070b16);overflow:hidden}
.bg:before{content:"";position:absolute;inset:-50%;background-image:linear-gradient(rgba(0,229,255,.07) 1px,transparent 1px),linear-gradient(90deg,rgba(0,229,255,.07) 1px,transparent 1px);background-size:44px 44px;transform:perspective(600px) rotateX(62deg);animation:grid 14s linear infinite;mask-image:linear-gradient(transparent,#000 40%)}
@keyframes grid{to{transform:perspective(600px) rotateX(62deg) translateY(44px)}}
.hide{display:none!important}
svg.i{width:20px;height:20px;fill:none;stroke:currentColor;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round;flex:none}
h1,h2,h3{font-family:Orbitron,Inter,sans-serif;letter-spacing:.5px;margin:0}
.glass{background:var(--s);border:1px solid var(--line);border-radius:20px;backdrop-filter:blur(14px);box-shadow:0 0 0 1px #00e5ff10,0 20px 60px -20px #000,inset 0 1px 0 #ffffff0d}
.btn{display:inline-flex;align-items:center;gap:8px;justify-content:center;border:0;border-radius:14px;padding:12px 18px;font:600 14px Inter;color:#031018;background:linear-gradient(135deg,var(--a),#38bdf8);cursor:pointer;box-shadow:0 8px 24px -8px #00e5ff99;transition:.2s}
.btn:hover{transform:translateY(-1px);filter:brightness(1.08)}
.btn.g{background:transparent;color:var(--a);box-shadow:inset 0 0 0 1px var(--line)}
.btn.d{background:linear-gradient(135deg,#ef4444,#f97316);color:#fff;box-shadow:none}
input,select,textarea{width:100%;background:#0a1222cc;border:1px solid #1d2c4d;border-radius:12px;padding:12px 14px;color:var(--t);font:500 15px Inter;outline:0}
input:focus,select:focus,textarea:focus{border-color:var(--a);box-shadow:0 0 0 3px #00e5ff22}
label.f{display:block;font-size:12px;color:var(--m);margin:0 0 6px;letter-spacing:.4px;text-transform:uppercase}
.field{margin-bottom:14px}
.pill{display:inline-flex;align-items:center;gap:6px;padding:5px 10px;border-radius:99px;font-size:12px;font-weight:600;background:#00e5ff14;color:var(--a);box-shadow:inset 0 0 0 1px var(--line)}
.pill.ok{background:#22c55e18;color:#4ade80;box-shadow:inset 0 0 0 1px #22c55e44}
.pill.warn{background:#f59e0b18;color:#fbbf24;box-shadow:inset 0 0 0 1px #f59e0b44}
.pill.er{background:#ef444418;color:#f87171;box-shadow:inset 0 0 0 1px #ef444444}
/* acceso */
#auth{min-height:100vh;display:grid;place-items:center;padding:24px}
.login{width:min(420px,100%);padding:34px 28px;text-align:center}
.logo{width:74px;height:74px;margin:0 auto 14px;border-radius:22px;display:grid;place-items:center;background:linear-gradient(135deg,#00e5ff22,#8b5cf622);box-shadow:inset 0 0 0 1px var(--line),0 0 40px -6px #00e5ff77;color:var(--a)}
.logo svg{width:36px;height:36px}
.login h1{font-size:22px}
.login p{color:var(--m);font-size:14px;margin:8px 0 22px}
.err{color:#f87171;font-size:13px;min-height:18px;margin-top:10px}
/* panel */
header{position:sticky;top:0;z-index:20;display:flex;align-items:center;gap:14px;padding:14px 20px;background:#05070ddd;backdrop-filter:blur(12px);border-bottom:1px solid var(--line);padding-top:calc(14px + env(safe-area-inset-top,0px))}
.brand{display:flex;align-items:center;gap:10px;font:800 15px Orbitron;letter-spacing:1px}
.brand .mini{width:34px;height:34px;border-radius:11px;display:grid;place-items:center;background:linear-gradient(135deg,#00e5ff33,#8b5cf633);color:var(--a)}
nav{display:flex;gap:6px;margin-left:auto;flex-wrap:wrap}
nav button{background:transparent;border:0;color:var(--m);padding:9px 12px;border-radius:12px;font:600 13px Inter;display:flex;gap:7px;align-items:center;cursor:pointer}
nav button.on,nav button:hover{color:var(--a);background:#00e5ff12;box-shadow:inset 0 0 0 1px var(--line)}
.who{font-size:12px;color:var(--m);max-width:180px;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
main{padding:22px;max-width:1180px;margin:0 auto}
.grid{display:grid;gap:16px;grid-template-columns:repeat(auto-fit,minmax(240px,1fr))}
.card{padding:20px}
.stat{display:flex;gap:14px;align-items:center}
.stat .ic{width:48px;height:48px;border-radius:16px;display:grid;place-items:center;background:linear-gradient(135deg,#00e5ff22,#8b5cf622);color:var(--a)}
.stat b{font:800 24px Orbitron;display:block}
.stat small{color:var(--m);font-size:12px}
.sec{margin-top:22px}
.sec>h2{font-size:15px;margin-bottom:12px;display:flex;align-items:center;gap:8px;color:var(--a)}
.banner{display:flex;gap:14px;align-items:flex-start;padding:16px 18px;margin-bottom:16px;border-left:3px solid var(--warn)}
.banner.urgent{border-left-color:var(--er)}
.banner.info{border-left-color:var(--a)}
.banner h3{font-size:14px;margin-bottom:4px}
.banner p{margin:0;color:#cbd5e1;font-size:14px;white-space:pre-wrap}
.row{display:flex;gap:10px;flex-wrap:wrap;align-items:end}
.row>*{flex:1;min-width:150px}
.row>.btn{flex:0 0 auto}
table{width:100%;border-collapse:collapse;font-size:13px}
th,td{text-align:left;padding:10px 8px;border-bottom:1px solid #1d2c4d}
th{color:var(--m);font-weight:600;font-size:11px;text-transform:uppercase;letter-spacing:.5px}
td code{font:600 13px ui-monospace,monospace;color:#e0faff}
.acts{display:flex;gap:6px;justify-content:flex-end}
.icon-btn{background:#0a1222;border:1px solid #1d2c4d;color:var(--m);border-radius:10px;padding:7px;cursor:pointer;display:grid;place-items:center}
.icon-btn:hover{color:var(--a);border-color:var(--a)}
.tablewrap{overflow:auto;max-height:420px}
.gate{padding:40px 20px;text-align:center}
.gate p{color:var(--m)}
.frame{width:100%;height:calc(100vh - 150px);min-height:560px;border:1px solid var(--line);border-radius:18px;background:#000}
.up{border:1.5px dashed #00e5ff55;border-radius:16px;padding:26px;text-align:center;color:var(--m);cursor:pointer;transition:.2s}
.up:hover{border-color:var(--a);background:#00e5ff08;color:var(--t)}
.toast{position:fixed;left:50%;bottom:24px;transform:translateX(-50%) translateY(20px);opacity:0;background:#0b1424;border:1px solid var(--line);padding:12px 18px;border-radius:14px;box-shadow:0 20px 50px -10px #000;transition:.3s;z-index:99;font-size:14px;max-width:92vw;display:flex;gap:10px;align-items:center}
.toast.on{opacity:1;transform:translateX(-50%)}
.toast.er{border-color:#ef444466;color:#fca5a5}
.toast.ok{border-color:#22c55e66;color:#86efac}
@media(max-width:700px){header{flex-wrap:wrap}nav{order:3;width:100%;margin:0}nav button{flex:1;justify-content:center}.who{display:none}main{padding:14px}}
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
 <symbol id="i-home" viewBox="0 0 24 24"><path d="M3 11l9-7 9 7v9a1 1 0 0 1-1 1h-5v-6h-6v6H4a1 1 0 0 1-1-1z"/></symbol>
 <symbol id="i-gear" viewBox="0 0 24 24"><circle cx="12" cy="12" r="3"/><path d="M19 12a7 7 0 0 0-.1-1.2l2-1.5-2-3.4-2.3.9a7 7 0 0 0-2-1.2L14 3h-4l-.6 2.6a7 7 0 0 0-2 1.2l-2.3-.9-2 3.4 2 1.5A7 7 0 0 0 5 12c0 .4 0 .8.1 1.2l-2 1.5 2 3.4 2.3-.9a7 7 0 0 0 2 1.2L10 21h4l.6-2.6a7 7 0 0 0 2-1.2l2.3.9 2-3.4-2-1.5c.1-.4.1-.8.1-1.2z"/></symbol>
 <symbol id="i-logout" viewBox="0 0 24 24"><path d="M9 21H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h4M16 17l5-5-5-5M21 12H9"/></symbol>
 <symbol id="i-plus" viewBox="0 0 24 24"><path d="M12 5v14M5 12h14"/></symbol>
 <symbol id="i-copy" viewBox="0 0 24 24"><rect x="9" y="9" width="12" height="12" rx="2"/><path d="M5 15V5a2 2 0 0 1 2-2h10"/></symbol>
 <symbol id="i-trash" viewBox="0 0 24 24"><path d="M3 6h18M8 6V4h8v2M6 6l1 14h10l1-14"/></symbol>
 <symbol id="i-check" viewBox="0 0 24 24"><path d="M20 6L9 17l-5-5"/></symbol>
 <symbol id="i-alert" viewBox="0 0 24 24"><path d="M12 9v4M12 17h.01"/><path d="M10.3 3.9L1.8 18a2 2 0 0 0 1.7 3h17a2 2 0 0 0 1.7-3L13.7 3.9a2 2 0 0 0-3.4 0z"/></symbol>
 <symbol id="i-users" viewBox="0 0 24 24"><circle cx="9" cy="8" r="4"/><path d="M2 21a7 7 0 0 1 14 0M16 3a4 4 0 0 1 0 8M22 21a7 7 0 0 0-4-6.3"/></symbol>
 <symbol id="i-spark" viewBox="0 0 24 24"><path d="M12 3l2 6 6 2-6 2-2 6-2-6-6-2 6-2z"/></symbol>
 <symbol id="i-clock" viewBox="0 0 24 24"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></symbol>
 <symbol id="i-wrench" viewBox="0 0 24 24"><path d="M14.7 6.3a4 4 0 0 0 5 5L21 13l-8 8-3-3 4-4-1-1a4 4 0 0 0-5-5l2-2a4 4 0 0 0 5 5"/></symbol>
</svg>

<!-- ============ ACCESO ============ -->
<section id="auth" class="hide">
 <div class="login glass">
  <div class="logo"><svg class="i" style="width:36px;height:36px" viewBox="0 0 24 24"><use href="#i-shield"/></svg></div>
  <h1>FORJA DRAKENX7</h1>
  <p>Inicia sesión para entrar al generador</p>
  <form id="loginForm" autocomplete="on">
   <div class="field" style="text-align:left"><label class="f" for="em">Correo</label><input id="em" type="email" required autocomplete="username" placeholder="tu@correo.com"></div>
   <div class="field" style="text-align:left"><label class="f" for="pw">Contraseña</label><input id="pw" type="password" required autocomplete="current-password" placeholder="••••••••"></div>
   <button class="btn" style="width:100%" type="submit"><svg class="i" viewBox="0 0 24 24"><use href="#i-key"/></svg>Entrar</button>
  </form>
  <div class="err" id="loginErr"></div>
 </div>
</section>

<!-- ============ PANEL ============ -->
<section id="panel" class="hide">
 <header>
  <div class="brand"><div class="mini"><svg class="i" viewBox="0 0 24 24"><use href="#i-shield"/></svg></div>DRAKENX7</div>
  <nav>
   <button data-tab="inicio" class="on"><svg class="i" viewBox="0 0 24 24"><use href="#i-home"/></svg>Inicio</button>
   <button data-tab="generador"><svg class="i" viewBox="0 0 24 24"><use href="#i-cpu"/></svg>Generador</button>
   <button data-tab="keys" id="tKeys" class="hide"><svg class="i" viewBox="0 0 24 24"><use href="#i-key"/></svg>Keys</button>
   <button data-tab="avisos" id="tAvisos" class="hide"><svg class="i" viewBox="0 0 24 24"><use href="#i-bell"/></svg>Avisos</button>
   <button data-tab="update" id="tUpd" class="hide"><svg class="i" viewBox="0 0 24 24"><use href="#i-wrench"/></svg>Actualizar</button>
  </nav>
  <span class="who" id="who"></span>
  <button class="icon-btn" id="logout" title="Salir"><svg class="i" viewBox="0 0 24 24"><use href="#i-logout"/></svg></button>
 </header>

 <main>
  <!-- Inicio -->
  <div id="v-inicio">
   <div id="notice"></div>
   <div class="grid">
    <div class="glass card stat"><div class="ic"><svg class="i" viewBox="0 0 24 24"><use href="#i-clock"/></svg></div><div><small>Tu licencia</small><b id="licDays" style="font-size:18px">—</b><small id="licDate"></small></div></div>
    <div class="glass card stat"><div class="ic"><svg class="i" viewBox="0 0 24 24"><use href="#i-spark"/></svg></div><div><small>Estado</small><div id="licState" style="margin-top:6px"></div></div></div>
    <div class="glass card stat" id="updCard"><div class="ic"><svg class="i" viewBox="0 0 24 24"><use href="#i-up"/></svg></div><div><small>Actualización</small><b id="updVer" style="font-size:16px">Sin novedades</b><small id="updNotes"></small></div></div>
   </div>

   <div class="sec" id="redeemBox">
    <h2><svg class="i" viewBox="0 0 24 24"><use href="#i-key"/></svg>Activar licencia</h2>
    <div class="glass card">
     <p style="color:var(--m);margin-top:0">Escribe la key que te entregó el administrador.</p>
     <div class="row">
      <div class="field" style="margin:0"><input id="keyIn" placeholder="FORJA-XXXX-XXXX-XXXX" autocapitalize="characters" spellcheck="false"></div>
      <button class="btn" id="redeemBtn"><svg class="i" viewBox="0 0 24 24"><use href="#i-check"/></svg>Canjear</button>
     </div>
    </div>
   </div>

   <div class="sec" id="updBox">
    <h2><svg class="i" viewBox="0 0 24 24"><use href="#i-down"/></svg>Descargas</h2>
    <div class="glass card" id="updDl"><p style="color:var(--m);margin:0">No hay archivos publicados todavía.</p></div>
   </div>
  </div>

  <!-- Generador -->
  <div id="v-generador" class="hide">
   <div id="genGate" class="glass gate"><svg class="i" style="width:40px;height:40px;color:var(--a)" viewBox="0 0 24 24"><use href="#i-shield"/></svg><h3 style="margin:14px 0 6px">Licencia requerida</h3><p>Activa una key en Inicio para usar el generador.</p></div>
   <iframe id="frame" class="frame hide" title="Generador FORJA" loading="lazy"></iframe>
  </div>

  <!-- Keys (admin) -->
  <div id="v-keys" class="hide">
   <div class="grid">
    <div class="glass card stat"><div class="ic"><svg class="i" viewBox="0 0 24 24"><use href="#i-key"/></svg></div><div><small>Keys creadas</small><b id="stTot">0</b></div></div>
    <div class="glass card stat"><div class="ic"><svg class="i" viewBox="0 0 24 24"><use href="#i-check"/></svg></div><div><small>Usadas</small><b id="stUso">0</b></div></div>
    <div class="glass card stat"><div class="ic"><svg class="i" viewBox="0 0 24 24"><use href="#i-users"/></svg></div><div><small>Libres</small><b id="stLib">0</b></div></div>
   </div>
   <div class="sec"><h2><svg class="i" viewBox="0 0 24 24"><use href="#i-plus"/></svg>Crear keys</h2>
    <div class="glass card"><div class="row">
     <div class="field" style="margin:0"><label class="f">Cantidad</label><input id="kN" type="number" min="1" max="50" value="1"></div>
     <div class="field" style="margin:0"><label class="f">Duración</label><select id="kD"><option value="1">1 día</option><option value="7">7 días</option><option value="30" selected>1 mes (30 días)</option><option value="90">3 meses</option><option value="180">6 meses</option><option value="365">1 año</option></select></div>
     <div class="field" style="margin:0"><label class="f">Etiqueta (opcional)</label><input id="kL" placeholder="Ej: Juan"></div>
     <button class="btn" id="kMake"><svg class="i" viewBox="0 0 24 24"><use href="#i-spark"/></svg>Generar</button>
    </div></div>
   </div>
   <div class="sec"><h2><svg class="i" viewBox="0 0 24 24"><use href="#i-key"/></svg>Listado</h2>
    <div class="glass card tablewrap"><table><thead><tr><th>Key</th><th>Duración</th><th>Etiqueta</th><th>Estado</th><th></th></tr></thead><tbody id="keyRows"></tbody></table></div>
   </div>
  </div>

  <!-- Avisos (admin) -->
  <div id="v-avisos" class="hide">
   <div class="sec" style="margin-top:0"><h2><svg class="i" viewBox="0 0 24 24"><use href="#i-bell"/></svg>Enviar aviso a todos los usuarios</h2>
    <div class="glass card">
     <div class="row">
      <div class="field" style="margin:0"><label class="f">Tipo</label><select id="nT"><option value="warn">Mantenimiento</option><option value="info">Aviso</option><option value="urgent">Urgente</option></select></div>
      <div class="field" style="margin:0"><label class="f">Hasta (opcional)</label><input id="nH" type="datetime-local"></div>
     </div>
     <div class="field" style="margin-top:12px"><label class="f">Título</label><input id="nTi" placeholder="Mantenimiento programado"></div>
     <div class="field"><label class="f">Mensaje</label><textarea id="nM" rows="3" placeholder="Estaremos actualizando el servidor a las 22:00…"></textarea></div>
     <div class="row"><button class="btn" id="nSend"><svg class="i" viewBox="0 0 24 24"><use href="#i-bell"/></svg>Publicar aviso</button><button class="btn g" id="nClear"><svg class="i" viewBox="0 0 24 24"><use href="#i-trash"/></svg>Quitar aviso activo</button></div>
    </div>
   </div>
  </div>

  <!-- Actualizar (admin) -->
  <div id="v-update" class="hide">
   <div class="sec" style="margin-top:0"><h2><svg class="i" viewBox="0 0 24 24"><use href="#i-up"/></svg>Publicar nueva versión</h2>
    <div class="glass card">
     <label class="up" for="upFile"><svg class="i" style="width:34px;height:34px;margin:0 auto 8px;display:block" viewBox="0 0 24 24"><use href="#i-up"/></svg><b id="upName">Elige tu archivo .py</b><br><small>Se guarda como respaldo para descarga</small></label>
     <input id="upFile" type="file" accept=".py,.txt,.json,.zip" hidden>
     <div class="row" style="margin-top:14px">
      <div class="field" style="margin:0"><label class="f">Versión</label><input id="upVer" placeholder="v26"></div>
      <div class="field" style="margin:0;flex:2"><label class="f">Notas de cambios</label><input id="upNotes" placeholder="Qué cambió en esta versión"></div>
      <button class="btn" id="upGo"><svg class="i" viewBox="0 0 24 24"><use href="#i-up"/></svg>Publicar</button>
     </div>
    </div>
   </div>
  </div>
 </main>
</section>

<div class="toast" id="toast"></div>

<script type="module">
import {initializeApp} from "https://www.gstatic.com/firebasejs/10.12.2/firebase-app.js";
import {getAuth,signInWithEmailAndPassword,signOut,onAuthStateChanged} from "https://www.gstatic.com/firebasejs/10.12.2/firebase-auth.js";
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

const fbApp = initializeApp(firebaseConfig);
const auth = getAuth(fbApp);
const db = getDatabase(fbApp);

const $ = id => document.getElementById(id);
const fmt = t => t ? new Date(t).toLocaleString("es", {dateStyle:"medium", timeStyle:"short"}) : "—";
const ICON = n => `<svg class="i" viewBox="0 0 24 24"><use href="#i-${n}"/></svg>`;
let U = null, ADM = false, licOk = false, lic = null, keys = {}, frameSet = false;

function toast(msg, kind = "ok") {
  const t = $("toast"); t.className = "toast " + kind;
  t.innerHTML = ICON(kind === "er" ? "alert" : "check") + "<span></span>";
  t.querySelector("span").textContent = msg;
  requestAnimationFrame(() => t.classList.add("on"));
  clearTimeout(toast._t); toast._t = setTimeout(() => t.classList.remove("on"), 3600);
}
const show = (id, on = true) => $(id).classList.toggle("hide", !on);

/* ---------- acceso ---------- */
$("loginForm").addEventListener("submit", async e => {
  e.preventDefault(); $("loginErr").textContent = "";
  try { await signInWithEmailAndPassword(auth, $("em").value.trim(), $("pw").value); }
  catch (err) {
    const m = {"auth/invalid-credential":"Correo o contraseña incorrectos","auth/invalid-email":"Correo no válido","auth/too-many-requests":"Demasiados intentos, espera un momento","auth/network-request-failed":"Sin conexión"};
    $("loginErr").textContent = m[err.code] || "No se pudo iniciar sesión";
  }
});
$("logout").onclick = async () => { await signOut(auth); location.reload(); };

onAuthStateChanged(auth, user => {
  if (!user) { show("panel", false); show("auth", true); return; }
  U = user; ADM = user.uid === ADMIN_UID;
  $("who").textContent = user.email || "Sesión iniciada";
  show("auth", false); show("panel", true);
  ["tKeys","tAvisos","tUpd"].forEach(id => show(id, ADM));
  watch();
});

/* ---------- navegación ---------- */
document.querySelectorAll("nav button").forEach(b => b.onclick = () => tab(b.dataset.tab));
function tab(name) {
  document.querySelectorAll("nav button").forEach(b => b.classList.toggle("on", b.dataset.tab === name));
  ["inicio","generador","keys","avisos","update"].forEach(v => show("v-" + v, v === name));
  if (name === "generador") refreshGate();
}

/* ---------- licencia ---------- */
function refreshGate() {
  const allowed = ADM || licOk;
  show("genGate", !allowed); show("frame", allowed);
  if (allowed && !frameSet) { $("frame").src = "/app"; frameSet = true; }
}
function renderLicense() {
  const now = Date.now();
  if (ADM) {
    $("licDays").textContent = "Administrador"; $("licDate").textContent = "Acceso total";
    $("licState").innerHTML = '<span class="pill">Admin</span>';
  } else if (lic && lic.expires) {
    const left = Math.ceil((lic.expires - now) / 864e5);
    licOk = left > 0;
    $("licDays").textContent = licOk ? `${left} día${left === 1 ? "" : "s"}` : "Vencida";
    $("licDate").textContent = "Vence: " + fmt(lic.expires);
    $("licState").innerHTML = licOk ? '<span class="pill ok">Activa</span>' : '<span class="pill er">Vencida</span>';
  } else {
    licOk = false;
    $("licDays").textContent = "Sin licencia";
    $("licDate").textContent = "Canjea una key";
    $("licState").innerHTML = '<span class="pill warn">Pendiente</span>';
  }
  show("redeemBox", !(ADM || licOk));
  refreshGate();
}

$("redeemBtn").onclick = async () => {
  const k = $("keyIn").value.trim().toUpperCase();
  if (!k) return toast("Escribe tu key", "er");
  try {
    const s = await get(ref(db, "keys/" + k));
    if (!s.exists()) return toast("Esa key no existe", "er");
    const d = s.val();
    if (d.usedBy) return toast("Esa key ya fue usada", "er");
    await set(ref(db, "keys/" + k + "/usedBy"), U.uid);
    await set(ref(db, "users/" + U.uid + "/license"), {key: k, days: d.days, expires: Date.now() + d.days * 864e5, activado: Date.now()});
    toast("Licencia activada: " + d.days + " días");
    $("keyIn").value = "";
  } catch (err) { toast("No se pudo canjear: " + (err.code || err.message), "er"); }
};

/* ---------- escuchas en tiempo real ---------- */
let watching = false;
function watch() {
  if (watching) return; watching = true;
  onValue(ref(db, "users/" + U.uid + "/license"), s => { lic = s.val(); renderLicense(); });
  onValue(ref(db, "notices/current"), s => renderNotice(s.val()));
  onValue(ref(db, "updates/meta"), s => renderUpdate(s.val()));
  if (ADM) {
    onValue(ref(db, "keys"), s => { keys = s.val() || {}; renderKeys(); });
  }
}

function renderNotice(n) {
  const box = $("notice");
  if (!n || (n.hasta && n.hasta < Date.now())) { box.innerHTML = ""; return; }
  const cls = n.tipo === "urgent" ? "urgent" : n.tipo === "info" ? "info" : "";
  const label = {warn:"Mantenimiento", info:"Aviso", urgent:"Urgente"}[n.tipo] || "Aviso";
  box.innerHTML = `<div class="glass banner ${cls}">${ICON(n.tipo === "urgent" ? "alert" : "wrench")}<div><h3></h3><p></p><small style="color:var(--m)">${label}${n.hasta ? " · hasta " + fmt(n.hasta) : ""}</small></div></div>`;
  box.querySelector("h3").textContent = n.titulo || label;
  box.querySelector("p").textContent = n.mensaje || "";
}

let updMeta = null;
function renderUpdate(m) {
  updMeta = m;
  $("updVer").textContent = m ? m.version : "Sin novedades";
  $("updNotes").textContent = m ? (m.notes || "") + " · " + fmt(m.fecha) : "";
  $("updDl").innerHTML = m
    ? `<div class="row" style="align-items:center"><div style="flex:3"><b id="dlName"></b><div id="dlNotes" style="color:var(--m);font-size:13px;margin-top:4px"></div></div><button class="btn" id="dlBtn">${ICON("down")}Descargar</button></div>`
    : '<p style="color:var(--m);margin:0">No hay archivos publicados todavía.</p>';
  if (m) {
    $("dlName").textContent = `${m.name || "archivo"} · ${m.version}`;
    $("dlNotes").textContent = (m.notes || "Sin notas") + " · " + fmt(m.fecha);
    $("dlBtn").onclick = downloadUpdate;
  }
}
async function downloadUpdate() {
  try {
    const s = await get(ref(db, "updates/content"));
    if (!s.exists()) return toast("El archivo ya no está disponible", "er");
    const a = document.createElement("a");
    a.href = URL.createObjectURL(new Blob([s.val()], {type: "text/plain;charset=utf-8"}));
    a.download = (updMeta && updMeta.name) || "actualizacion.py";
    document.body.appendChild(a); a.click(); a.remove();
    toast("Descarga iniciada");
  } catch (err) { toast("No se pudo descargar", "er"); }
}

/* ---------- administración ---------- */
function genKey() {
  const c = "ABCDEFGHJKLMNPQRSTUVWXYZ23456789";
  const r = crypto.getRandomValues(new Uint32Array(12));
  let s = ""; for (const n of r) s += c[n % c.length];
  return "FORJA-" + s.slice(0,4) + "-" + s.slice(4,8) + "-" + s.slice(8,12);
}
function renderKeys() {
  const list = Object.entries(keys).sort((a,b) => (b[1].created||0) - (a[1].created||0));
  const used = list.filter(([,v]) => v.usedBy).length;
  $("stTot").textContent = list.length; $("stUso").textContent = used; $("stLib").textContent = list.length - used;
  const tb = $("keyRows"); tb.innerHTML = "";
  if (!list.length) { tb.innerHTML = '<tr><td colspan="5" style="color:var(--m)">Aún no hay keys.</td></tr>'; return; }
  for (const [k, v] of list) {
    const tr = document.createElement("tr");
    const dur = v.days === 30 ? "1 mes" : v.days + " día" + (v.days === 1 ? "" : "s");
    tr.innerHTML = `<td><code></code></td><td>${dur}</td><td></td><td>${v.usedBy ? '<span class="pill ok">Usada</span>' : '<span class="pill">Libre</span>'}</td><td><div class="acts"><button class="icon-btn" title="Copiar">${ICON("copy")}</button><button class="icon-btn" title="Eliminar">${ICON("trash")}</button></div></td>`;
    tr.querySelector("code").textContent = k;
    tr.querySelector("td:nth-child(3)").textContent = v.label || "—";
    const [cp, rm] = tr.querySelectorAll("button");
    cp.onclick = () => navigator.clipboard.writeText(k).then(() => toast("Key copiada"));
    rm.onclick = async () => { if (confirm("¿Eliminar la key " + k + "?")) { await remove(ref(db, "keys/" + k)); toast("Key eliminada"); } };
    tb.appendChild(tr);
  }
}
$("kMake").onclick = async () => {
  const n = Math.min(50, Math.max(1, +$("kN").value || 1));
  const days = +$("kD").value, label = $("kL").value.trim();
  const obj = {};
  for (let i = 0; i < n; i++) obj[genKey()] = {days, label, created: Date.now()};
  try { await update(ref(db, "keys"), obj); toast(n + " key(s) creada(s)"); $("kL").value = ""; }
  catch (err) { toast("No se pudieron crear: " + (err.code || err.message), "er"); }
};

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

let upText = null, upName = "";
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
</script>
</body>
</html>
"""
