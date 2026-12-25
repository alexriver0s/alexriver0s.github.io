# Alex Riveros — Soporte Técnico IT

Sitio web de servicios de soporte técnico IT.
**En vivo:** https://alexriver0s.github.io/

---

## 1. Qué hay en cada archivo

```
index.html                 La PORTADA en español: contenido y estructura
diagnostico-it/             Una página por servicio, para que Google
soporte-remoto/             muestre la que coincide con cada búsqueda
en/ pt/ fr/ zh/ gn/        La portada en otros idiomas (GENERADAS, no editar)
herramientas/              El programa que genera esas portadas
404.html                   Lo que se ve si alguien entra a un enlace roto
css/style.css              El ASPECTO: colores, tamaños, diseño responsive
js/i18n.js                 Las TRADUCCIONES a los 6 idiomas
js/script.js               El COMPORTAMIENTO: menú, año, selector de citas
og.png                     Imagen de vista previa al compartir el link
favicon.svg                Ícono de la pestaña del navegador
apple-touch-icon.png       Ícono al guardar la web en la pantalla de inicio
robots.txt / sitemap.xml   Instrucciones para Google
google11430691...html      Le prueba a Google que la web es tuya. NO borrar
.gitignore                 Archivos que Git NUNCA debe subir
```

---

## 2. El ciclo de trabajo (esto se repite siempre)

```powershell
cd "C:\Proyecto Alex\alexriver0s.github.io"

git status                          # ver qué cambió
git add .                           # marcar los cambios
git commit -m "Descripcion corta"   # guardar la foto
git push                            # subir a GitHub
```

La web se actualiza sola en unos 40 segundos.

**Antes de publicar, probá local:** abrí `index.html` con doble clic y mirá el
resultado en el navegador. No hace falta hacer commit para ver cómo quedó.

---

## 3. Cambios frecuentes

### Cambiar un precio

Hay que tocarlo en estos lugares:

1. `index.html` → `class="precio"` (hay 2) y el bloque `application/ld+json`
2. La página de ese servicio → `class="precio"` y `"price"` en su `ld+json`
3. Si cambia el detalle ("Visita de hasta 2 horas..."), también en
   `js/i18n.js` (`diag.precioDet`, `rem.precioDet`, etc.) en los 6 idiomas
4. Volver a generar los idiomas (ver abajo)

### Cambiar un texto

- **Portada:** en `js/i18n.js`, en los 6 idiomas (`es`, `gn`, `en`, `pt`,
  `fr`, `zh`), y el español también en `index.html`. Si cambiás solo el HTML
  vas a seguir viendo el texto viejo, porque i18n.js lo reescribe al cargar.
- **Páginas de servicio:** directo en su `index.html`. Están solo en español.

### Volver a generar las portadas en otros idiomas

Después de cambiar `index.html` o `js/i18n.js`:

```powershell
python herramientas/generar_idiomas.py
```

Necesita Python instalado (python.org). Actualiza `en/`, `pt/`, `fr/`, `zh/`
y `gn/`. El guaraní lleva `noindex` (Google no lo muestra) hasta que lo revise
un hablante nativo; cuando esté revisado, sacá `"gn"` de `SIN_INDEXAR` en ese
archivo y volvé a generarlo.

### Volver a ofrecer visitas de reparación (en pausa desde el 25/12/2026)

La tarjeta "Comercios y particulares", su página y su botón en la agenda se
sacaron en un solo commit. Para que vuelvan, buscá su código y revertilo:

```powershell
git log --oneline --grep="Pausar las visitas de reparacion"
git revert -X ours --no-edit CODIGO
git push
```

Después subí el número de `?v=` y, en Cal.com, volvé a mostrar la visita.

### Cambiar un color

Todo está en las variables de arriba de `css/style.css`:

```css
:root {
  --azul-profundo: #0b1f33;
  --acento:        #0ea5e9;
  --acento-oscuro: #0369a1;
}
```

Cambiás ahí y cambia en toda la web.

⚠️ Si cambiás colores, verificá el CONTRASTE en https://webaim.org/resources/contrastchecker/
El mínimo legible es **4.5:1** entre el texto y su fondo.

### Cambiar el número de WhatsApp

Buscá `595976527771` en `index.html` y en `js/i18n.js`. Formato: sin `+`,
sin espacios, sin guiones.

### Cambiar horarios o tipos de cita

Eso NO está en la web: se administra en https://cal.com (Event Types y
Availability). La web solo muestra el calendario.

Si cambiás el nombre de un evento en Cal.com, puede cambiar su "slug".
Entonces hay que actualizar el `data-cal="..."` de ese botón en `index.html`.

### Bloquear días en los que no querés trabajar

Creá un evento en Google Calendar marcado como **"Ocupado"**.
Cal.com lo lee y no ofrece ese horario. No hace falta tocar la web.

---

## 4. El problema de la caché (leelo, te va a pasar)

Los navegadores guardan copia de los archivos CSS y JS. Si publicás un cambio
y "no pasa nada", **primero sospechá de la caché, no del código**.

Por eso los archivos se cargan así:

```html
<link rel="stylesheet" href="css/style.css?v=9">
```

**Cada vez que cambies el CSS o el JS, subí ese número** (`v=10`, `v=11`...) en
`index.html`, en las 2 páginas de servicio y en `404.html`, y volvé a generar
los idiomas. Eso obliga a los navegadores a bajar la versión nueva.

Para probar vos mismo sin caché: modo incógnito, o agregá `?x=1` a la URL.

### Caché de las redes sociales

WhatsApp, LinkedIn y Facebook también guardan la vista previa. Si cambiás
`og.png`, el título o la descripción, forzá la actualización en:

- LinkedIn: https://www.linkedin.com/post-inspector/
- Facebook y WhatsApp: https://developers.facebook.com/tools/debug/

---

## 5. Reglas de seguridad

Este repositorio es **PÚBLICO**. Todo lo que subas lo puede ver cualquiera.

1. **NUNCA** pongas en esta carpeta: contraseñas, claves, tokens, IPs de
   clientes, diagramas de red de clientes, informes con datos reales.
2. **El historial de Git es permanente.** Si subís un secreto y después lo
   borrás, sigue siendo recuperable con `git log -p`. La única solución real
   es **rotar la credencial** (cambiar la contraseña, revocar el token).
3. El `.gitignore` bloquea `.env`, `*.key`, `credenciales*` y `/privado/`.
   Si necesitás guardar algo sensible cerca, poné `/privado/` — Git lo ignora.
4. Mantené el **2FA activo** en tu cuenta de GitHub. Es el único acceso real
   que existe a esta web.

---

## 6. Verificar que todo sigue bien

Cada tanto, o después de un cambio grande:

| Qué revisar | Dónde |
|---|---|
| Velocidad y buenas prácticas | https://pagespeed.web.dev/ |
| Contraste de colores | https://webaim.org/resources/contrastchecker/ |
| Vista previa al compartir | Post Inspector de LinkedIn |
| Que la agenda bloquee bien | Reservá una cita de prueba y después cancelala |

Última auditoría (25/12/2026): 9 páginas, 0 violaciones WCAG 2.1 AA
detectadas por axe-core, y contraste de la portada medido aparte (axe no puede
evaluar textos sobre degradados).

---

## 7. Que Google te encuentre

1. **Google Search Console** (https://search.google.com/search-console): la web
   está registrada con tu cuenta de Google. Muestra qué busca la gente antes de
   llegar. El archivo `google11430691daab9281.html` mantiene la verificación:
   si lo borrás, Google deja de mostrarte los datos.
2. **Perfil de Empresa en Google** (https://business.google.com): es lo que
   aparece en el mapa. Elegí "voy a donde está el cliente" y ocultá la
   dirección de tu casa. El nombre va sin palabras clave agregadas.
3. Si sumás una página, agregala a `sitemap.xml` y enlazala desde la portada.

---

## 8. Si algo se rompe

Git guarda todas las versiones. Para volver atrás:

```powershell
git log --oneline          # ver el historial, copiar el codigo de la version buena
git checkout CODIGO -- .   # traer todos los archivos de esa version
git commit -m "Revertir al estado anterior"
git push
```

Nada de lo que hagas es irreversible mientras hayas hecho commit.
