# FORJA DRAKENX7 + GLOO FF MAX — Vercel

## Contenido
- `forja_core.py`: motor original, conservado.
- `api/index.py`: adaptador FastAPI para Vercel.
- `requirements.txt`: dependencia del adaptador.
- `vercel.json`: envía las rutas web y API al mismo servicio.

## Publicación
1. Descomprime el ZIP.
2. Sube la carpeta `FORJA_DRAKENX7_VERCEL` a un repositorio GitHub.
3. Entra en https://vercel.com/new e importa ese repositorio.
4. Deja el directorio raíz del proyecto en la raíz del repositorio.
5. Pulsa Deploy. No configures un comando de build personalizado.
6. Abre el dominio que Vercel te entregue.

## Uso
- `/` abre la interfaz.
- `/health` comprueba el servicio.
- `/tpl?n=FF%20MAX` y `/tpl?n=FF%20NORMAL` sirven plantillas.
- `/glb` sirve el modelo de vista previa.
- `/shader`, `/generar`, `/gloo/shader` y `/gloo/generar` son las rutas de generación.

## Notas importantes
- La generación de armas descarga el JSON directamente en el navegador; Vercel no guarda archivos de forma persistente.
- La generación Gloo devuelve el archivo al navegador mediante la interfaz.
- El adaptador limita los cuerpos JSON a 4 MB para evitar superar el límite de solicitudes de funciones serverless.
- Las vistas 3D usan WebGL del navegador. En Android se recomienda Chrome actualizado.
- El proyecto conserva el motor Python y las opciones originales; el adaptador cambia la forma de servirlo, no convierte el motor a JavaScript.


### Corrección importante del enrutamiento
La regla de Vercel ahora conserva la ruta pública en el parámetro `route`. Esto evita que las peticiones POST de `/shader`, `/generar`, `/gloo/shader` y `/gloo/generar` lleguen al adaptador como si todas fueran `/api/index.py`. Después de reemplazar los archivos en GitHub, realiza un nuevo Deploy en Vercel.
