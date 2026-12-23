# -*- coding: utf-8 -*-
"""
Adaptador Vercel para FORJA DRAKENX7 + GLOO FF MAX.
El motor original se conserva en ../forja_core.py.
"""
import json
import os
from urllib.parse import parse_qs

from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse, JSONResponse, Response, PlainTextResponse

import forja_core as core

import importlib.util as _ilu

_shell_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "shell.py")
_spec = _ilu.spec_from_file_location("forja_shell", _shell_path)
_shell = _ilu.module_from_spec(_spec)
_spec.loader.exec_module(_shell)
SHELL_HTML = _shell.SHELL_HTML

app = FastAPI(title="FORJA DRAKENX7", docs_url=None, redoc_url=None)

MAX_BODY = 4_000_000  # margen inferior al límite de carga de funciones serverless


async def read_json(request: Request):
    raw = await request.body()
    if len(raw) > MAX_BODY:
        raise ValueError("El archivo supera el límite de 4 MB de esta versión Vercel.")
    if not raw:
        return {}
    return json.loads(raw.decode("utf-8"))


def error(message, status=400):
    return JSONResponse({"error": str(message)}, status_code=status)


@app.get("/", response_class=HTMLResponse)
async def home():
    return HTMLResponse(SHELL_HTML)


@app.get("/admin", response_class=HTMLResponse)
async def admin_page():
    return HTMLResponse(SHELL_HTML)


@app.get("/app", response_class=HTMLResponse)
async def core_page():
    options = {
        "base": core.BASES,
        "anim": core.ANIMS,
        "estilo": list(core.ESTILOS),
        "extras": core.EXTRAS,
        "borde": core.BORDES,
        "props": core.PROPS,
        "cats": core.CAT,
    }
    html = core.PAGINA.replace("__OPC__", json.dumps(options, ensure_ascii=False))
    html = html.replace("__CFG__", json.dumps(core.DEFAULTS, ensure_ascii=False))

    # En Vercel no existe una carpeta de descargas persistente.
    # El navegador descarga el JSON directamente desde la respuesta.
    old = """const r=await fetch('/generar',{method:'POST',body:JSON.stringify({cfg,plantilla_texto:tpl})});const t=await r.text();msg(t,r.ok?'ok':'er')"""
    new = """const r=await fetch('/generar',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({cfg,plantilla_texto:tpl})});if(!r.ok){msg(await r.text(),'er')}else{const blob=await r.blob();const a=document.createElement('a');a.href=URL.createObjectURL(blob);a.download=r.headers.get('X-File-Name')||'BackWeapon_generado.json';document.body.appendChild(a);a.click();a.remove();URL.revokeObjectURL(a.href);msg('JSON generado y descargado correctamente.','ok')}"""
    if old not in html:
        raise RuntimeError("No se encontró el bloque original de descarga /generar; no se modificó silenciosamente.")
    html = html.replace(old, new, 1)
    return HTMLResponse(html)


@app.get("/tpl")
async def template(request: Request):
    name = request.query_params.get("n", "FF NORMAL")
    try:
        return Response(core.plantilla_texto(name), media_type="application/json")
    except Exception as exc:
        return error(exc)


@app.get("/glb")
async def model_glb(request: Request):
    try:
        modelo = request.query_params.get("m", "mp40")
        return Response(core.glb_bytes(modelo), media_type="model/gltf-binary",
                        headers={"Cache-Control": "public, max-age=3600"})
    except Exception as exc:
        return error(exc, 500)


@app.post("/shader")
async def shader(request: Request):
    try:
        data = await read_json(request)
        cfg = core.limpiar(data)
        return PlainTextResponse(core.build_fragment_body(cfg))
    except Exception as exc:
        return error(exc)


@app.post("/generar")
async def generate_weapon(request: Request):
    try:
        d = await read_json(request)
        raw_cfg = d.get("cfg") or {}
        cfg = core.limpiar(raw_cfg)
        if "plantilla_texto" in d:
            # json.loads en Python mantiene exactos los enteros grandes del dump.
            dump = json.loads(d["plantilla_texto"])
        elif "plantilla" in d:
            dump = d["plantilla"]
        else:
            raise ValueError("Falta la plantilla JSON del arma.")
        if str(raw_cfg.get("nom_txt", "")).strip() and not cfg.get("nom_txt"):
            raise ValueError("El nombre solo admite letras A-Z, números, espacio, - _ .")
        if cfg.get("nom_txt") and "nombre(q)" not in core.build_fragment_body(cfg):
            raise ValueError("No se pudo incorporar el nombre al shader.")
        if raw_cfg.get("foto") and not cfg.get("foto"):
            raise ValueError("La foto no es válida; vuelve a subirla.")
        if raw_cfg.get("foto_hq") and not cfg.get("foto_hq"):
            raise ValueError("La foto HQ no es válida; vuelve a subirla.")
        if (cfg.get("foto") or cfg.get("foto_hq")) and "fxfoto(" not in core.build_fragment_body(cfg):
            raise ValueError("No se pudo incorporar la foto al shader.")

        patched = core.process(dump, cfg)[0]
        if not patched:
            raise ValueError("No se encontró ninguna variante compatible en el dump.")
        platform_id = (dump.get("platforms", {}).get("Array") or [0])[0]
        platform = {5: "gles2", 9: "gles3"}.get(platform_id, "otra")
        layers = cfg.get("capas") or [cfg.get("base", "shader")]
        scale = float(cfg.get("tamano", 1)) * max(
            float(cfg.get("estira_x", 1)),
            float(cfg.get("estira_y", 1)),
            float(cfg.get("estira_z", 1)),
        )
        filename = ("PRUEBA_" if cfg.get("prueba") else "") + (
            "BackWeapon_%s_%s_x%.1f.json" % (platform, layers[0], scale)
        )
        payload = json.dumps(dump, separators=(",", ":"), ensure_ascii=False).encode("utf-8")
        extra = ("; %d variantes se dejaron originales" % core.SALTADAS[1]) if core.SALTADAS[1] else ""
        if core.REPARADOS:
            extra += "; IDs reparados: " + "; ".join(core.REPARADOS)
        return Response(
            payload,
            media_type="application/json",
            headers={
                "Content-Disposition": 'attachment; filename="%s"' % filename,
                "X-File-Name": filename,
                "X-Generation-Info": ("%d variantes procesadas%s" % (patched, extra))[:500],
                "Cache-Control": "no-store",
            },
        )
    except Exception as exc:
        return error(exc)


@app.post("/gloo/shader")
async def gloo_shader(request: Request):
    try:
        d = await read_json(request)
        return JSONResponse(core.GLOO["nucleos"](d["cfg"]))
    except Exception as exc:
        return error(exc)


@app.post("/gloo/generar")
async def generate_gloo(request: Request):
    try:
        d = await read_json(request)
        name, content, info, kind = core.GLOO["generar"](
            d.get("cfg") or {}, d.get("dump"), bool(d.get("quitar_vulkan"))
        )
        message = "Listo (Gloo FF MAX): %d pasadas (%s). Vulkan: %s." % (
            len(info["tipos"]), ", ".join(info["tipos"]), info["vulkan"]
        )
        if info.get("saltadas"):
            message += " %d variantes se dejaron originales." % len(info["saltadas"])
        return JSONResponse({"nombre": name, "texto": content, "msg": message, "tipo": kind})
    except Exception as exc:
        return error(exc)


@app.get("/health")
async def health():
    return {"ok": True, "app": "FORJA DRAKENX7", "modes": ["Armas", "Gloo FF MAX"]}


# Compatibilidad con rewrites de Vercel que pueden entregar la ruta con
# prefijos internos (/api/index.py/...) o con barra final.
@app.api_route("/{full_path:path}", methods=["GET", "POST", "HEAD", "OPTIONS"])
async def vercel_route_fallback(full_path: str, request: Request):
    # Vercel rewrites can replace the visible URL with /api/index.py.
    # vercel.json forwards the original public path in the `route` query.
    # Prefer that value so POST /gloo/generar is not mistaken for POST /.
    path = request.query_params.get("route") or request.query_params.get("__route") or request.url.path or "/"
    path = path.split("?", 1)[0].rstrip("/") or "/"

    # Algunas configuraciones/proxies conservan el nombre de la función
    # dentro del path. Quitarlo permite resolver las mismas rutas públicas.
    for prefix in ("/api/index.py", "/api/index"):
        if path == prefix:
            path = "/"
            break
        if path.startswith(prefix + "/"):
            path = path[len(prefix):]
            break

    if request.method in ("GET", "HEAD"):
        if path in ("/", "/index", "/index.html"):
            return await home()
        if path == "/app":
            return await core_page()
        if path == "/admin":
            return await admin_page()
        if path == "/health":
            return await health()
        if path == "/glb":
            return await model_glb(request)
        if path == "/tpl":
            return await template(request)
        # La interfaz es una aplicación de una sola página. Si Vercel
        # entrega una ruta web desconocida, devolver la interfaz evita
        # mostrar el JSON Not Found al abrir el sitio.
        if path not in ("/favicon.ico", "/robots.txt"):
            return await home()
        return Response(status_code=204)

    if request.method == "OPTIONS":
        return Response(status_code=204, headers={"Allow": "GET, POST, OPTIONS"})

    if request.method == "POST":
        if path == "/shader":
            return await shader(request)
        if path == "/generar":
            return await generate_weapon(request)
        if path == "/gloo/shader":
            return await gloo_shader(request)
        if path == "/gloo/generar":
            return await generate_gloo(request)

    return JSONResponse({
        "error": "Ruta no reconocida por FORJA DRAKENX7.",
        "ruta_recibida": request.url.path,
        "metodo": request.method,
        "rutas": ["/", "/admin", "/app", "/health", "/tpl", "/glb", "/shader", "/generar", "/gloo/shader", "/gloo/generar"],
    }, status_code=404)
