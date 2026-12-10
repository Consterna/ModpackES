# Cambios

Todos los cambios importantes de ModpackES quedan en este archivo. El formato sigue
[Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/) y las versiones siguen
[Versionado Semántico](https://semver.org/lang/es/).

## [Sin publicar]

## [2.3.4] - 2026-12-10

### Agregado

- **Política de privacidad** ([docs/privacidad.md](docs/privacidad.md)): qué se manda al motor de traducción, qué
  consulta el aviso de versión nueva y qué se queda en el PC. El instalador la muestra antes de instalar.
- **Política de firma de código en el README** (español, inglés y chino), con los roles que pide SignPath
  Foundation para firmar el ejecutable.
- **Lo que sigue dentro de los capítulos JSON5 de FTB Quests 26.x**, que antes quedaba en inglés con un aviso: el
  texto de una recompensa de aviso (`toast`), el mensaje de bloqueo de `data.json5`, los nombres y descripciones de
  los objetos de recompensa (también los que tienen color o estilo, `{text: …}`) y el nombre de las cajas de botín.
  Se traduce en el sitio, con copia de seguridad, y solo cambian esas cadenas: los comentarios, el orden y el resto
  del archivo quedan igual. Como en SNBT, no se toca lo que pide una tarea ni una recompensa que da ese mismo objeto.

### Cambiado

- La release espera hasta 60 minutos a que se apruebe la firma en SignPath (antes, 10), porque la aprobación es
  manual. Las notas de una release firmada enlazan la política de firma y la de privacidad.

### Corregido

- **OpenRouter con un modelo que no admite el esquema JSON ya traduce.** Ningún proveedor de ese modelo aceptaba
  la salida con esquema, OpenRouter respondía 404 «No endpoints found…» y la app decía que no encontraba el modelo,
  aunque «Probar conexión» lo listaba. Ahora pasa a JSON simple, como ya hacía con un 400 del mismo tipo.
- **Un modelo con un nombre inválido ahora da error.** OpenRouter responde 400 «… is not a valid model ID», la app
  lo tomaba por un pedido demasiado grande, partía el lote hasta el final y terminaba «bien» con 0 textos
  traducidos. Ahora avisa que no reconoce el modelo. Un 400 sin ningún motivo (lo que responde OpenRouter a una
  clave mal guardada) también es fatal y sugiere revisar la clave.
- **`clave guardar` ya no guarda un pegado fallido.** En la terminal de Windows, Ctrl+V no pega en el aviso oculto
  y dejaba como clave el carácter de control 0x16. La línea de comandos y la ventana rechazan ahora una clave con
  caracteres de control o de menos de 8 caracteres (salvo en «Otro compatible con OpenAI»), sin guardar nada, y
  explican que hay que pegar con clic derecho.
- **La línea de comandos manda la clave opcional de «Otro compatible con OpenAI».** La ventana sí la mandaba; la
  línea de comandos solo leía la clave de los motores que la exigen, así que un servidor propio con clave
  (vLLM, Groq, Together…) respondía 401.
- **«Probar conexión» con el servidor local apagado da el mensaje de siempre** («¿Está abierto Ollama…?») en vez
  del error de Windows en crudo (`WinError 10061`).

## [2.3.3] - 2026-12-02

### Agregado

- **El README y la política de seguridad, también en inglés y en chino** ([README.en.md](README.en.md),
  [README.zh-CN.md](README.zh-CN.md)), con un selector de idioma arriba. La app sigue en español: el README en
  inglés lo explica en las preguntas frecuentes.
- **Guía para publicar una versión** ([docs/publicar-version.md](docs/publicar-version.md)): CHANGELOG, número de
  versión, etiqueta y qué hace el workflow de release, enlazada desde CONTRIBUTING.
- **Pruebas Java para el wrapper del mod de apoyo** (`ModpackESRuntime`, una por familia de loader: Forge,
  Fabric y NeoForge): que las variantes de idioma se eligen bien y que un fallo inesperado nunca rompe el juego
  y se anota una sola vez, la garantía que ya prometía el código pero que nadie probaba todavía.

### Corregido

- **El mod de apoyo ya no se puede trabar con plantillas de muchos `%s`.** Una plantilla con varios marcadores
  separados por el mismo texto corto, comparada con un texto largo que no le corresponde, hacía que la expresión
  regular probara cada forma de repartir el texto entre los marcadores: con 8 marcadores y 40 caracteres ya tardaba
  más de 200 ms, y crecía sin control (más de un millón de veces más lento con solo 40 caracteres más). Ahora cada
  marcador seguido de texto fijo se busca sin volver atrás una vez encontrado, así que el motor ya no tiene que
  retroceder y probar otro reparto: sigue eligiendo el mismo reparto de los datos que antes, pero en tiempo lineal
  (hallazgo H-018 de la auditoría, que había quedado como sospecha; confirmado y corregido).
- **Una clave de `.lang` que empieza con `#` ya no se pierde en silencio.** El juego lee esa línea como un
  comentario, así que la clave no se puede guardar en ese formato: ahora no se escribe y queda un aviso en el
  registro (hallazgo H-007).
- **Repetir una traducción ya no reescribe la marca del pack si nada cambió.** `traductor_es.json` llevaba una
  fecha nueva (la propia y la del índice de cambios) aunque los textos fueran idénticos byte a byte; ahora, si
  lo único distinto sería la fecha, el archivo no se toca (hallazgo H-009).
- **`--version` en el `.exe` de la ventana ya no abre la ventana.** Antes se quedaba esperando (solo
  `--autoprueba` tenía un camino aparte); ahora imprime la versión y termina, como el paquete de Python instalado
  (hallazgo H-017; la otra mitad, un proceso hijo huérfano de PyInstaller en modo «onefile», ya no aplica desde
  que el portable pasó a ser una carpeta en vez de un `.exe` suelto).

## [2.3.2] - 2026-11-28

### Corregido

- **El glosario ya no entra en rutas, ids ni comandos.** El arreglo automático de los términos que el modelo dejó en
  inglés los buscaba también dentro de identificadores, porque tomaba `_`, `:` y `/` como separadores de palabras.
  Así, en un libro de Botania, «fire» se volvía «Fuego» dentro del enlace `$(l:tools/fire_rod)` y el enlace quedaba
  roto. Pasaba también con `minecraft:golden_axe` (que salía `minecraft:golden_Hacha`), `#forge:seeds`,
  `import_rewards_from_chest` y nombres como `<Stick_God>`. Ahora la búsqueda y el reemplazo dejan fuera las macros de
  Patchouli, los ids y etiquetas, los nombres con guion bajo, los comandos y los enlaces. Lo encontró la comparación de
  Farming Crossing 4 con su traducción anterior (ver [docs/calidad.md](docs/calidad.md)). Las traducciones ya
  guardadas con un enlace o un id dañado se vuelven a pedir solas en la próxima traducción, porque no conservan sus
  códigos. Las de un nombre con guion bajo (`import_rewards_from_Cofre`) hay que corregirlas en
  «Más ▸ Correcciones…».
- **«Chicken» y «Key» ya no fuerzan un solo sentido.** El glosario los ofrecía como pista («Gallina», «Llave») para
  cualquier texto que los contuviera, aunque el juego los traduce distinto según el contexto: «Chicken» es la
  criatura o la comida, y «Key» es el objeto o la tecla del teclado. Así, «Chicken Nugget» salía como «Nugget de
  Gallina» y «Backspace Key:» como «Llave Retroceso:». Ahora esos dos términos solo se exigen cuando el texto es
  exactamente la palabra sola; el resto de las veces el modelo decide por contexto. Verificado con los textos
  reales de Farming Crossing 4 (ver [docs/calidad.md](docs/calidad.md)) y con el mod `controlling` (atajos de
  teclado) y `mobz` (que armaba «Foca Llave» en vez de dejar decidir al modelo) del corpus de auditoría.
- **La máscara ya protege los nombres con guion bajo antes de traducir, no solo después.** Un argumento de comando
  que no es `tellraw`/`title`/`say` (como el objetivo de `/trigger`) quedaba expuesto al modelo, que lo traducía
  como si fuera una frase: `/trigger as_help` salía `/trigger como_ayuda`. Visto también en un libro con una ruta
  de configuración (`liquified_experience.preferred_fluid`) y en una misión con un id de ítem (`barcode_reader`)
  del corpus de auditoría.

### Nota

- **Cierra el ciclo de estabilización** del 26 de noviembre: los tres fallos de proceso que había dejado la
  retraducción de Farming Crossing 4 ya están corregidos y verificados (`scripts/verificar.py`, la puerta de
  calidad, `foto_corpus.py` sobre el corpus de auditoría y una hoja de revisión humana nueva con 95 textos, 0
  «Leve» y 0 «Grave»). Ver [docs/calidad.md](docs/calidad.md). A partir de acá, ninguna fuente, loader ni función
  nueva hasta que el usuario pida reabrir ese trabajo; si aparece un fallo en algo que ya existe, se corrige de
  inmediato.

## [2.3.1] - 2026-11-23

### Cambiado

- **google-genai 3** (antes 2.34). La versión 3 usa por defecto la API `v1` de Gemini, que no tiene todo lo que usa
  la app: con ella, un pedido de traducción volvía vacío sin dar error. La app fija la API `v1beta`, la misma de
  antes, y se comprobó con la API real (un lote traducido y un trabajo por lotes creado y cancelado). El cliente HTTP
  de Google pasa a `httpx2`, que usa los certificados de Windows.

### Seguridad

- **Una `uxtheme.dll` falsa junto al programa ya no se carga.** En la 2.3.0, al sacar del programa los paquetes de desarrollo cambió el orden de carga, y Windows buscaba `uxtheme.dll` primero en la carpeta del programa. Ahora se carga desde System32 antes de abrir la ventana, como `dwmapi.dll`, y la prueba del programa planta una copia falsa de cada una. Para aprovecharlo había que escribir dentro de la carpeta del programa.

## [2.3.0] - 2026-11-23

### Agregado

- **Misiones de FTB Quests 26.x**, que guardan sus textos en JSON5, en carpetas por idioma
  (`config/ftbquests/quests/lang/<idioma>/**/*.json5`). Se escribe cada variante de español con las mismas rutas
  que el inglés, y se respeta lo que el modpack ya trae traducido. Una clave que falte la completa el juego con el
  idioma de reserva. Lo que sigue dentro de los capítulos JSON5 (el aviso de una recompensa, el mensaje de bloqueo,
  los nombres de las recompensas) todavía queda en inglés, y el registro lo dice.
- **Fuentes de texto que antes quedaban en inglés**, encontradas al auditar 47 modpacks reales (ver [docs/cobertura.md](docs/cobertura.md)). Cada una va en su propio módulo, después de los anteriores y sin alimentar el glosario, así que los pedidos de lo que ya se traducía no cambian. Las respuestas grabadas de los bancos de calidad dan exactamente lo mismo que antes.
  - **Menú principal de FancyMenu y Drippy:** el texto de los botones y de los textos del menú, en los diseños v3 y v2. Se cambia solo el valor de esas líneas. Los marcadores de FancyMenu (`{"placeholder":…}`), los colores `%#…%` y el salto `%n%` vuelven exactos, y lo que ya usa una clave de idioma se deja. Aparece en 24 de los 47 packs.
  - **Opciones de los shaderpacks** con Iris u Oculus. Su idioma va al resource pack, en un espacio propio: Iris usa una clave del shaderpack solo si el idioma del juego no la tiene. Una clave que dos shaderpacks usan con distinto texto no se traduce, y el español que trae un shaderpack se copia. Aparece en 13 packs, con hasta 2.000 textos cada uno.
  - **Descripción de cada mod** en la lista de mods, con las claves que leen Mod Menu (`modmenu.descriptionTranslation.<id>`) y NeoForge desde 1.20.4 (`fml.menu.mods.info.description.<id>` y `neoforge.screen.mods.info.description.<id>`). Forge no tiene clave para eso.
  - **Textos del propio loader (NeoForge o Forge):** sus menús, comandos y los nombres de las etiquetas comunes (espacio `c`). Su jar vive en `libraries/` del launcher, fuera de `mods/`, y se busca ahí (Prism, MultiMC, CurseForge, Modrinth App, ATLauncher, oficial). El español que trae el loader se copia a las variantes que no lo tienen (NeoForge trae `es_es`, no `es_mx`) y se traduce el resto. Lo encontró la sonda dentro del juego: en NeoForge 1.21.1 con `es_mx` había unas 750 claves en inglés.
  - **Origins:** nombre y descripción de orígenes, poderes y capas, con la clave que usa cada versión (leído en el código de Origins, Apoli y sus ports). Hasta Origins 1.10 y en el port de Forge es el texto mismo; desde 1.13, `origin|power|layer.<espacio>.<ruta>.<campo>`. Todo va al resource pack: no se reescribe ningún archivo de datos.
  - **Idioma de FancyModLoader** en NeoForge (el `lang/` de la raíz de su jar, con los mensajes de la pantalla de carga y de error). Si hay varias versiones en `libraries/`, se usa la que pide la versión de NeoForge de la instancia; si no se sabe, no se adivina.
  - **Menú principal de CustomMainMenu** (1.12): los botones, las etiquetas y los splash de `config/CustomMainMenu/*.json`, en su lugar y con copia. Lo que ya es una clave lo traduce el juego; las fuentes `web:` y `file:` y los marcadores `#modsloaded#` quedan exactos.
  - **Anuncio de servidor de BisectHost Menu** (`config/bhmenu-client.toml`): el título y la descripción del banner, línea por línea y con copia, salvo que el pack use archivos de idioma. El código de un cupón llega exacto.
- **Textos que faltaban en fuentes que ya se traducían.** Cada uno va en un pedido aparte, con el tono de la interfaz, así que los lotes y las pistas de lo demás no cambian. Un texto que también aparece en otro lado se traduce una sola vez.
  - **FTB Quests:** el nombre y la descripción de los objetos que se dan como **recompensa** (`display.Name`/`Lore` hasta 1.20.4, también en los capítulos `.nbt` de 1.12, y los componentes `custom_name`, `item_name` y `lore` desde 1.20.5). Los de las **tareas** no se tocan: FTB Quests compara el NBT del objeto entregado y cambiarlo rompería la misión. El título y la descripción de las misiones y tareas se traducen como siempre.
  - **Patchouli:** los campos que una plantilla propia del mod muestra como texto, como el `heading` de Blood Magic o el `a.heading` de una plantilla incluida. Se lee la plantilla para saberlo; lo que va dentro de una frase («Cost: #syphon# LP») no se toca.
  - **KubeJS:** el nombre de los grupos de REI (`REIEvents.groupEntries` y `onEvent('rei.group')`), no su id.
- **Auditoría de cobertura** (`scripts/auditoria/`), una herramienta de desarrollo:
  - un corpus de packs enteros de Modrinth y FTB, verificados por hash;
  - un inventario de todo el texto que no usa el código de la app;
  - la comparación con lo que la app recoge, el «antes» medido con otra copia del código;
  - la foto del corpus traducido con el simulador, con la prueba de que restaurar deja los bytes originales;
  - una puerta de regresión de la calidad con las respuestas grabadas;
  - el análisis de lo que vuelca una sonda dentro del juego.
  - fuzzing de los parsers de formatos (`fuzz_parsers.py`), que el workflow manual «Fuzzing» corre 1 h por parser en GitHub Actions.
- **Perfiles de calidad** («Calidad» en la ventana y `--calidad` en `analizar` y `traducir`). El análisis estima el costo de cada uno:
  - **Equilibrado** (por defecto): después de traducir, lo que quedó con dudas (cifras distintas, un paréntesis sin cerrar, usted, inglés, un término del glosario…) se corrige una vez explicando qué falló. La corrección se queda solo si pasa las reglas y un juez a ciegas la prefiere en los dos órdenes; si no, queda la primera, marcada. Cuesta cerca de un 5 % más.
  - **Máximo:** además, cada texto corto (6 palabras o menos: nombres, botones) se traduce tres veces en lotes distintos. Gana la traducción en que coinciden dos; si no coinciden, gana la de mejor promedio entre tres señales (dudas del control de calidad, términos del glosario y parecido con las otras), y el texto queda marcado para revisarlo. También activa la revisión de misiones y libros. Cuesta un 30 % más, más la revisión. Con Gemini 3.8 Flash no mejoró de forma medible (ver [docs/calidad.md](docs/calidad.md)): queda como opción.
  - **Económico:** solo los arreglos automáticos, como hasta ahora.
- **La revisión de misiones y libros ya no acepta a ciegas lo que rehace:** la versión nueva tiene que ganarle a la anterior ante un juez que no sabe cuál es cuál, en los dos órdenes. Un modelo que corrige su propia traducción tiende a cambiar cosas que estaban bien.
- **Control de calidad determinista** después de cada traducción, con las ideas de las herramientas de QA de la industria y las convenciones del español de Minecraft:
  - Se arregla solo lo que no tiene riesgo: espacios dobles o antes de la puntuación, caracteres invisibles, una palabra repetida seguida, «¿» y «¡» que faltan en una frase única, el «:» o los «...» finales que se perdieron (el juego escribe «...», no «…»), las comillas del dialecto (es_es «», es_mx "") si el original las tiene, y meses y días con mayúscula a mitad de frase. Los códigos de formato no se tocan.
  - Queda como duda, para revisarlo: cifras distintas del original (con tolerancia a «1,000» = «1.000» y a las cifras escritas con letras), paréntesis o corchetes sin pareja, formas de usted (el juego tutea), palabras en inglés que quedaron, y frases que se perdieron.
  - Las mayúsculas de título en un nombre («Espada de Diamante») solo se informan: medido sobre las respuestas grabadas, bajarlas acertaba 3 veces y fallaba 10 (nombres propios como «Wither»).
  - Al terminar, la lista completa de lo dudoso se guarda en un CSV (`informes/dudosos-<pack>-<fecha>.csv` en la carpeta de datos) y el registro dice cuántos arreglos de forma se hicieron.
- **Importar un resource pack también trae sus libros de Patchouli:** cada archivo del libro en español se empareja con el mismo archivo en inglés del mod, campo por campo, y solo si los dos tienen la misma forma.
- **Pista para las escenas de Ponder** (Create): las claves `*.ponder.*` llegan al motor como «texto de una escena de Ponder», para que traduzca frases cortas que explican lo que se ve.
- **Scripts de CraftTweaker** (`scripts/*.zs`): tooltips (`addTooltip`, `addShiftTooltip`), nombres (`displayName`, `setDisplayName`), descripciones de JEI (`addDescription` en 1.12, `addInfo` desde 1.16) y el texto de `game.setLocalization`. Ids, claves, comparaciones y comentarios no se tocan; queda copia de seguridad.
- **Loot tables e item modifiers:** el nombre (`set_name`), las líneas de descripción (`set_lore`) y, desde 1.20.5, `custom_name`, `item_name`, `lore` y las páginas de los libros escritos de `set_components`, en cualquier datapack. Lo que va como JSON dentro de una cadena se traduce por dentro y sigue siendo una cadena.
- **Nombres propios coherentes en misiones y libros:** los nombres con mayúscula que se repiten en varias frases («Arachnarch», «Bronze Dungeons») se deciden una sola vez antes de traducir y se fijan en el glosario del pack. El nombre de un jefe, una criatura única, una dimensión o un mod se deja igual. Antes un texto decía «Arachnarch» y otro «Aracnarca».
- **Versión aparte para España** (opcional; casilla en «Opciones avanzadas» y `--tambien-es-es`): el español elegido sigue yendo a todos los archivos de español salvo `es_es`, que recibe su propia traducción con los nombres del juego en es_es («Roca», «objeto»…). Solo con lo que tiene un archivo por idioma (mods, libros y la carpeta `lang/` de FTB Quests); los scripts y las misiones de los capítulos tienen un solo idioma. El análisis suma su costo, que es el de otra traducción la primera vez; después sale de la memoria. Cada texto de España va con la traducción latinoamericana como referencia, para que las dos versiones dejen sin traducir los mismos nombres y solo cambie lo que en España se dice distinto. Una palabra que no es del juego («inframundita») se corrige también en la traducción final.
- **Paquete de traducción compartible** (`.modpackes.zip`): «Más ▸ Exportar paquete de traducción…» y `modpackes paquete exportar` guardan la parte de la memoria que usa el modpack, tus correcciones de esos textos, tu glosario y los datos del pack (nombre, versión, Minecraft, dialecto, modelos y si se revisó). «Más ▸ Importar traducción…» y `modpackes paquete importar` lo aplican sin llamar a ningún motor; no pisan tus correcciones ni tus términos, descartan textos dañados (códigos cambiados, vacíos, enormes) y avisan si el paquete es de otro modpack, otra versión u otro Minecraft. Si faltan textos, la ventana dice cuántos quedan en inglés y ofrece traducirlos con el motor. Si se tradujo también la versión de España, el paquete la lleva en archivos aparte (un paquete viejo sigue sirviendo) y al aplicarlo `es_es` recibe la suya.
- **Importar un resource pack en español** (`.zip` o carpeta), aunque no esté activo en `options.txt`: sus textos se emparejan con el inglés de los mods de la instancia y pasan a la memoria, y luego se escribe la traducción sin gastar.
- **Pack listo para publicar:** «Exportar pack…» y `modpackes exportar` agregan `pack.png`, un `LEEME.txt` con aviso de traducción automática, si se revisó, los motores usados y créditos, la versión del modpack en el nombre del archivo (`Traduccion_ES_<pack>_<versión>.zip`) y `supported_formats` en el `pack.mcmeta` de 1.20.2 a 1.21.8. El kit de servidor lleva el mismo pack. El pack anota en su marca qué motores tradujeron algo.
- **Qué cambió desde la última traducción** (`modpackes cambios RUTA [--json]`; solo lee). Al actualizar un modpack, lista por mod y por archivo de misiones, libro o script las claves nuevas, las que cambiaron y las borradas, y estima el costo de traducir solo esa diferencia (lo que ya está en la memoria no cuenta). Al volver a analizar, la ventana muestra un resumen debajo del costo y `analizar` lo muestra en la consola. Cada traducción guarda en la marca del pack un índice con un hash corto de cada texto en inglés. Si el pack es de una versión anterior y no tiene índice, se compara con la memoria. Sigue la idea del `update` de [UpLang](https://github.com/QianFuv/UpLang), que compara el `en_us` viejo con el nuevo; aquí la comparación solo informa y «Traducir» aplica la diferencia.

- **Glosario del usuario desde la línea de comandos:** `modpackes glosario listar | agregar INGLÉS ESPAÑOL | quitar INGLÉS | importar ARCHIVO.json`. Son los términos (y los nombres que no se traducen) que quieres que salgan siempre igual; mandan sobre todo lo demás y, si faltan en una traducción, el texto se reintenta.

- **Texto escrito en el código de los mods** (opcional, apagado por defecto): la app traduce las frases que encuentra en el código Java de los
  mods y las guarda en una tabla del resource pack; el nuevo mod de apoyo **ModpackES Runtime** (solo cliente, para Forge 1.12.2, 1.16.5, 1.17.1, 1.18.2, 1.19.2 y 1.20.1, NeoForge 1.20.1, de 1.21 a 1.21.11 y de 26.1 a 26.3, y Fabric 1.19.4, de 1.20 a 1.20.6, de 1.21 a 1.21.11 y de 26.1 a 26.3, y Quilt con los mods de Fabric hasta 1.21.1) las muestra en
  español en el chat, la barra de acción, los tooltips y el texto de los botones de una pantalla al abrirla (en Forge y NeoForge también los tooltips que no son de objetos). No cambia el texto que una pantalla dibuja directamente. Solo cambia textos idénticos a los de la tabla. «Más ▸ Instalar el mod de apoyo» y
  «Quitar el mod de apoyo», `modpackes instalar-runtime` y `--java` en `analizar` y `traducir`. El CI compila el mod con sus pruebas.

- **Mensajes de chat y datos de texto**, que antes quedaban en inglés:
  - El texto de `tellraw`, `title`, `say`, `msg`, `tell` y `w` en las funciones (`.mcfunction`) y en lo que un script de
    KubeJS manda con `runCommand` o `runCommandSilent`.
  - Títulos y descripciones de logros, y los consejos de las pantallas de carga (mod Tips, en sus dos formatos).
  - Mensajes que un script arma por partes (`mensaje += efecto.name; player.tell(mensaje)`), con sus tablas de nombres.
  - `notify`, `kick`, `openChestGUI` y `openInventoryGUI` de KubeJS (métodos tomados del código de KubeJS 1.20 y 1.21).
- **Plantillas en el mod de apoyo:** una frase con datos variables escrita con `%s` o `%d` (p. ej. «Hello %s, welcome back!») se traduce y el mod la reconoce con cualquier dato («Hello Steve, welcome back!»). Se descartan las traducciones que cambian el orden de los datos o pierden alguno, y las plantillas con casi nada de texto fijo.
- **Informe «Qué queda en inglés»:** ahora se ve en un cuadro con las categorías separadas y se puede guardar (`Más ▸ Guardar el informe…`); `modpackes cobertura --json` lo escribe como JSON para otros programas. `Más ▸ Comprobar el mod de apoyo` dice si el mod está en `mods/`, si esta copia lo trae y si ya hay tabla de textos.
- **Modo exhaustivo** para los scripts de KubeJS (opcional, apagado por defecto; `--exhaustivo` y una casilla en «Opciones avanzadas»): traduce también toda frase que parezca texto aunque no se sepa dónde se muestra. Puede tocar lógica; todo queda con copia de seguridad. Nunca toca `console.log` ni comparaciones.
- **Funciones propias de un script que solo muestran texto** (`CreateStringTooltip(evento, objeto, texto)`, `crear(id, nombre)`…): se traduce lo que se les pasa en la posición de ese parámetro. Es conservador: si el parámetro se compara, se busca, se guarda, se devuelve, va en un id o en un comando, o la función se usa como valor o está repetida, no se toca nada. Un `id` junto a un `nombre` queda intacto. En un modpack real (TaidumCraft) pasó de 101 a 35 frases sin elegir.
- Los métodos de texto de KubeJS ahora dependen de la versión (`notify`, `openChestGUI`… solo donde existen), comprobados en el código de KubeJS de 1.12 a 26.x (`formatos/kubejs_api.py`).
- Mercado de Farming for Blockheads (`farmingforblockheads_compat`): se traducen los nombres de las pestañas.
- El informe «Qué queda en inglés» también avisa de carpetas de datos con frases en inglés cuyo formato la app no conoce.
- El informe también avisa de los comandos de otros mods (como `emberstextapi queue` o `/eta queue`) que llevan una frase en inglés dentro de un script: la app no conoce su formato y no los toca, pero ya no pasan en silencio.
- Estos datos se buscan por su estructura y no por la carpeta de un modpack: `kubejs/data`, `global_packs`, `datapacks`,
  `config/openloader`, los datapacks de un mundo y cualquier otra con `data/<espacio>/functions/…`, sueltos o dentro de un `.zip`
  (se reescribe el zip y se guarda el original). Los componentes de texto valen en JSON y en SNBT (1.21.5 y posteriores).
- **Más ▸ Qué queda en inglés** y `modpackes cobertura`: lista lo que no se puede traducir y por qué (frases de scripts cuyo uso
  no se entiende y texto escrito en el código de los mods, leído de la tabla de constantes de cada clase). Solo lee.
  El análisis avisa de las frases de scripts que parecen texto.
- Pruebas con modpacks públicos de Modrinth (16 más en `scripts/descargar_corpus.py`, de 1.16.5 a 26.x con Forge, NeoForge, Fabric y Quilt) y con la instancia propia: lo traducido
  sigue siendo válido, repetir no cambia nada y restaurar devuelve los bytes originales.

### Cambiado

- **La versión portable ahora es un `.zip` con la carpeta del programa** (`ModpackES-portable.zip`), en vez de un
  `.exe` suelto. Un `.exe` que se abre desde Descargas carga ciertas DLL de esa carpeta antes que las de Windows, y
  una página web puede dejar ahí una falsa. Extraído en su propia carpeta, eso ya no pasa. Es la misma carpeta que
  instala el instalador, que sigue siendo la descarga recomendada. Además, el programa carga `dwmapi.dll` desde
  System32 antes de abrir la ventana, así que una copia falsa junto al `.exe` tampoco se usa.
- **Fin del plan de calidad:** una revisión de 150 traducciones con un diccionario, un revisor más fuerte y una persona (en los 27 textos que lo necesitaban) dio 26 Bien, 1 Leve y 0 Grave; lo que queda es del modelo. Ver [docs/calidad.md](docs/calidad.md).
- **Frases partidas con su contexto:**
  - Un texto con estilos mezclados («Use the » + «Wrench» en dorado + « to rotate») se sigue traduciendo por trozos, para no perder los estilos, pero cada trozo va con la frase entera, para que encaje en ella. Vale para las misiones (FTB Quests, Heracles) y los libros.
  - Una línea de una misión o de un libro que no cierra su frase («Right-click the block with») va con el comienzo de la siguiente, además de la anterior y el título que ya llevaba.
  - Las misiones de BetterQuesting, Hardcore Questing Mode y Heracles van con el título de la misión y el texto anterior, como ya iban las de FTB Quests.
- **Libros más fieles al original:** el pedido de libros ya no dice «Escribe de forma clara y natural». Esa frase empujaba al modelo a reescribir en vez de traducir: sin ella, el chrF del banco de libros subió 1,45 (IC 0,80 a 2,12). Vale para todos los libros guía, en JSON o en archivos de idioma.
- **La memoria distingue cada modpack y recuerda lo dudoso:**
  - Cada traducción se guarda con su modpack y con su calidad: «ok», o el motivo por el que se aceptó con dudas.
  - Un modpack siempre usa lo suyo. De otro modpack solo usa lo que quedó bien: un término del glosario que no se cumplió en un pack ya no se copia a todos los demás.
  - Los nombres del propio juego mandan sobre la memoria («Lingote de hierro» aunque la memoria diga «Lingote de Hierro»). Por encima solo quedan tus correcciones y tu glosario.
  - Lo que la memoria tiene como bueno se vuelve a comprobar con los códigos y el glosario de hoy. Si ya no cumple (por ejemplo, agregaste un término), ese texto se traduce de nuevo una vez. Lo que se aceptó con dudas en el mismo pack no se vuelve a pedir, para no pagar en cada traducción.
  - La memoria se actualiza sola la primera vez que se abre: lo de antes queda como «ok» y para todos los packs, y se guarda una copia del archivo viejo (`memoria.sqlite.v1.bak`).
  - El paquete compartible (`.modpackes.zip`) lleva marcado lo dudoso; al aplicarlo, eso queda solo para ese modpack. Un paquete viejo sigue sirviendo.
- **Más contexto en los textos de los mods, sin costo extra:**
  - Los textos van al motor en el orden del archivo y no en orden alfabético, así que un lote junta el nombre de un objeto con su tooltip y el título de una misión con su descripción.
  - Un tooltip o una descripción dice de qué objeto habla («habla de «Teleporter»»).
  - Un texto corto de un menú («Any», «Left») va con las claves vecinas del archivo («junto a «Source Only», «None»»).
  - Si el inglés es igual a un texto del juego, la pista dice cómo lo traduce el juego («en el juego: «Alternar»»), para seguir el español de Minecraft.
  - Al decidir un nombre propio o un término que se repite, el motor recibe una o dos frases donde aparece.
  - Si el mismo texto sale con y sin espacios en los bordes, sus pistas se juntan en vez de pisarse.
  - La versión de España recibe hasta 1.500 caracteres de la traducción latinoamericana como referencia (antes 400), así que también los párrafos largos de los libros conservan las mismas decisiones.
- **Controles de forma sin depender del modelo.** Atacan lo que más se corrigió en la revisión humana de 100 textos:
  - Mayúsculas: un término del glosario que el original escribe como nombre propio («the Quantum Ring») sale con las mayúsculas del glosario («el Anillo Cuántico»). Los nombres del juego («Lingote de hierro», «Cofre») siguen en minúscula en medio de una frase.
  - Nombres que no se traducen: los del juego («Creeper», «Redstone») y los de una palabra que el modelo dejó igual al traducir los mods («Arachnarch») se protegen. Si una misión los traduce, se reintenta.
  - Palabras repetidas: un nombre corto que repite una palabra que el original no repite («Mejora de Salud mejorada») se reintenta.
  - Reintento acotado: el segundo intento recibe la primera traducción y se le pide corregir solo lo que falló. Si el término sigue en inglés, se cambia por el del glosario; lo que no se puede arreglar se acepta y se avisa como «aceptado con dudas».
- **Lo que el español del juego ya traduce manda.** Los nombres del juego se cargan antes que cualquier otro término, y cada dialecto sigue al suyo (es_mx dice «ítem» y es_es «objeto»). Un vocabulario base completa solo lo que el juego no trae suelto («Netherite» → «Netherita»), y una palabra que no es del juego («inframundita») se corrige en los términos de los mods. Un término corto dentro de uno largo («Item» en «Item Frame») ya no se exige aparte.
- **Aviso de lo aceptado con dudas:** al terminar, el informe dice cuántos textos se aceptaron sin cumplir el glosario, con una palabra repetida o con un aviso del control de calidad, con ejemplos y la ruta del CSV con la lista completa, para revisarlos en «Más ▸ Correcciones…».
- **Gemini 3.5 Flash-Lite, 3.6 Flash y posteriores ya no reciben `temperature`.** Google la ignora en esos modelos y anunció que las próximas generaciones la rechazarán. Además, cada modelo recibe un nivel de razonamiento que admite (la familia 4 no acepta «minimal»).
- **El glosario ya no deja que un mod imponga su traducción a todo el modpack.** Los nombres del propio juego (primero es_mx, después es_es) mandan sobre los de un mod, y si dos mods traducen distinto el mismo término no se usa ninguno. Antes un mod que llamaba «Acechador de medianoche» a la vaca hacía que todo el modpack la tradujera así.
- **Motores en tu PC (LM Studio, Ollama o un servidor en localhost):** los pedidos son más chicos (12 textos o 1.800 caracteres en vez de 60 o 5.000), porque un modelo pequeño se equivoca más con pedidos largos. Para medir sin saturar la GPU hay una «carga segura» en las herramientas de desarrollo (`medir_calidad.py --carga-segura`: pausas entre pedidos y espera si la GPU pasa de 80 °C).
- **Ya no se mandan ejemplos de otros mods al motor.** Con referencias limpias, los ejemplos parecidos bajaron el chrF de Gemini (−1,2, intervalo de −2,3 a −0,3) y la ganancia que se había medido antes con el contexto no se reprodujo; las pistas (clave y tipo de cada texto) se mantienen. Los ejemplos siguen en el código para probarlos con modelos locales; ver [docs/calidad.md](docs/calidad.md).
- **Contexto de vecindad en misiones y libros.** Cada texto de una misión o de un libro se manda al motor con el título bajo el que está y el texto que viene justo antes, para elegir mejor el sentido y el tono. En una comparación con un juez ganó el 56 % de los casos decididos, sin llegar a ser concluyente; ver [docs/calidad.md](docs/calidad.md).

- **El glosario ahora se exige.** Si un término del glosario sale en un texto y su traducción no lo usa (con tolerancia a plurales, tildes y mayúsculas), el texto se reintenta una vez con un aviso explícito; si sigue sin salir se acepta, para no dejar nada en inglés.

- **Traducciones más precisas.** Cada texto de un mod va ahora con de dónde sale y qué es («nombre de un objeto», «tooltip», «disco de música»…), y si el mismo texto sale en varios sitios se mandan hasta tres pistas. El motor recibe además ejemplos de textos parecidos ya traducidos (el español que traen los mods del modpack, la memoria y lo que se va traduciendo en esa misma ejecución) para seguir los mismos términos y estilo. Los términos que se repiten en los nombres («Moon Berries» en «Moon Berries Pie», «Moon Berries Jam»…) se traducen primero y se fijan en el glosario, para que todos los nombres usen la misma palabra. Un nombre que el motor devuelve igual al original se reintenta con un aviso; si sigue igual, se acepta. Con 250 textos reales de mods y Gemini 3.8 Flash, el chrF subió de 68,9 a 70,6 (promedio de tres corridas); ver [docs/calidad.md](docs/calidad.md).

- El kit para servidores incluye las funciones y los logros traducidos dondequiera que estén, también los de un datapack comprimido (`.zip`); los `.zip` que solo traen tips siguen fuera porque son de cliente.
- «Instalar el mod de apoyo» copia el mod nuevo antes de borrar los viejos, para no dejarte sin mod si la copia falla, y «Estado del mod de apoyo» avisa cuando el jar instalado es de otra versión de Minecraft en lugar de decir que todo está listo.

### Corregido

- **La traducción de un modpack se cortaba con un error** cuando un nombre que la app ya había decidido (uno que se repite en el pack) volvía a llegar, traducido distinto, desde los mods. Pasaba en un pack de FTB real («Force Shears»). Ahora manda lo que ya se decidió y la traducción sigue.
- **Un `.lang` de 1.12 cuya primera clave empieza con una marca de orden de bytes** perdía esa marca al volver a leerlo, y la clave cambiaba. Ahora el archivo empieza con una línea de comentario.
- **Escrituras más seguras ante cortes y antivirus:**
  - cada archivo del modpack se baja al disco antes de reemplazar el anterior, así que un corte de luz ya no puede dejarlo vacío;
  - si un antivirus o el indexador lo tiene abierto un instante, se reintenta un poco antes de fallar;
  - «Exportar pack», el kit de servidor y el paquete para compartir se escriben en un temporal: si fallan a mitad, el archivo anterior queda como estaba.
- **La licencia y los avisos de terceros van junto al programa** (`LICENSE.txt` y `THIRD-PARTY-NOTICES.md` en la carpeta, también en el instalador), con dónde está el código fuente de Qt, PySide6 y Python, como pide la GPL.
- **El README avisa** de que la API de Gemini pide tener 18 años o más, de cómo usa Google los textos en la capa gratuita, y de que publicar una traducción puede necesitar permiso del autor y cumplir las reglas de cada plataforma.
- **El programa ya no lleva paquetes de desarrollo** (hypothesis, numpy, setuptools) que PyInstaller metía sin que la app los usara. Pesa 30 MB menos, y lo que va dentro coincide con la lista de componentes (SBOM) y con los avisos de terceros.
- **FTB Quests: una misión que pide un objeto que da otra misión ya no queda imposible.** Si una misión da como recompensa un libro escrito o un objeto con nombre y otra lo pide con `match_nbt`, el nombre de la recompensa se traducía y el de la tarea no, así que el objeto entregado ya no coincidía. Ahora un texto del objeto de una recompensa que también pide alguna tarea, en cualquier capítulo, se deja en inglés.
- **Con la ventana chica o con la escala de Windows alta, parte de la ventana quedaba cortada:** la cuarta tarjeta (Scripts), el campo de ambientación y los botones de la derecha. Pasaba con el tamaño mínimo, el de un portátil de 1366×768 al 125 %. Un nombre de instancia largo ensanchaba la barra lateral. Ahora todo entra:
  - el nombre de la instancia y el resumen de opciones se acortan con «…», con el texto entero en la ayuda;
  - el título y los créditos bajan de línea;
  - «Analizar de nuevo» y «Más» pasan a otra fila si no caben junto al botón principal.
- Después de analizar, el mensaje decía «pulsa el botón de abajo», pero el botón está arriba.
- **FTB Quests en 1.21 con carpeta `lang/`:** lo que sigue en los capítulos quedaba en inglés: el texto de una recompensa de aviso, el mensaje de bloqueo de `data.snbt` y los nombres de los objetos de recompensa. Ahora se traducen en su lugar, con copia. El nombre de las **cajas de botín** (`loot_crate.item_name`) no se traducía en ninguna versión; su id (`string_id`) se deja.
- **Scripts de KubeJS en Minecraft 1.21 y 26.x:** los tooltips (`ItemEvents.modifyTooltips`, `ItemEvents.dynamicTooltips`), la información del visor de recetas (`RecipeViewerEvents.addInformation`) y los nombres de sus grupos quedaban en inglés, porque KubeJS 7 cambió esos nombres. Ahora se traducen; lo que solo sirve para quitar o igualar una línea (`removeText`, `dynamic`) se deja.
- **Las instancias de GDLauncher no aparecían en la lista:** GDLauncher guarda el juego en la subcarpeta `instance/` de cada instancia y la app no la buscaba. Ahora salen, y también se puede soltar su carpeta en la ventana.
- **Una misión de FTB Quests podía quedar imposible de completar:** si una tarea pedía un objeto con un nombre o un título propio (por ejemplo un libro escrito) y comparaba su NBT, la app traducía ese título y la misión ya no reconocía el objeto. Ahora lo que está dentro del objeto de una tarea no se toca; el título de la tarea y los nombres de las recompensas se siguen traduciendo.
- **«Desde la última traducción (fecha)» podía mostrar el día siguiente:** la fecha se guardaba y se mostraba en UTC, así que de noche en América salía mañana. Ahora se muestra en la hora del PC.
- **El costo estimado se quedaba un 25-30 % corto** frente a lo que cobra Google. Ahora se calcula como arma los pedidos el traductor y coincide con lo cobrado en las mediciones; se muestra como un rango («≈ US$ X, entre A y B») y ya conoce los precios nuevos de Google: gemini-3.8-flash y 3.6-flash cuestan el doble desde el 1-1-2027, y 2.5 Flash-Lite se cobra como 3.5 Flash-Lite desde el 1-12-2026.
- **`traductor_es/anteriores/` crecía sin límite y repartía una actualización en decenas de carpetas** (una por segundo). Ahora cada actualización va en una sola carpeta con un manifiesto que dice por qué se apartó cada archivo, y al terminar una traducción se borran solo las copias que se sabe que son un inglés reemplazado, con uno más nuevo guardado: siempre quedan las 3 últimas actualizaciones, las de menos de 90 días y todo lo que pueda ser el único inglés que queda.
- **Un mod empaquetado con una versión de ZIP poco común paraba el análisis:** el juego lo carga, pero la app daba «Error no previsto». Ahora se salta con un aviso que lo nombra.
- **Una misión NBT de 1.12 dañada podía parar las misiones:** si un texto terminaba a mitad de un carácter, el lector fallaba con un error que nadie atrapaba. Ahora ese archivo se deja igual con un aviso, como cualquier NBT roto.
- **Con `options.txt` de solo lectura, la traducción terminaba en error aunque ya estaba hecha:** ahora es un aviso que dice cómo activar el pack a mano. Y si un archivo está abierto en otro programa (por ejemplo, con el juego abierto), ya no queda un `*.tmp` suelto en la carpeta del modpack.
- **Un solo archivo roto del modpack podía parar todo el análisis:** un jar dañado (descarga a medias, entrada cifrada) o un JSON con miles de niveles de anidamiento daban «Error no previsto» y no se traducía nada. Ahora ese archivo se salta, el informe lo nombra y lo demás se traduce.
- **Un texto que ya traía «⟦0⟧» o «⟦⟧» nunca se traducía:** esos corchetes son los que usa la app para proteger códigos, y el texto se descartaba entero. Ahora se protegen como un código más y el texto se traduce.
- **Un jar trampa podía llenar la memoria:** las entradas de jars y zips se descomprimían enteras, y un jar de pocos KB podía declarar cientos de MB. Ahora lo que pasa de 64 MiB por entrada se salta como si estuviera dañado, el resto se traduce y el informe lo avisa. Ningún archivo real de idioma, libro o script se acerca a ese tamaño.
- **«Restaurar» podía pisar lo que había cambiado después de traducir:** si actualizabas el modpack (o editabas a mano un archivo traducido) y después restaurabas, volvía la versión vieja encima de la nueva. Ahora solo se restaura lo que sigue tal como lo dejó la app; lo demás se deja y el aviso lo nombra. Un archivo que borraste se sigue recreando.
- **Si el registro de copias se dañaba o se borraba, la copia del original se pisaba con la traducción:** ahora hay un duplicado del registro (`traductor_es/registro.copia.json`) y una copia vieja nunca se sobrescribe: se aparta en `traductor_es/anteriores/`. Tampoco se escribe nada a través de una unión de carpetas que salga de la instancia, y restaurar borra los temporales que deja una escritura cortada.
- **`options.txt` se modificaba más de lo necesario:** una línea con un separador Unicode (por ejemplo U+2028 en el nombre del último servidor) se partía en dos, y un archivo con saltos de línea mezclados se reescribía entero con uno solo. Ahora se corta igual que el juego (solo CR, LF y CRLF) y las líneas que no cambian quedan byte a byte.
- **El glosario propio y las preferencias se podían perder con un corte:** se escribían directamente sobre el archivo, y un apagón o un disco lleno en ese momento lo dejaba a medias; al abrir de nuevo, la app lo tomaba como vacío. Ahora se escriben en un temporal y se ponen en su sitio al terminar.
- **«Restaurar» podía escribir fuera de la instancia:** un modpack que trajera su propio 	raductor_es/registro.json con rutas como ../../algo hacía que restaurar copiara o vaciara archivos fuera de la carpeta del juego. Ahora esas rutas se ignoran, y tampoco se siguen enlaces ni uniones que salgan de la instancia.
- **Un corte justo después de escribir un archivo traducido podía perder el original:** si el registro de copias no se podía guardar (disco lleno, antivirus, cierre de la app en ese instante), la corrida siguiente tomaba la traducción por el original y pisaba la copia; restaurar dejaba el texto en español. Ahora se anota lo que se va a escribir antes de escribirlo.
- **Mods cuyo archivo de idioma trae un salto de línea sin escapar dentro de un texto** (Shoulder Surfing, Extended Drawers): el juego los lee, pero la app descartaba el archivo entero y el mod quedaba en inglés sin aviso. En los 47 packs de la auditoría eran 8 jars y 1.268 textos.
- **Jars anidados que Fabric y Quilt cargan fuera de `META-INF/jars`:** un mod puede declarar en `fabric.mod.json` (`jars[].file`) o en `quilt.mod.json` jars que están en la raíz u otra carpeta (Simple Pipes lo hace), y su idioma quedaba sin leer.
- **Instancias que nunca se abrieron:** sin `options.txt`, el pack no se puede activar ni elegir el idioma, y el juego seguía en inglés sin aviso. Ahora el informe lo dice y explica cómo activarlo. No se inventa un `options.txt`.
- **Tildes rotas en la descripción del mod de apoyo:** en la lista de mods del juego, la de NeoForge y Fabric decía «Muestra en espaÃ±ol el texto…», y la de Forge salía bien solo al compilar en Windows. Gradle lee `gradle.properties` como ISO-8859-1: ahora las tildes van escapadas y los metadatos del jar se escriben siempre en UTF-8. Una prueba lo vigila en todos los proyectos.
- **Lo que encontró una revisión de 150 textos con un juez más fuerte (Gemini 3.1 Pro) y un diccionario de español:**
  - Un término del glosario en plural no se reconocía («wither skeletons»). Entonces solo coincidía el corto («Wither», que en el juego es el efecto «Descomposición»), y el modelo escribía «esqueletos de la Descomposición». Ahora los términos aceptan el plural inglés, y uno corto no cuenta dentro de uno largo.
  - Las palabras sueltas de los objetos del juego salen de sus propios nombres, en cada dialecto: «Chestplate» es «Pechera» en es_mx (de «Pechera de hierro», «Pechera de oro»…) y «Peto» en es_es; lo mismo «Helmet» (Yelmo/Casco), «Pickaxe», «Shovel», «Sword», «Ingot» y otras. Antes una misión podía decir «peto» en un texto latinoamericano.
  - «crafteo» (calco de «crafting») pasa a «fabricación», como dice el juego.
- **La máscara tapaba texto que no era código:** en «R&D», «Q&A» o «B&B», el «&D», «&A» o «&B» se tomaba por un código de color y el modelo no veía la palabra. Una frase entre llaves («{the quick brown fox}») también se tapaba entera. Ahora solo se protegen los códigos: «&6Wrench&r», «&c&l», `{image:…}`, `{@pagebreak}`, `{0}`, `{clave}`. Con las respuestas grabadas, ningún pedido de los tres bancos cambió.
- **Mayúsculas de más en palabras comunes de un mod:** si un mod traducía «Gear» como «Engranaje», una misión que decía «the Gear» terminaba en «el Engranaje», aunque el español del juego escribe los objetos en minúscula a mitad de frase. Ahora, una palabra suelta que el español del juego o de los mods escribe en minúscula no recibe mayúscula («el marco de máquina», «cultivo de nivel 6»). Los nombres propios de una palabra («Arcanita», «Fluix») y tu glosario conservan las suyas. Con las respuestas grabadas, de 22 textos que cambiaron, 20 se acercaron más a la traducción humana.
- **Los libros guía que viven en los archivos de idioma se traducían como interfaz.** Desde Patchouli 1.20 casi todos los libros usan claves de idioma (`"i18n": true`), igual que Modonomicon, y la app los mandaba al motor como textos de menú, sueltos. Ahora sus claves («occultism.book.entries…», «…guide.entry…») se traducen como libro, con el título de la entrada y el texto anterior como contexto, y entran en la revisión de misiones y libros. Los nombres de objetos y los textos de menús o tooltips siguen como interfaz. Lo ya traducido de esas claves se vuelve a pedir una vez, con el tono de libro.
- **El glosario exigía términos donde la palabra tenía otro sentido:** «lead the way» pedía «Correa», «the power signal» pedía «Poder» y «the target» pedía «Diana». Ahora la app mira en el inglés y el español del juego y de los mods cómo se traduce cada palabra cuando va en minúscula. Si casi nunca sale con el término del glosario, ese término solo se manda y se exige cuando el texto lo usa como nombre: es todo el texto, va con mayúscula a mitad de frase o el texto es un nombre en estilo título. Las palabras que sí se traducen igual («fire» → «fuego») se siguen exigiendo, y los términos del usuario siempre.
- **Términos de un mod a medio traducir** («Almacen Portable de Energía», «slot de los Muslos») ya no entran en el glosario: se descarta el término que deja en español una palabra inglesa que no sale en ningún texto en español del juego ni de los mods. Los nombres de los mods de la instancia («estilo Create») no cuentan.
- **Artículo con el género equivocado** al cambiar un término que quedó en inglés: «Usa el Wrench» pasa a «Usa la Llave inglesa», no a «el Llave inglesa». Si no se sabe el género, no se cambia y queda como duda.
- **Frases que volvían en inglés después del reintento** se guardaban en la memoria como si fueran la traducción. Ahora solo se acepta lo que parece un nombre propio («Bronze Dungeons»), marcado para revisarlo; el resto queda sin traducir y se vuelve a intentar en la próxima traducción.
- **Argumentos al revés:** si el modelo cambiaba de orden dos `%s` («%s was slain by %s» → «… mató a …»), el juego ponía los valores al revés sin aviso. Ahora, en los archivos de idioma se numeran (`%2$s mató a %1$s`), como hace el propio español de Minecraft; en scripts, misiones y libros el texto se rechaza y se reintenta.
- **Escapes `\uXXXX` en scripts de KubeJS y CraftTweaker:** el modelo veía «⟦0⟧00a7cWarning» y podía romper el escape. Ahora los de caracteres visibles se decodifican («§cWarning», «éxito») y los de control quedan protegidos enteros.
- **Códigos que el modelo inventa o desordena:** se rechaza la traducción que trae un código que no estaba («§a», «%s») o que deja el cierre de un formato (`§r`, `$()`, `</b>`) antes de su apertura. Con argumentos, un «%» suelto que escribió el modelo pasa a «%%».
- **Se colaba un ejemplo en cada pedido** aunque la app no manda ejemplos (`CANTIDAD_EN_LA_APP = 0`): el tope se miraba después de agregar el primero. Los ejemplos de otros textos empeoraban la calidad y, como salían de lo traducido en esa misma ejecución, el mismo pedido cambiaba según el orden en que terminaban los hilos.
- **El glosario no veía los términos pegados a un código de color** («Defeat the &4Arachnarch», «&eBronze Dungeons»): no se mandaban al modelo ni se exigían. Ahora los códigos se quitan antes de buscar términos, en el original y en la traducción.
- **El pack no se activaba en una instancia nueva.** Si en `options.txt` solo estaban los packs internos (`["vanilla"]` o `["vanilla","mod_resources"]`), se escribía `Traduccion_ES` sin el prefijo `file/` que usa Minecraft desde 1.13, y el juego lo ignoraba. Ahora el formato sale de la versión de la instancia (también en 1.12, que no usa el prefijo).
- **«Guardar el informe de lo que queda…» no guardaba nada**, ni desde el menú «Más» ni desde el botón del cuadro del informe.
- **Libros propios del modpack** (`patchouli_books/` en la instancia): una segunda traducción no aplicaba las correcciones ni lo nuevo de la memoria, porque el español que había escrito la app se tomaba como traducción del autor; y después de «Restaurar el original», volver a traducir los dejaba en inglés.
- `traducir --simular` guardaba sus textos de prueba («ES» delante) en la memoria de traducciones, y una traducción de verdad posterior los reutilizaba. Ahora la simulación usa una memoria aparte.
- Las varias pistas de un texto que sale con distintas claves (hasta tres) llegaban al motor solo en las pruebas: la app mandaba una sola.
- En el mod de apoyo, una frase con índices explícitos fuera de orden (`"%2$s of %1$s"`) mostraba cada dato en el lugar del otro.
- El texto de un `hoverEvent` de objeto o criatura (`show_item`, `show_entity`) ya no se manda a traducir: en 1.12 es el SNBT del objeto y traducirlo rompía el comando.
- Cancelar con Gemini cortaba recién al agotar los reintentos (minutos); ahora corta enseguida, también durante la espera entre reintentos con los demás motores y en las pausas de la carga segura de los modelos locales (también mientras espera a que se enfríe la GPU).
- Cerrar la ventana mientras «Probar conexión» seguía esperando podía cerrar la app con un error de Qt.
- Unas preferencias dañadas (por ejemplo `"hilos": "muchos"`) impedían abrir la ventana, y una carpeta de un lanzador sin permiso de lectura también.
- «Restaurar el original» se cortaba a medias si faltaba alguna copia de seguridad: ahora restaura el resto, guarda lo hecho y dice cuáles faltan. Volver a traducir un archivo sin copia ya no falla.
- La línea de comandos muestra un mensaje claro, sin traza, ante un archivo bloqueado o sin permiso.

## [2.2.0] - 2026-11-04

Interfaz nueva: una ventana guiada en pasos, con tarjetas y un solo botón principal, y un tema propio
agua marina y morado, en oscuro y en claro.

### Agregado

- Bienvenida la primera vez, con los tres pasos y un botón para configurar el motor.
- Arrastrar la carpeta de un modpack a la ventana la agrega a la lista.
- Atajos: Ctrl+F busca una instancia, F5 vuelve a buscarlas, Ctrl+Enter pulsa el botón principal y las
  flechas pasan de una instancia a otra.

### Cambiado

- Aspecto nuevo: tema propio agua marina y morado, en oscuro y en claro. Sigue el modo de Windows y tiene íconos
  en los botones. Todos los textos cumplen el contraste mínimo de WCAG (4,5:1).
- Ventana nueva, guiada en cuatro pasos (motor, analizar, traducir, listo) con un solo botón principal que
  cambia según el paso: «Analizar (gratis)», «Traducir 295 textos · US$ 0,01» y «Listo: abrir la carpeta».
- Las instancias salen como tarjetas con la versión de Minecraft, el loader y si ya están traducidas, con un
  buscador. Esos datos se leen en segundo plano, sin trabar el arranque.
- Mods, libros, misiones y scripts son tarjetas con cuántos textos faltan y una casilla para incluirlos. El
  análisis cuenta los cuatro grupos (es gratis), y el costo y lo que se traduce siguen solo a los marcados.
- El motor, su modelo y su clave van en el diálogo «Motor de traducción», que se abre desde la ficha de
  arriba («Gemini · listo» o «falta la clave»).
- Las acciones menos usadas (correcciones, restaurar, exportar, kit de servidor, diagnóstico) van en «Más».
  Las opciones avanzadas y el registro van en secciones plegables.
- Nombres más claros: «Español de» (antes «Base de la traducción»), «Velocidad» («Peticiones a la vez») y
  «Más barato, pero tarda más» («Por lotes»).
- Los avisos y errores salen en una franja dentro de la ventana, en lugar de cuadros que cortan el trabajo.
  Solo «Restaurar» y «Traducir» siguen pidiendo confirmación.
- La barra de progreso dice qué parte se está traduciendo y cuánto falta.
- Si un grupo no se puede leer al analizar (un archivo bloqueado o roto), el análisis sigue con los demás:
  ese grupo queda desmarcado y el motivo, en Detalles.
- El engranaje de arriba elige el tema (como Windows, oscuro o claro) y el aviso de versiones nuevas.

## [2.1.1] - 2026-11-03

Arreglos que encontró el análisis de seguridad de GitHub (CodeQL) después de publicar la 2.1.0.

### Corregido

- En las guías de GuideME y Lavender, el texto de un comentario `<!-- … -->` de varias líneas se tomaba como
  párrafo y se traducía. Ahora se deja como está, igual que los comentarios de una línea.

### Seguridad

- Una guía de GuideME o Lavender con una línea de etiquetas mal formada podía dejar la app trabada un tiempo
  que crecía de forma exponencial con su largo (ReDoS, detectado por CodeQL). Ahora se descarta al instante.

## [2.1.0] - 2026-11-03

Más control sobre la traducción (correcciones, ambientación, revisión), otros motores además de Gemini,
incluidos modelos gratis en el propio PC, un instalador y releases verificables.

### Añadido

- Registro en archivo (`registro.log`, en la carpeta de datos) con lo que muestra la ventana, los avisos y
  los errores. Nunca guarda la clave.
- Botones «Copiar diagnóstico» (versiones, sistema y final del registro, sin tu carpeta personal ni claves)
  y «Abrir registro», para reportar problemas.
- Los errores no previstos se avisan en una ventana en vez de cerrar la app en silencio.
- Correcciones del usuario: una traducción corregida a mano manda sobre la memoria y el motor en todos
  los ámbitos, no se paga y se rechaza si pierde algún código del original (`%s`, `§a`, `$(l)`…).
- Botón «Correcciones…»: busca en la memoria por el texto en inglés o en español y permite corregir,
  guardar y quitar correcciones desde la ventana.
- Campo «Ambientación» (y `--contexto` en la línea de comandos): una descripción corta del modpack que el
  motor usa para el tono y los términos propios. Se guarda por instancia.
- Motores compatibles con OpenAI además de Gemini: OpenRouter, DeepSeek, LM Studio y Ollama (gratis, con un
  modelo en tu PC) y uno personalizado. Se elige en la ventana o con `--motor`; cada uno guarda su clave y
  su modelo. «Probar clave» pasa a ser «Probar conexión» y carga los modelos de cualquier motor.
- Revisión automática opcional de misiones y libros (`--revisar`): el motor juzga cada traducción nueva y
  se rehacen las que tienen errores graves. Lo rehecho solo reemplaza a lo anterior si pasa las mismas
  reglas, y las correcciones del usuario no se tocan. El análisis estima el costo con la revisión.
- Banco de referencia (148 textos propios con su traducción) y `scripts/medir_calidad.py`, que mide con
  cualquier motor los textos aceptados, el chrF, los términos del glosario respetados y el costo.
- Aviso de versión nueva al abrir la ventana, con enlace a la descarga. Consulta GitHub sin datos del usuario,
  no descarga nada y se puede desactivar.
- Instalador (`ModpackES-instalador.exe`, Inno Setup) que se instala para el usuario sin permisos de
  administrador. Arranca en 1,1 s frente a 2,7 s del portable, que se sigue publicando.

### Cambiado

- En la línea de comandos, `--modelo` solo tiene valor por defecto con Gemini: con otro motor hay que
  indicarlo.
- Si `options.txt` no tenía lista de resource packs, la que se crea queda en UTF-8 sin escapar, igual que
  cuando se modifica una existente.

### Corregido

- Los términos del glosario del usuario (`glosario.json`) no se aplicaban a textos que ya estaban en la
  memoria de traducciones. Ahora mandan siempre.
- Un error no previsto durante el análisis o la traducción dejaba la ventana en «Trabajando…» con los botones
  bloqueados.

### Seguridad

- Cada release trae una atestación de origen firmada (se comprueba con `gh attestation verify`) y la lista
  de componentes en formato CycloneDX.
- Las acciones del CI van fijadas por commit, con CodeQL y Dependabot (las versiones nuevas esperan 14 días).
- La firma del ejecutable con SignPath queda preparada para cuando se apruebe el proyecto (`docs/firma.md`).

## [2.0.0] - 2026-11-03

Primera versión pública. Se reescribió desde cero y se probó de punta a punta, dentro del juego, con
Farming Crossing 4 (1.20.1, Forge).

### Añadido

- **Misiones:** FTB Quests (texto en los capítulos, carpeta `lang/` de 1.21+ y NBT de 1.12), BetterQuesting,
  HQM y Heracles.
- **Libros guía:** Patchouli, Mantle (Tinkers), Citadel, GuideME (AE2) y Lavender.
- **Scripts de KubeJS:** los textos que ve el jugador (`tell`, `displayName`, `Text.of`, tooltips, JEI/REI/EMI).
- **Textos de mods**, de KubeJS y de los resource packs del modpack en las siete variantes de español del juego.
- Detección de versión y loader con cualquier lanzador (Prism, MultiMC, CurseForge, Modrinth, ATLauncher,
  GDLauncher y el oficial), jars anidados, `.lang` antiguo y formato de pack de cada versión hasta 26.3.
- Protección de los códigos de formato con marcadores, memoria de traducciones compartida entre modpacks,
  glosario con los nombres oficiales y reglas de calidad con reintentos.
- Motor Gemini (SDK oficial) con salida JSON estricta y modo por lotes (Batch API) a mitad de precio.
- Copia de seguridad de todo lo que se cambia y botón para restaurar el original.
- Ventana con PySide6, línea de comandos (`modpackes`), exportación del resource pack y kit para servidores.
- Ejecutable de un solo archivo para Windows, construido y probado en GitHub Actions.

## 1.0 - prototipo (sin publicar)

- Script y ventana mínimos para FTB Quests, Patchouli, Citadel y lang de mods en una sola instancia.

[Sin publicar]: https://github.com/Consterna/ModpackES/compare/v2.3.4...HEAD
[2.3.4]: https://github.com/Consterna/ModpackES/compare/9a5eb8fbfbc0da4fa711626a8c838c559947ffc8...v2.3.4
[2.3.3]: https://github.com/Consterna/ModpackES/compare/5823e03322453ad468eef90f22a4601c0f34905f...9a5eb8fbfbc0da4fa711626a8c838c559947ffc8
[2.3.2]: https://github.com/Consterna/ModpackES/compare/7572a6cd8ef9c1896cfd1155d1cf13572b6002bc...5823e03322453ad468eef90f22a4601c0f34905f
[2.3.1]: https://github.com/Consterna/ModpackES/compare/541316a976ccb9f8a307f24d10e8f1258e057301...7572a6cd8ef9c1896cfd1155d1cf13572b6002bc
[2.3.0]: https://github.com/Consterna/ModpackES/compare/0fa64f17901542271a9f7587f40d141e20839c19...541316a976ccb9f8a307f24d10e8f1258e057301
[2.2.0]: https://github.com/Consterna/ModpackES/compare/41004a1c937dc1008b646222e98c85a903cb50f6...0fa64f17901542271a9f7587f40d141e20839c19
[2.1.1]: https://github.com/Consterna/ModpackES/compare/v2.1.0...41004a1c937dc1008b646222e98c85a903cb50f6
[2.1.0]: https://github.com/Consterna/ModpackES/compare/v2.0.0...v2.1.0
[2.0.0]: https://github.com/Consterna/ModpackES/releases/tag/v2.0.0
