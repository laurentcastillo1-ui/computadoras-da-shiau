# COMPUTADORAS DA SHIAU — Tienda virtual
Proyecto académico de programación web (HTML5, CSS3 y JavaScript). Sin framework, servidor de base de datos ni pagos reales.

## Abrir en Visual Studio Code
1. Extrae el ZIP completo; conserva todas las carpetas.
2. Abre Visual Studio Code y selecciona **Archivo > Abrir carpeta > TIENDA_VIRTUAL**.
3. Instala la extensión **Live Server** si todavía no la tienes. Abre `bienvenida.html` (o `index.html`, que redirige a la bienvenida en la primera visita de cada pestaña), haz clic derecho y selecciona **Open with Live Server**.
4. Alternativa sin extensión: desde la terminal de VS Code, ejecuta `python -m http.server 8000` y abre `http://localhost:8000/bienvenida.html`. En Windows también puede funcionar `py -m http.server 8000`.
5. Mantén el mismo puerto y navegador para conservar carrito, perfiles, inventario y facturas. No se recomienda abrir los archivos con doble clic (el almacenamiento de URL file:// depende del navegador).

## Archivos
- `bienvenida.html`: saludo navideño con nieve animada y botón de entrada; se puede volver a abrir desde el pie de página.
- `index.html`: página principal, carrusel, categorías, marcas, destacados y ofertas.
- `productos.html`: catálogo de 75 productos iniciales, menú de 5 categorías y 10 subcategorías, filtros, buscador, orden y detalle ampliado.
- `carrito.html`: cantidades, eliminación, subtotal, ITBMS y total, entrega y pago simulado.
- `registro.html`: perfiles locales, selección por correo y cierre de perfil.
- `inventario.html`: alta, edición, eliminación, categoría/subcategoría, stock, fotografía y exportación CSV.
- `facturas.html`: historial de pedidos, factura simulada y botón de impresión/PDF.
- `contacto.html`: dirección, teléfono, correo, WhatsApp, mapa integrado y enlace de indicaciones de Google Maps.
- `css/estilos.css`: diseño adaptable y estilos de impresión.
- `css/navidad.css`: diseño de bienvenida y animación de copos.
- `js/navidad.js`: genera los copos y registra la entrada en la sesión.
- `js/catalogo.js`: 75 artículos iniciales, precios, marcas, subcategorías y existencias.
- `js/funciones.js`: comportamiento de la tienda, localStorage y eventos.
- `imagenes/`: logotipo GIF original y PNG, 75 ilustraciones locales y fuentes de fotografías de los 25 productos originales.
- `evidencias/`: cinco vistas estáticas renderizadas a partir del HTML y JavaScript; no son capturas de un navegador interactivo. Sustitúyelas por capturas reales para la entrega si el docente lo exige.

## Fotografías y animaciones
Los 25 productos originales tienen enlaces a fotografías comerciales de referencia identificados en `imagenes/fuentes.json`; los 50 artículos nuevos tienen ilustraciones locales de referencia (no fotografías verificadas). La imagen se carga desde Internet, y si el servidor remoto falla, se muestra una ilustración local claramente identificada. Se aplican efectos CSS de entrada y ampliación al pasar el cursor, y el carrusel tiene transición automática. Las fotografías no son GIF animados individuales. Las fotos no pudieron descargarse en el entorno de creación (red restringida); no se verificó que los 25 servidores permitan carga externa. Para descargar copias en tu equipo, puedes ejecutar `python descargar_fotos.py` desde esta carpeta (requiere Internet y permiso de uso de las imágenes). También puedes cargar fotos propias desde Inventario o editar `js/catalogo.js`. Desde esta versión, la migración incorpora una vez los 50 nuevos productos y clasifica los existentes sin sobrescribir sus precios, stock o cambios. Los cambios posteriores al archivo de catálogo no sustituyen automáticamente los datos guardados.

## Demostración de compra
1. En Registro, usa datos ficticios (p. ej. Cliente de prueba, cliente@example.com, 6000-0000).
2. En Catálogo, filtra Periféricos. Abre Mouse Logitech M185, añade dos unidades y ve al carrito.
3. Cambia la cantidad a tres. Selecciona envío a domicilio e introduce una dirección ficticia; selecciona Yappy (simulado).
4. Resultado esperado: subtotal B/. 38.85, ITBMS B/. 2.72, envío B/. 5.00, total B/. 46.57.
5. Confirma. Se genera una factura, se descuentan tres unidades del inventario (30 → 27) y se vacía el carrito.
6. En Facturas, pulsa Imprimir / Guardar PDF y elige Guardar como PDF en el diálogo del navegador.
7. En Inventario, agrega un artículo de prueba, modifícalo y elimínalo. Los cambios persisten en ese navegador.

## Pruebas y alcance
Se verificó la sintaxis de JavaScript con Node.js y se ejecutaron pruebas de lógica con un DOM simulado: 25 artículos, cinco categorías, búsqueda, ofertas, agregar/restar/eliminar, límites de stock, persistencia, cálculo de subtotal, impuesto, envío y total. El navegador disponible en el entorno bloqueó toda navegación, incluso local; por ello no se completó una prueba interactiva real ni capturas de Jellini. Se debe realizar la demostración anterior en Live Server para validar la interfaz y generar las capturas auténticas. No hay autenticación real, base de datos compartida, correo automático ni pagos reales. Las facturas carecen de validez fiscal. El ITBMS del 7% y envío de B/. 5.00 son supuestos de la simulación. El mapa y el enlace de indicaciones utilizan la dirección facilitada, no una ubicación comercial verificada. No ingreses datos personales reales.

## Referencia de análisis
Jellini: https://jellini.com/ ; catálogo https://jellini.com/shop/ ; contacto https://jellini.com/contacto/ ; preguntas frecuentes https://jellini.com/faqs/ . Consulta: 10 de diciembre de 2026. No se ha copiado su código ni identidad visual.

## Actualización: carrusel y marquesina
- Carrusel: arranca automáticamente al cargar `index.html`; cambia de producto cada 5 segundos con entrada horizontal y vuelve al primero al terminar.
- Marquesina: dos grupos idénticos de marcas se desplazan de derecha a izquierda en un ciclo de 24 segundos, de extremo a extremo y sin pausa al pasar el cursor.
- Ambos arrancan automáticamente incluso con movimiento reducido activado en el sistema, por solicitud del proyecto. Los controles de pausa manual siguen disponibles. El resto del sitio respeta dicha preferencia.

## Versión navideña
- La primera visita a index.html en cada pestaña redirige a bienvenida.html. El botón Entrar a la tienda abre index.html y evita que vuelva a aparecer el saludo al navegar por el catálogo. El enlace del pie permite verlo otra vez.
- Copos de nieve en movimiento automático e infinito, sin botón de pausa o reanudación, y diseño adaptable a móviles. No requiere imágenes externas para la bienvenida.
- Misión y visión propuestas para el proyecto, y enlace Cómo llegar en el pie de las siete páginas comerciales. El mapa de Contacto requiere Internet y utiliza la dirección suministrada.
- El informe y las evidencias estáticas anteriores se conservan como documentación de la versión original, no como capturas de las modificaciones navideñas.
- Pruebas de esta revisión: sintaxis de los dos scripts; inicio, avance y ciclo del carrusel en DOM simulado con intervalo de 5000 ms; redirección de bienvenida, entrada y retorno sin repetir el saludo; estructura HTML y enlaces locales. Chromium rechazó la navegación local (ERR_BLOCKED_BY_ADMINISTRATOR), así que la validación visual en navegador y la carga de Google Maps quedan pendientes.

## Versión 5: catálogo por categorías y subcategorías
- Se conservan las 5 categorías originales. Se crean 2 subcategorías por categoría (10 en total), cada una con 5 artículos adicionales; el catálogo inicial suma 75 artículos (25 anteriores + 50 nuevos).
- En Inicio y Catálogo, pasa el cursor sobre una categoría para desplegar sus subcategorías en escritorio. Pulsa la flecha para abrir/cerrar; en móvil se expande hacia abajo. Pulsa una categoría para ver todos sus artículos o una subcategoría para filtrar. Los números indican los artículos disponibles en el catálogo, incluidos los agotados.
- En Catálogo, también puedes usar los selectores de categoría y subcategoría, buscador y ofertas. En Inventario, el selector de subcategoría se adapta a la categoría y se exporta en el CSV.
- La migración mantiene la clave original de almacenamiento y agrega los códigos DS-026 a DS-075 una sola vez; conserva las existencias, los artículos editados y las eliminaciones previas, además del carrito, perfiles y facturas. Si cambias de puerto, dominio o navegador, el almacenamiento local será distinto.
- Los 50 artículos nuevos tienen precios y existencias ficticios e ilustraciones SVG locales. Puedes sustituirlas por fotos propias o URL de imágenes autorizadas mediante Inventario. No se incluyen fotografías verificadas nuevas.
- Pruebas: Node.js comprobó ambos scripts; Chromium con HTML/CSS/JS insertados directamente y almacenamiento simulado verificó recuento de 75 productos, filtros, búsqueda, alta al carrito, menú al pasar el cursor, migración conservando stock y eliminaciones, selector de inventario, carrusel de 5 segundos, marquesina y menú móvil a 390 px. La navegación HTTP local sigue bloqueada por el entorno, por lo que falta probar los enlaces entre páginas y el proceso completo desde Live Server. El informe Word y las evidencias originales se conservaron sin cambios.
