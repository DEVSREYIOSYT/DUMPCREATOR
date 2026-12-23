# -*- coding: utf-8 -*-
"""Entrada con key (principal), generador con licencia y panel admin oculto."""

SHELL_HTML = r"""<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>FORJA DRAKENX7</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Orbitron:wght@600;800&family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
<style>
:root{--bg:#05070d;--s:rgba(14,22,40,.74);--line:rgba(0,229,255,.2);--a:#00e5ff;--t:#e8f1ff;--m:#8ea3c7;--er:#ef4444;--warn:#f59e0b;color-scheme:dark}
*{box-sizing:border-box}
html,body{margin:0;min-height:100%;background:var(--bg);color:var(--t);font-family:Inter,system-ui,sans-serif}
.bg{position:fixed;inset:0;z-index:-1;background:radial-gradient(900px 520px at 10% -10%,#0b3b5c66,transparent 60%),radial-gradient(800px 600px at 110% 10%,#3b1d7a66,transparent 60%),#05070d;overflow:hidden}
.bg:before{content:"";position:absolute;inset:-50%;background-image:linear-gradient(rgba(0,229,255,.07) 1px,transparent 1px),linear-gradient(90deg,rgba(0,229,255,.07) 1px,transparent 1px);background-size:44px 44px;transform:perspective(600px) rotateX(62deg);animation:grid 14s linear infinite;mask-image:linear-gradient(transparent,#000 40%)}
@keyframes grid{to{transform:perspective(600px) rotateX(62deg) translateY(44px)}}
.hide{display:none!important}
svg.i{width:20px;height:20px;fill:none;stroke:currentColor;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round;flex:none}
h1,h2,h3{font-family:Orbitron,Inter,sans-serif;letter-spacing:.5px;margin:0}
.glass{background:var(--s);border:1px solid var(--line);border-radius:20px;backdrop-filter:blur(14px);box-shadow:0 20px 60px -20px #000,inset 0 1px 0 #ffffff0d}
.btn{display:inline-flex;align-items:center;gap:8px;justify-content:center;border:0;border-radius:14px;padding:12px 18px;font:600 14px Inter;color:#031018;background:linear-gradient(135deg,var(--a),#38bdf8);cursor:pointer;box-shadow:0 8px 24px -8px #00e5ff99;transition:.2s}
.btn:hover{transform:translateY(-1px);filter:brightness(1.08)}
.btn:disabled{opacity:.6;cursor:wait}
.btn.g{background:transparent;color:var(--a);box-shadow:inset 0 0 0 1px var(--line)}
input,select,textarea{width:100%;background:#0a1222cc;border:1px solid #1d2c4d;border-radius:12px;padding:12px 14px;color:var(--t);font:500 15px Inter;outline:0}
input:focus,select:focus,textarea:focus{border-color:var(--a);box-shadow:0 0 0 3px #00e5ff22}
label.f{display:block;font-size:12px;color:var(--m);margin:0 0 6px;letter-spacing:.4px;text-transform:uppercase}
.field{margin-bottom:14px}
.pill{display:inline-flex;align-items:center;gap:6px;padding:5px 10px;border-radius:99px;font-size:12px;font-weight:600;background:#00e5ff14;color:var(--a);box-shadow:inset 0 0 0 1px var(--line)}
.pill.ok{background:#22c55e18;color:#4ade80;box-shadow:inset 0 0 0 1px #22c55e44}
.pill.er{background:#ef444418;color:#f87171;box-shadow:inset 0 0 0 1px #ef444444}
/* pantalla de key */
#gate,#admLogin{min-height:100vh;display:grid;place-items:center;padding:24px}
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
.hidden-admin{position:fixed;right:10px;bottom:8px;background:none;border:0;color:#0b1220;font:500 10px ui-monospace,monospace;cursor:pointer;padding:10px;letter-spacing:.5px;opacity:1}
.hidden-admin:hover,.hidden-admin:focus{color:#14233d}
.back{background:none;border:0;color:var(--m);font:500 13px Inter;cursor:pointer;margin-top:16px}
.back:hover{color:var(--a)}
/* generador */
header{position:sticky;top:0;z-index:20;display:flex;align-items:center;gap:12px;padding:12px 18px;background:#05070ddd;backdrop-filter:blur(12px);border-bottom:1px solid var(--line);padding-top:calc(12px + env(safe-area-inset-top,0px));flex-wrap:wrap}
.brand{display:flex;align-items:center;gap:10px;font:800 15px Orbitron;letter-spacing:1px}
.brand .mini{width:34px;height:34px;border-radius:11px;display:grid;place-items:center;background:linear-gradient(135deg,#00e5ff33,#8b5cf633);color:var(--a)}
nav{display:flex;gap:6px;margin-left:auto;flex-wrap:wrap}
nav button{background:transparent;border:0;color:var(--m);padding:9px 12px;border-radius:12px;font:600 13px Inter;display:flex;gap:7px;align-items:center;cursor:pointer}
nav button.on,nav button:hover{color:var(--a);background:#00e5ff12;box-shadow:inset 0 0 0 1px var(--line)}
.icon-btn{background:#0a1222;border:1px solid #1d2c4d;color:var(--m);border-radius:10px;padding:8px;cursor:pointer;display:grid;place-items:center}
.icon-btn:hover{color:var(--a);border-color:var(--a)}
main{padding:20px;max-width:1180px;margin:0 auto}
.frame{width:100%;height:calc(100vh - 80px);min-height:560px;border:1px solid var(--line);border-radius:18px;background:#000}
.grid{display:grid;gap:16px;grid-template-columns:repeat(auto-fit,minmax(230px,1fr))}
.card{padding:20px}
.stat{display:flex;gap:14px;align-items:center}
.stat .ic{width:46px;height:46px;border-radius:15px;display:grid;place-items:center;background:linear-gradient(135deg,#00e5ff22,#8b5cf622);color:var(--a)}
.stat b{font:800 22px Orbitron;display:block}
.stat small{color:var(--m);font-size:12px}
.sec{margin-top:22px}
.sec>h2{font-size:15px;margin-bottom:12px;display:flex;align-items:center;gap:8px;color:var(--a)}
.row{display:flex;gap:10px;flex-wrap:wrap;align-items:end}
.row>*{flex:1;min-width:150px}
.row>.btn,.row>.icon-btn{flex:0 0 auto}
table{width:100%;border-collapse:collapse;font-size:13px}
th,td{text-align:left;padding:10px 8px;border-bottom:1px solid #1d2c4d}
th{color:var(--m);font-weight:600;font-size:11px;text-transform:uppercase;letter-spacing:.5px}
td code{font:600 13px ui-monospace,monospace;color:#e0faff}
.acts{display:flex;gap:6px;justify-content:flex-end}
.tablewrap{overflow:auto;max-height:420px}
.up{border:1.5px dashed #00e5ff55;border-radius:16px;padding:26px;text-align:center;color:var(--m);cursor:pointer}
.up:hover{border-color:var(--a);color:var(--t)}
.toast{position:fixed;left:50%;bottom:44px;transform:translateX(-50%) translateY(20px);opacity:0;background:#0b1424;border:1px solid var(--line);padding:12px 18px;border-radius:14px;box-shadow:0 20px 50px -10px #000;transition:.3s;z-index:99;font-size:14px;max-width:92vw;pointer-events:none}
.toast.on{opacity:1;transform:translateX(-50%)}
.toast.er{border-color:#ef444466;color:#fca5a5}
@media(max-width:700px){nav{order:3;width:100%;margin:0}nav button{flex:1;justify-content:center}main{padding:12px}}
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
 <symbol id="i-logout" viewBox="0 0 24 24"><path d="M9 21H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h4M16 17l5-5-5-5M21 12H9"/></symbol>
 <symbol id="i-plus" viewBox="0 0 24 24"><path d="M12 5v14M5 12h14"/></symbol>
 <symbol id="i-copy" viewBox="0 0 24 24"><rect x="9" y="9" width="12" height="12" rx="2"/><path d="M5 15V5a2 2 0 0 1 2-2h10"/></symbol>
 <symbol id="i-trash" viewBox="0 0 24 24"><path d="M3 6h18M8 6V4h8v2M6 6l1 14h10l1-14"/></symbol>
 <symbol id="i-check" viewBox="0 0 24 24"><path d="M20 6L9 17l-5-5"/></symbol>
 <symbol id="i-alert" viewBox="0 0 24 24"><path d="M12 9v4M12 17h.01"/><path d="M10.3 3.9L1.8 18a2 2 0 0 0 1.7 3h17a2 2 0 0 0 1.7-3L13.7 3.9a2 2 0 0 0-3.4 0z"/></symbol>
 <symbol id="i-users" viewBox="0 0 24 24"><circle cx="9" cy="8" r="4"/><path d="M2 21a7 7 0 0 1 14 0M16 3a4 4 0 0 1 0 8M22 21a7 7 0 0 0-4-6.3"/></symbol>
 <symbol id="i-spark" viewBox="0 0 24 24"><path d="M12 3l2 6 6 2-6 2-2 6-2-6-6-2 6-2z"/></symbol>
 <symbol id="i-wrench" viewBox="0 0 24 24"><path d="M14.7 6.3a4 4 0 0 0 5 5L21 13l-8 8-3-3 4-4-1-1a4 4 0 0 0-5-5l2-2a4 4 0 0 0 5 5"/></symbol>
 <symbol id="i-arrow" viewBox="0 0 24 24"><path d="M5 12h14M13 6l6 6-6 6"/></symbol>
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
 <button class="hidden-admin" id="admLink">_admin</button>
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
  <div class="brand"><div class="mini"><svg class="i" viewBox="0 0 24 24"><use href="#i-shield"/></svg></div>ADMIN</div>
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

  <div id="t-avisos" class="hide">
   <div class="sec" style="margin-top:0"><h2><svg class="i" viewBox="0 0 24 24"><use href="#i-bell"/></svg>Enviar aviso a todos</h2>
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

  <div id="t-update" class="hide">
   <div class="sec" style="margin-top:0"><h2><svg class="i" viewBox="0 0 24 24"><use href="#i-up"/></svg>Publicar nueva versión</h2>
    <div class="glass card">
     <label class="up" for="upFile"><svg class="i" style="width:34px;height:34px;margin:0 auto 8px;display:block" viewBox="0 0 24 24"><use href="#i-up"/></svg><b id="upName">Elige tu archivo .py</b><br><small>Se guarda para que los usuarios lo descarguen</small></label>
     <input id="upFile" type="file" accept=".py,.txt,.json,.zip" hidden>
     <div class="row" style="margin-top:14px">
      <div class="field" style="margin:0"><label class="f">Versión</label><input id="upVer" placeholder="v26"></div>
      <div class="field" style="margin:0;flex:2"><label class="f">Notas de cambios</label><input id="upNotes" placeholder="Qué cambió"></div>
      <button class="btn" id="upGo"><svg class="i" viewBox="0 0 24 24"><use href="#i-up"/></svg>Publicar</button>
     </div>
    </div>
   </div>
  </div>

  <div id="t-generador" class="hide"><iframe id="frameAdm" class="frame" title="Generador FORJA"></iframe></div>
 </main>
</section>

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

const fbApp = initializeApp(firebaseConfig);
const auth = getAuth(fbApp);
const db = getDatabase(fbApp);

const $ = id => document.getElementById(id);
const ICON = n => `<svg class="i" viewBox="0 0 24 24"><use href="#i-${n}"/></svg>`;
const fmt = t => t ? new Date(t).toLocaleString("es", {dateStyle:"medium", timeStyle:"short"}) : "—";
const show = (id, on = true) => $(id).classList.toggle("hide", !on);
const ERR = {"auth/invalid-credential":"Correo o contraseña incorrectos","auth/invalid-email":"Correo no válido","auth/too-many-requests":"Demasiados intentos, espera un momento","auth/network-request-failed":"Sin conexión","auth/operation-not-allowed":"Activa el inicio de sesión en Firebase (Authentication)"};

let U = null, isAdmin = false, lic = null, frameSet = false, admFrameSet = false, watching = false, updMeta = null;

function toast(msg, kind = "ok") {
  const t = $("toast"); t.textContent = msg; t.className = "toast " + kind;
  requestAnimationFrame(() => t.classList.add("on"));
  clearTimeout(toast._t); toast._t = setTimeout(() => t.classList.remove("on"), 3400);
}
function views(name) {
  ["gate","admLogin","lic","adm"].forEach(v => show(v, v === name));
}

/* ---------- sesión ---------- */
const onAdminPage = location.pathname.replace(/\/+$/, "") === "/admin";

onAuthStateChanged(auth, async user => {
  if (!user) {
    if (onAdminPage) { views("admLogin"); return; }
    // sin sesión: visitante anónimo para poder canjear la key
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
    const d = s.val();
    if (d.usedBy && d.usedBy !== U.uid) throw new Error("Esa key ya está en uso en otro dispositivo");
    if (!d.usedBy) await set(ref(db, "keys/" + k + "/usedBy"), U.uid);
    await set(ref(db, "users/" + U.uid + "/license"), {key: k, days: d.days, expires: Date.now() + d.days * 864e5, activado: Date.now()});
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
    const valid = lic && lic.expires > Date.now();
    if (valid) showLicensed(); else views("gate");
    if (!valid && lic) $("keyMsg").textContent = "Tu licencia venció. Ingresa una key nueva.";
  });
  onValue(ref(db, "notices/current"), s => renderNotice(s.val(), ["gateNotice","licNotice"]));
  onValue(ref(db, "updates/meta"), s => renderUpdate(s.val()));
}
function showLicensed() {
  const left = Math.ceil((lic.expires - Date.now()) / 864e5);
  $("licInfo").textContent = left + (left === 1 ? " día restante" : " días restantes");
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
$("admLink").onclick = () => { location.href = "/admin"; };
$("admBack").onclick = () => { location.href = "/"; };
$("admForm").addEventListener("submit", async e => {
  e.preventDefault(); $("admMsg").textContent = "";
  try {
    const cred = await signInWithEmailAndPassword(auth, $("aEm").value.trim(), $("aPw").value);
    if (cred.user.uid !== ADMIN_UID) { await signOut(auth); $("admMsg").textContent = "Esta cuenta no es administradora"; }
  } catch (err) { $("admMsg").textContent = ERR[err.code] || "No se pudo iniciar sesión"; }
});
$("logoutAdm").onclick = async () => { await signOut(auth); location.href = "/"; };

let admWatch = false;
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

function genKey() {
  const c = "ABCDEFGHJKLMNPQRSTUVWXYZ23456789";
  const r = crypto.getRandomValues(new Uint32Array(12));
  let s = ""; for (const n of r) s += c[n % c.length];
  return "FORJA-" + s.slice(0,4) + "-" + s.slice(4,8) + "-" + s.slice(8,12);
}
let keysData = {};
function renderKeys(keys) {
  keysData = keys;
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

// /admin abre directo el acceso de administración; la entrada normal abre la key
views(location.pathname.replace(/\/+$/,"") === "/admin" ? "admLogin" : "gate");
</script>
</body>
</html>
"""
