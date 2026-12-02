# Publicar una versión (release)

Cómo se corta una versión nueva de ModpackES, de punta a punta. Para la firma del `.exe`, ver
[docs/firma.md](firma.md).

## 1. Antes de etiquetar

1. Verifica que `main` esté verde (CI y CodeQL) y que no quede nada pendiente que debería ir en esta versión.
2. Mueve lo que haya en la sección «[Sin publicar]» de `CHANGELOG.md` a una sección nueva con el número de
   versión y la fecha de hoy, manteniendo las subsecciones que uses (Agregado, Cambiado, Corregido,
   Seguridad…):
   ```markdown
   ## [2.4.0] - 2026-12-01
   ```
   Si no hay nada en «Sin publicar», no se publica una versión solo por publicar: espera a que haya algo
   que anotar.
3. Actualiza los enlaces de comparación al final del archivo: el de «[Sin publicar]» pasa a apuntar desde
   la versión nueva, y se agrega uno para ella:
   ```markdown
   [Sin publicar]: https://github.com/Consterna/ModpackES/compare/v2.4.0...HEAD
   [2.4.0]: https://github.com/Consterna/ModpackES/compare/v2.3.2...v2.4.0
   ```
4. Sube el número de versión en los dos sitios donde se escribe a mano (no hay una comprobación automática
   que avise si quedan distintos) y deja que `uv lock` lo copie en el tercero:
   - `pyproject.toml` → `version = "2.4.0"`
   - `src/traductor_es/__init__.py` → `__version__ = "2.4.0"`
   - `uv.lock`: corre `uv lock` y revisa que el único cambio sea la versión de `modpackes`.
5. Lleva esos cambios a `main` por pull request, como cualquier otro cambio (`chore(release): versión
   2.4.0`).

> [!IMPORTANT]
> El job que publica la release busca en `CHANGELOG.md` una sección que empiece exactamente con
> `## [2.4.0]` (sin la `v`). Si no la encuentra, el workflow falla a propósito («No hay sección … en
> CHANGELOG.md») antes de crear nada en GitHub.

## 2. Etiquetar y publicar

Con el commit de arriba ya en `main`:

```
git tag v2.4.0
git push origin v2.4.0
```

El push de una etiqueta `v*` dispara `.github/workflows/release.yml`, que:

1. **`construir`** (reutiliza `ci.yml`): compila los mods de apoyo en Java, construye el portable y el
   instalador, corre toda la puerta de calidad y las pruebas del `.exe` ya construido, y sube el resultado
   como artefacto. En una etiqueta se corre **sin cachés** (ni de `uv` ni de las distribuciones de Gradle),
   para que una caché envenenada no pueda llegar a lo que se publica; por eso una release tarda más que un
   push normal a `main`.
   El job `sbom` de ese mismo CI genera la lista de componentes (CycloneDX) aparte, sin permisos de
   escritura y sin tocar los ejecutables.
2. **`publicar`**:
   - si el repositorio tiene configurados los secretos de SignPath (ver [docs/firma.md](firma.md)), manda
     el instalador y el portable a firmar; si no, publica sin firmar, como hasta ahora;
   - genera la **atestación de procedencia** (GitHub/Sigstore) del instalador y del portable;
   - saca de `CHANGELOG.md` la sección de esta versión, le agrega el bloque de descarga (los SHA-256 de los
     dos archivos y el comando para verificar la atestación) y, si hubo firma, el aviso de atribución de
     SignPath;
   - crea la *release* en GitHub con `gh release create`, adjuntando el instalador, el portable y el SBOM.

No hay que tocar nada a mano en GitHub: todo sale del tag.

## 3. Después de publicar

- Revisa la página de la release: que los tres archivos estén, que las notas tengan el changelog correcto
  y que el bloque de descarga tenga los SHA-256.
- Si el repositorio tiene SignPath configurado, comprueba que el aviso de atribución de SignPath salió en
  las notas.
- Bajando el instalador de la release, `gh attestation verify ModpackES-instalador.exe -R
  Consterna/ModpackES` confirma que lo construyó este repositorio.
- Si algo salió mal (el workflow falló, faltó un archivo, las notas quedaron vacías), **la etiqueta no se
  reusa ni se borra**: las reglas del repositorio no dejan borrar ni mover etiquetas `v*`, y las releases
  son inmutables. Corrige en `main` y publica la versión siguiente (por ejemplo `v2.4.1`), con su propia
  sección en `CHANGELOG.md`. Así quien ya bajó la versión anterior puede seguir verificando su
  procedencia. Si la etiqueta quedó sin release (el workflow falló antes de crearla), se deja así, como
  pasó con `v2.0.0`.

## Fuera de este flujo

- El README y `CHANGELOG.md` prometen versiones con [SemVer](https://semver.org/lang/es/): un cambio que
  rompe algo para quien usa la app (línea de comandos, formato del paquete `.modpackes.zip`, etc.) sube el
  número mayor.
- La versión de Python con la que se puede compilar la app está fijada por rama en
  `scripts/construir_exe.py` (`python_seguro`); si Python publica una versión nueva, revisa esa tabla antes
  de construir con ella.
- Cortar una versión no republica el mod de apoyo (ModpackES Runtime) en ningún sitio aparte: sus jars se
  compilan en el mismo CI y van dentro del instalador y del portable; no existe una release separada para
  ellos.
