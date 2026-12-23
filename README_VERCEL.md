# FORJA DRAKENX7 + GLOO FF MAX — Versión final (Vercel + Firebase)

## Qué hay en la carpeta
- `forja_core.py`: motor original del generador (sin la función de foto).
- `api/index.py`: servidor FastAPI para Vercel. Sirve la entrada, el admin y el generador.
- `api/shell.py`: pantalla de entrada con key, login oculto del admin y panel de administración.
- `database.rules.json`: reglas de Realtime Database (ya tienen tu UID de admin).
- `requirements.txt` y `vercel.json`: configuración de despliegue.

## Rutas
- `/`: pantalla para ingresar la key. Es lo primero que ve cualquier persona.
- `/app`: generador. Solo se muestra con licencia activa.
- `/admin`: inicio de sesión del administrador (correo y contraseña) y panel.
- `/health`, `/tpl`, `/glb`, `/shader`, `/generar`, `/gloo/shader`, `/gloo/generar`: rutas técnicas del motor.

El admin se abre escribiendo `/admin` en la dirección del navegador.

## 1. Configurar Firebase (una sola vez)
1. Entra a https://console.firebase.google.com y abre el proyecto `web-dump-creator`.
2. **Authentication → Sign-in method**:
   - Activa **Anónimo**. Permite que cada visitante canjee su key sin crear cuenta.
   - Activa **Correo/contraseña**. Es para el admin.
3. **Authentication → Users → Add user**: crea tu cuenta de admin con tu correo y contraseña.
   Debe ser la cuenta con UID `yblhPd5u7mT11cVnlXVuAotMTr73`. Si Firebase le asigna otro UID, avísame y lo cambio en el código y en las reglas.
4. **Realtime Database → Reglas**: pega el contenido de `database.rules.json` y publica. Si ya tenías las reglas anteriores, reemplázalas por completo; la versión nueva es necesaria para el modo de 1 a 3 dispositivos.

## 2. Publicar en Vercel
1. Sube la carpeta `FORJA_DRAKENX7_VERCEL` a un repositorio de GitHub.
2. En https://vercel.com/new importa el repositorio. Deja la raíz del proyecto en la raíz del repositorio y no configures comando de build.
3. Pulsa **Deploy**.
4. Cada cambio posterior en GitHub necesita un nuevo Deploy.

## 3. Primer uso
1. Abre `/admin`, entra con tu cuenta de admin.
2. En **Keys** elige cantidad, días (escribe el número que quieras o usa los atajos), dispositivos permitidos (1, 2 o 3) y etiqueta. Pulsa **Generar** y copia la key o los datos.
3. Entrega la key al usuario. Él la escribe en `/` y entra al generador.

## Funciones del admin
- **Keys**: crear (hasta 50 a la vez), con duración personalizada y de 1 a 3 dispositivos. Cada tarjeta muestra estado (Libre, En uso, Pausada, Vencida), fecha de creación, fecha de activación y fecha de término.
  - **Copiar key** copia solo la key. **Copiar datos** copia la key con creación y vencimiento.
  - **Editar**: cambia etiqueta, días y dispositivos máximos. Si la key ya está activa, cambiar los días ajusta su vencimiento.
  - **Reset**: libera todos los dispositivos. Quien la use tendrá que volver a ingresarla. Los días no se reinician.
  - **Pausar / Reanudar**: mientras está pausada nadie puede entrar y el tiempo restante queda congelado. Al reanudar, sigue corriendo desde donde se quedó.
  - **Eliminar**: borra la key. Quien la estuviera usando pierde el acceso.
- Los días empiezan a contar desde el primer uso de la key, no desde que se crea.
- **Avisos**: publicar mantenimiento, aviso o urgente para todos. Puede tener fecha de fin. Se quita con un botón.
- **Actualizar**: subir el archivo `.py` con versión y notas. Los usuarios lo descargan desde el icono de descarga del generador.
- **Generador**: el admin también puede usarlo sin key.

## Notas de seguridad
- Cada key permite de 1 a 3 dispositivos (navegadores). Si el usuario cambia de equipo, el admin puede usar **Reset** para liberar los lugares ocupados.
- La licencia se verifica en el navegador. Para bloquear también el acceso directo a `/app` hay que verificar el token de Firebase en el servidor, con una cuenta de servicio.
- Las actualizaciones `.py` se descargan manualmente. Para que el servidor de Vercel cambie de código, hay que reemplazar el archivo en GitHub y volver a desplegar.
