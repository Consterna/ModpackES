# Cómo contribuir

Gracias por querer mejorar ModpackES. Se aceptan reportes de errores, modpacks que no se traducen bien,
ideas y cambios en el código. Al participar aceptas el [código de conducta](CODE_OF_CONDUCT.md).

## Reportar un problema

Abre un [issue](https://github.com/Consterna/ModpackES/issues/new/choose) con la plantilla que corresponda.
Lo más útil es:

- el nombre y la versión del modpack (y de dónde se descarga);
- la versión de Minecraft, el loader y el lanzador;
- el texto de «Copiar diagnóstico» (versiones y final del registro, sin tu carpeta personal ni claves);
- si es un texto mal traducido, el texto original y dónde aparece en el juego.

**Nunca pegues tu clave** de Gemini ni de otro motor en un issue, aunque sea parcial.

## Preparar el entorno

Necesitas [uv](https://docs.astral.sh/uv/) y, para las pruebas con los parsers del juego, un JDK 17 o superior
(sirve el que trae Prism Launcher).

```
git clone https://github.com/Consterna/ModpackES.git
cd ModpackES
uv sync
uv run python scripts/verificar.py --rapido
uv run --with pre-commit pre-commit install   # ruff y comprobaciones básicas antes de cada commit
```

## Antes de mandar un pull request

1. Abre la rama desde `main` y haz un cambio por pull request.
2. Agrega o actualiza las pruebas en `tests/`. Si es un formato nuevo, incluye una prueba de ida y vuelta
   (leer → escribir sin cambios → mismo archivo byte a byte).
3. Corre la puerta de calidad completa y deja todo en verde:
   ```
   uv run python scripts/verificar.py
   ```
   Incluye `ruff check`, `ruff format --check`, `pyright` en modo estricto, `compileall` y `pytest`.
4. Si el cambio se nota para el usuario, anótalo en `CHANGELOG.md`, en la sección «Sin publicar».

## Medir la calidad de la traducción

Si cambias las instrucciones del motor, las reglas de calidad o agregas un motor, compara antes y después con el
banco de referencia (`tests/datos/referencia_es.json`: 148 textos escritos para el proyecto, con su traducción
de referencia y un glosario):

```
uv run python scripts/medir_calidad.py --simular            # sin gastar: comprueba que todo funcione
uv run python scripts/medir_calidad.py --revisar            # con Gemini y tu clave (cuesta unos centavos)
uv run python scripts/medir_calidad.py --motor ollama --modelo qwen3:8b
```

Muestra los textos aceptados por las reglas, el chrF contra la referencia, los términos del glosario respetados
y el costo estimado. Un chrF más bajo no siempre es peor: una traducción correcta pero distinta de la
referencia también baja el puntaje, así que revisa los ejemplos que lista el script.

## Convenciones

- Mensajes de commit con [Conventional Commits](https://www.conventionalcommits.org/es/v1.0.0/)
  (`feat:`, `fix:`, `docs:`, `refactor:`, `test:`, `build:`, `ci:`, `chore:`…), un cambio lógico por commit y
  explicando el porqué. El CI lo comprueba en cada pull request.
- Cada commit va a nombre del autor del repositorio, sin `Co-authored-by` ni firmas añadidas; el CI también lo
  comprueba. Para traer cambios de `main` a una rama, usa `git rebase origin/main`, no un merge: así no vuelven
  commits que ya se reescribieron en `main`.
- El código, los nombres, los comentarios y los mensajes de commit van **en español**, como el resto del
  proyecto.
- Tipado completo: `pyright` en modo estricto no debe dar errores.
- Nada se escribe fuera de las rutas permitidas: la instancia (con copia en `traductor_es/respaldo`) y la
  carpeta de datos de la app.
- Los jars de los mods no se modifican nunca.
- Las pruebas no tocan los datos reales del usuario: `tests/conftest.py` lleva la memoria a una carpeta
  temporal y desactiva el almacén de credenciales.

## Cómo está organizado

| Carpeta | Qué hay |
|---|---|
| `src/traductor_es` | `proceso.py` (une todo), `configuracion.py` (claves y preferencias), `registro.py` (registro y diagnóstico), `actualizaciones.py` (aviso de versión nueva) |
| `src/traductor_es/nucleo` | Marcadores de códigos, memoria y correcciones, glosario, variantes de español y el orquestador de traducción |
| `src/traductor_es/formatos` | Lectura y escritura sin pérdidas: SNBT, JSON, NBT, `.lang`, JavaScript y markdown |
| `src/traductor_es/fuentes` | Lanzadores, versión, loader, jars y prioridad de los resource packs |
| `src/traductor_es/modulos` | Misiones, libros, scripts, datos (funciones, logros, tips) y mods: qué se traduce y dónde se escribe; `cobertura.py` dice qué queda en inglés |
| `src/traductor_es/motores` | Gemini, el motor compatible con OpenAI, las instrucciones comunes a todos, la fábrica de motores y el simulador para pruebas |
| `src/traductor_es/salida` | Resource pack, `options.txt`, copias de seguridad y exportación |
| `src/traductor_es/validacion` | Reglas de calidad, revisión automática, medición con el banco de referencia y el validador con los parsers del juego (Java) |
| `src/traductor_es/ui` | La ventana y el editor de correcciones (PySide6) |

## Agregar un formato de texto nuevo

Los archivos de texto de datapacks y packs de recursos (funciones, logros, tips…) se reconocen por su ruta y su formato,
no por el modpack. Para agregar uno, escribe un `Formato` en `src/traductor_es/modulos/datos.py` (qué ruta lo reconoce,
cómo saca los textos y cómo los reescribe), cita su documentación en un comentario y agrega a `tests/` una prueba que
traduzca un caso real recortado, otra con algo que **no** debe tocarse y la de ida y vuelta (restaurar devuelve los bytes
originales). `uv run python scripts/descargar_corpus.py` baja partes de modpacks públicos de Modrinth a `.descargas/`
(Git lo ignora); `uv run pytest -m corpus` los usa para comprobar que lo traducido sigue siendo válido.
Solo se baja lo que lleva texto (misiones, scripts, `kubejs/data`, `global_packs`, `datapacks`, `config/openloader`, `config/paxi`,
la parte `data/` de `resources/` y los datapacks de cada mundo en `saves/`): si añades una carpeta nueva a `descargar_corpus.py`,
añádela también a `CARPETAS` en `tests/test_corpus_datos.py` y vuelve a bajar los modpacks que ya tenías, que no la traen.
Las 3 pruebas del corpus que se saltan son modpacks sin texto para el jugador (`technical-electrical`, `supernova-empires-2` y
los datapacks de `better-mc-neoforge-bmc5`).

### Una fuente nueva no puede cambiar la calidad de lo que ya se traduce

Una fuente de texto que la app no conocía (otro mod, otra carpeta) va en **su propio módulo**. Se agrega al final en
`Proceso._fuentes_nuevas` (`proceso.py`) y no alimenta el glosario. Así los lotes, las pistas y los pedidos de los módulos
de antes salen idénticos. Si escribe claves de idioma, que sea en un espacio propio del resource pack
(`assets/modpackes_<algo>/lang/`), no en el archivo que escribe el módulo de mods.

Si el texto nuevo vive dentro de un archivo que ya traduce otro módulo (el nombre de una recompensa en un capítulo de FTB
Quests, un campo de plantilla en un libro, un grupo de REI en un script), ese módulo lo recoge, pero con su propio ámbito
(`Pieza(…, ambito="ui")`) y fuera de `con_vecindad`, y responde `ambito_de`. Así va en un pedido aparte y los lotes de
antes no cambian. Un texto que el módulo ya tenía con su ámbito se queda solo ahí: se traduce una vez y sirve para los
dos. Antes de cada commit:

```
uv run python scripts/auditoria/puerta_calidad.py     # los bancos con respuestas grabadas: debe salir «idéntico»
```

La línea base se guarda una vez con `--guardar` (en `build/base_calidad/`) y no se cambia mientras dure el trabajo. Si un
cambio toca algo que llega al motor (máscara, pistas, glosario, filtros), la puerta lo dice. Entonces se mide como en
[docs/calidad.md](docs/calidad.md): tres corridas, bootstrap pareado y juez en los dos órdenes.

### Auditoría de cobertura

[docs/cobertura.md](docs/cobertura.md) explica cómo se mide qué texto queda en inglés. Las herramientas están en
`scripts/auditoria/` y el corpus va en `C:\dev\corpus-modpacks` (o `MODPACKES_CORPUS`), fuera del repositorio:

```
uv run python scripts/auditoria/descargar_packs.py bajar --lista scripts/auditoria/seleccion.txt
uv run python -I scripts/auditoria/inventario.py C:/dev/corpus-modpacks/<pack> --salida build/auditoria/<pack>
uv run python scripts/auditoria/comparar_cobertura.py --todos             # brecha por patrón de ruta
uv run python scripts/auditoria/foto_corpus.py --guardar --codigo RUTA/src  # foto «antes» con otra copia del código
uv run python scripts/auditoria/foto_corpus.py                             # lo de antes sale igual y restaurar deja los bytes
uv run python scripts/auditoria/analizar_sonda.py RUTA_DE_LA_INSTANCIA    # lo que vio la sonda dentro del juego
```

## El mod de apoyo (Java)

Cada carpeta de `mod-runtime/` (`forge-1.12.2`, `forge-1.16.5`, `forge-1.17.1`, `forge-1.18.2`, `forge-1.19.2`, `forge-1.20.1`, `neoforge-1.21.1`, `neoforge-1.21.4`, `neoforge-1.21.5`, `neoforge-1.21.11`, `neoforge-26.1`, `fabric-1.19.4`, `fabric-1.20.1`, `fabric-1.20.4`, `fabric-1.20.6`, `fabric-1.21.1`, `fabric-1.21.4`, `fabric-1.21.5`, `fabric-1.21.11`, `fabric-26.1`) es un mod solo de cliente que cambia, al mostrarlos, los textos que otros mods tienen en su código y que están en la tabla de la app. Todos comparten la lógica de tabla y plantillas, que vive en `mod-runtime/comun/` (la tabla es de todos; el reescritor tiene una variante por forma de guardar el texto: `reescritor-literal`, `reescritor-plano` para 1.20.3 en adelante, con `reescritor-plano-1215` solo para sus pruebas desde 1.21.5, donde cambió `ClickEvent`, y `reescritor-sin-reserva` para 1.19.2 `reescritor-texto` para 1.17.1 y 1.18.2, donde el texto aún es `TextComponent`, y `reescritor-1165` para 1.16.5, con los nombres antiguos de las clases, sin tooltips por elementos y en Java 8; por eso `Tabla` evita todo lo posterior a Java 8), y cada proyecto solo trae su gancho con el loader. Forge 1.12.2 se compila con ForgeGradle 2.3, Gradle 4.10.3 y Java 8 (contra Forge 14.23.5.2847, el último con el paquete `userdev` que pide ForgeGradle 2.3; sirve para toda la 14.23.5) y usa `reescritor-1122`, con `TextComponentString` y tooltips como cadenas con códigos «§»; Forge 1.16.5, 1.17.1, 1.18.2, 1.19.2 y 1.20.1 se compilan con ForgeGradle 6 y Java 17 (el de 1.16.5 compila su código con un JDK 8 y el de 1.17.1 pide un JDK 16 para ForgeGradle y genera código para Java 16; `construir_mod.py` se los pasa a Gradle como toolchain); NeoForge 1.21.1, con ModDevGradle, Gradle 9 y Java 21; NeoForge 26.1 (que sirve para 26.1 a 26.3), con Java 25 y un JDK 21 para bajar los assets; Fabric, con Loom 1.17, Gradle 9 y Java 21 (los de 1.19.4, 1.20.1 y 1.20.4 quedan compilados para Java 17; los de 1.20.6 en adelante, para Java 21); Fabric 26.1, con Loom 1.19 sin remapeo (Minecraft 26.x ya no está ofuscado) y Java 25:

```
uv run python scripts/construir_mod.py [forge-1.12.2 | forge-1.16.5 | forge-1.17.1 | forge-1.18.2 | forge-1.19.2 | forge-1.20.1 | neoforge-1.21.1 | neoforge-1.21.4 | neoforge-1.21.5 | neoforge-1.21.11 | neoforge-26.1 | fabric-1.19.4 | fabric-1.20.1 | fabric-1.20.4 | fabric-1.20.6 | fabric-1.21.1 | fabric-1.21.4 | fabric-1.21.5 | fabric-1.21.11 | fabric-26.1]
```

Si Gradle falla por la red (por ejemplo, un «Read timed out» o un HTTP 5xx al bajar su distribución o Minecraft), el script lo reintenta hasta 5 veces, esperando 30, 60, 90 y 120 s; un error del código o de una prueba no se reintenta. El wrapper de cada proyecto espera hasta 120 s en esas descargas (`networkTimeout`). El CI además guarda `~/.gradle/wrapper/dists` entre ejecuciones (`actions/cache`, también si la ejecución falla) para no volver a bajar las tres distribuciones de Gradle cada vez. `tests/test_mod_apoyo_coherencia.py` comprueba que la tabla `SOPORTADOS`, los proyectos de `mod-runtime/` y los rangos de versiones que declaran coincidan, sin compilar nada.

Corre las pruebas de Java (JUnit) y deja el jar en `src/traductor_es/recursos/mods/` (Git lo ignora; el CI lo construye y `construir_exe.py` lo incluye). Un loader o versión nuevo es un proyecto nuevo en `mod-runtime/` (copia el más cercano y lee el código real de esa versión: los nombres de las clases y los eventos cambian), una entrada en `PROYECTOS` de `scripts/construir_mod.py` y otra en `SOPORTADOS` de `salida/mod_apoyo.py`. Un mismo jar puede servir para varias versiones vecinas si el mismo código compila y pasa las pruebas contra cada una: `uv run python scripts/construir_mod.py fabric-1.21.5 --propiedad minecraft_version=1.21.8 --propiedad fabric_api_version=0.136.1+1.21.8 --propiedad loader_version=0.16.13` lo comprueba sin generar jar, y el rango comprobado va en `minecraft_range` del proyecto y en `SOPORTADOS`. Quilt no tiene proyectos propios: carga los mods de Fabric con Quilted Fabric API, y `_VERSIONES_DE_QUILT` lista las versiones donde esa API existe. Si una versión no puede tener mod, se anota en `IMPOSIBLES` con el motivo (Fabric 1.16.5, 1.18.2 y 1.19.2 no tienen evento de chat del cliente).

## Publicar una versión

Quien mantiene el repositorio corta las versiones; el paso a paso (CHANGELOG, número de versión, etiqueta
y qué hace el workflow de release) está en [docs/publicar-version.md](docs/publicar-version.md).

## Licencia de las contribuciones

ModpackES usa la licencia [GPL-3.0-or-later](LICENSE). Al mandar un cambio aceptas que se publique bajo esa
misma licencia.
