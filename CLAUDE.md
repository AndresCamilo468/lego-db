# Catálogo Speed Champions: contexto del proyecto

Página en español con los sets LEGO Speed Champions agrupados por año (2015 a 2027). Nació como artifact en claude.ai y se migra a un repo de GitHub para poder mostrar imágenes reales de cada set.

## Objetivo de esta etapa

1. Crear el repo en GitHub y subir este proyecto.
2. Mostrar una foto real por set, manteniendo el render 3D como respaldo.
3. Publicar el sitio (GitHub Pages sirve: es estático y no necesita build).

## Estado actual

- Líneas: Speed Champions, Technic, Disney, Minecraft, Architecture e Icons, más la categoría Batman.
- Buscador por nombre, número o año; filtros por marca, categoría y estado; orden por año; navegación por año.
- Cada tarjeta muestra imagen, nombre, número, piezas, precio de lanzamiento en EE. UU., estado y carrusel de imágenes y menú "Comprar".
- Tema claro y oscuro. Funciona en celular (dos columnas) y escritorio.
- Imágenes actuales: renders 3D propios. Evocan el tipo de auto y sus colores, no replican el set. Los emblemas y patrocinadores son inventados.

## Archivos

| Ruta | Qué es |
|---|---|
| `index.html` | Página principal: portada, las líneas y vistas compactas de famosos, deseados, comprados, lo que viene y lo que se va |
| `speed-champions.html`, `technic.html` | Una página por línea (Technic todavía sin sets) |
| `inventario.html` | Sets con `"comprado": true` en `sets.json`, por línea |
| `batman.html` | Categoría Batman: sets con `Batman` en `detalles.tema` |
| `disney.html` | Línea Disney (temas Disney de Rebrickable) |
| `minecraft.html` | Línea Minecraft |
| `architecture.html`, `icons.html` | Líneas Architecture e Icons (Icons incluye los temas Icons, Creator Expert y Modular Buildings de Rebrickable; sin Botanicals ni Seasonal) |
| `todos.html` | Todos los sets, con filtro por línea y categoría (`?d=Ferrari` abre una categoría) |
| `famosos.html` | Sets con `"famoso": true` (selección a mano), por línea (marco rojo; doble si además es comprado o deseado, con dorado o azul por fuera) |
| `deseados.html` | Sets con `"deseado": true`, por línea (marco azul) |
| `js/app.js`, `css/site.css` | Menú, pie, catálogo, carrusel y ficha; estilos y portadas (fondos SVG propios). Sin build |
| `img/<numero>.webp` | Render de cada set, 512×328 |
| `img/tiendas/` | Íconos de los botones de compra |
| `img/portadas/` | Imágenes de portada (LEGO, Lucasfilm, DC) que entregó el dueño del repo |
| `img/hero.webp` | Portada anterior; la página ya no la usa |
| `img/favicon.png`, `img/icono-180.png` | Ícono del sitio |
| `data/sets.json` | Los datos de los sets; `foto` apunta a miniaturas de `cdn.rebrickable.com` (URL tomadas de su `sets.csv.gz`), con su `foto_credito` |
| `render/cars.py` | Modela y renderiza los autos con Blender (`bpy`) |
| `render/hero.py` | Render de la portada |
| `render/conv.py` | Ajusta color y convierte los PNG a WebP en `img/` |

`data/sets.json` es la única fuente de datos (todas las líneas): la leen `js/app.js` y `render/cars.py`. Cada set tiene: `numero` (único), `linea`, `nombre`, `anio`, `piezas`, `precio_usd`, `lanzamiento` (AAAA-MM-DD), `retiro` (AAAA-MM, previsto), `descripcion`, `fotos` (lista de `url`, `texto`, `credito`), `coleccion` (`"comprado"`, `"deseado"` o `null`), `famoso` (`true` si se eligió como famoso; aparte de `coleccion`), `detalles` (objeto con `tipo`, uno solo por set, y las listas `tema` y `marca`; editables a mano; el orden de los tipos está en `TIPOS` de `js/app.js` y dentro de cada año y en las listas se ordena por tipo), `promocional` (`true` solo en los promocionales) y, solo si tiene render, `render` (autos: `tipo`, `color`, `acento`). Lo que no se sabe va en `null` o lista vacía y la página muestra «Sin información». El estado de venta no se guarda: se calcula con las fechas.

Las pestañas son subconjuntos de esa base y se actualizan solas al agregar sets: **Todos** (por año, con etiqueta de línea), **línea** (por año), **categoría** (`data-cat` en el `<body>`; por año, con etiqueta de línea), **Comprados**, **Deseados** y **Famosos** (listas por línea, con etiqueta de año). Una línea nueva necesita su nombre en `LINES` de `js/app.js`; no lleva pestaña propia salvo que se pida.

Como la página usa `fetch`, no funciona abriendo el archivo directamente. Para verla en local: `python -m http.server`.

El último paso del carrusel es el render, si existe. La ficha de cada set (`#set-<numero>`) arma enlaces a LEGO US, `tiendalego.com.co`, Amazon y Mercado Libre Colombia; no se han probado uno por uno.

## Lógica de estado

Se calcula con la fecha del visitante, así que cambia sola:

- **Por salir:** la fecha de lanzamiento es futura.
- **A la venta:** ya salió y el mes de retiro previsto no ha pasado.
- **Descontinuado:** el mes de retiro ya pasó, o es promocional sin fecha (75995).
- **Sin información:** no hay fechas (casi todo Technic).

Al 28 de diciembre de 2026: 29 a la venta, 12 por salir, 72 descontinuados.

Precio (EE. UU.), lanzamiento y retiro de Technic, Disney, Minecraft, Architecture e Icons vienen de BrickRanker (29 de diciembre de 2026); Speed Champions, de las fuentes de abajo. BrickInvesting prohíbe en su `robots.txt` el acceso a los bots de Anthropic: no usarlo.

## Fotos reales: lo que hay que resolver

- En claude.ai no se podía: los artifacts bloquean imágenes de otros sitios. Fuera de ahí no existe ese bloqueo.
- Las fotos de producto son de LEGO o de quien las tomó. Enlazarlas o dar crédito no equivale a tener permiso. Está **sin verificar** qué permiten LEGO y Brickset.
- Antes de usar fotos, leer las condiciones vigentes de la fuente elegida. Brickset tiene una API para desarrolladores; hay que confirmar si sus condiciones cubren mostrar imágenes, si exigen crédito y si permiten enlazarlas directamente.
- Opciones claras: fotos propias, fotos con autorización, o fotos con licencia abierta que cubra este uso.

Implementación sugerida:

1. Llenar `foto` y `foto_credito` por set en `sets.json`.
2. Si hay `foto`, mostrarla con su crédito; si falta o falla (`onerror`), usar `img/<numero>.webp`.
3. Reservar el espacio (`aspect-ratio`) y mantener `loading="lazy"`.
4. Si se usa una API, no poner la clave en el sitio ni en el repo: consultarla con un script local o una GitHub Action con secretos, y guardar solo el resultado permitido.

## Datos: origen y pendientes

Fuentes: Wikipedia, BrickInvesting, Brick Fanatics y Brickonomics, consultadas el 28 de diciembre de 2026.

- Las fechas de retiro son previsiones de esos sitios, no anuncios de LEGO.
- Los precios son de EE. UU. No se revisó la disponibilidad en Colombia.
- Los enlaces a LEGO.com y Brickset se arman con el número del set y **no se probaron uno por uno**.
- Verificar el nombre del 76903: las fuentes dicen Corvette de 1969, pero podría ser 1968.
- Excluidos a propósito: paquetes que solo agrupan sets ya listados, el 10248 (no es de esta línea) y el 76913 (no se encontró evidencia de que saliera a la venta).

## Regenerar los renders (opcional)

    pip install bpy pillow
    python render/cars.py 77280 77267   # sets puntuales; sin números, solo los que falten
    python render/hero.py
    python render/conv.py

`bpy` 5.3.1 se usó con Python 3.13. Cada render tarda unos 10 segundos en 2 núcleos. Los PNG quedan en `render/out/` (ignorado por git). La forma de cada auto se define en las líneas `o('<numero>', ...)` de `cars.py`. Muchos sets comparten carrocería.

## Criterios a mantener

- Interfaz en español.
- Estética de juguete de bloques: rojo de carreras, colores vivos, studs visibles, base de color distinto por año.
- Nada de scroll horizontal en celular; botones de al menos 44 px en los controles.
- Conservar el aviso del pie: página de aficionados, sin relación con el Grupo LEGO.
- No usar logos de marcas en los renders.

## Primer mensaje sugerido para Claude Code

> Lee CLAUDE.md. Crea un repo privado en GitHub llamado speed-champions con este proyecto. Luego revisa las condiciones de la API de Brickset sobre imágenes y propón cómo mostrar una foto real por set, con el render como respaldo. No publiques el sitio hasta que yo lo apruebe.
