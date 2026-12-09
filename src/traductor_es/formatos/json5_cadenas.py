"""JSON5 sin pérdidas (FTB Quests 26.x): localiza cada cadena con su clave y la reemplaza en su sitio.

FTB Quests 26.x escribe sus capítulos, `data.json5` y las tablas de recompensa con `de.marhali.json5`
(`Json5Options.DEFAULT`): claves sin comillas cuando son identificadores, cadenas entre comillas dobles, coma final y
comentarios. Solo se cambian las cadenas que se traducen; todo lo demás (espacios, orden, números, comentarios)
queda byte a byte igual.

Las cadenas se devuelven como `snbt.Cadena`, con la misma `ruta` y el mismo `campo` que en SNBT, para que las
reglas de qué se traduce en FTB Quests (`modulos/misiones.py`) sirvan igual para los dos formatos. Los escapes que
no son la comilla ni la barra (`\\n`, `\\u00a7`…) se conservan tal cual, como en SNBT.
"""

from __future__ import annotations

import re
from collections.abc import Mapping, Sequence
from typing import Final

import json5

from ..nucleo.mascara import ESCAPE_CRUDO
from . import snbt
from .lang_legacy import BOM

#: Un nombre de clave sin comillas o un valor suelto (número, true, null, Infinity…)
_PALABRA: Final = re.compile(r"[\w$.+\-]+")
#: Terminadores de línea de JSON5: cierran un comentario `//`
_FIN_DE_LINEA: Final = re.compile("[\n\r\u2028\u2029]")
#: Caracteres que no pueden ir crudos dentro de una cadena JSON5
_CRUDOS_PROHIBIDOS: Final = {"\n": "\\n", "\r": "\\r", " ": "\\u2028", " ": "\\u2029"}


def _saltar_relleno(src: str, i: int) -> int:
    """Espacios y comentarios (`// …` y `/* … */`) desde `i`."""
    n = len(src)
    while i < n:
        c = src[i]
        if c.isspace() or c == BOM:
            i += 1
        elif src.startswith("//", i):
            fin = _FIN_DE_LINEA.search(src, i)
            i = n if fin is None else fin.end()
        elif src.startswith("/*", i):
            fin = src.find("*/", i + 2)
            i = n if fin < 0 else fin + 2
        else:
            break
    return i


def _fin_de_cadena(src: str, i: int) -> int:
    """La posición de la comilla que cierra la cadena que abre `src[i]`."""
    comilla, j, n = src[i], i + 1, len(src)
    while j < n and src[j] != comilla:
        j += 2 if src[j] == "\\" else 1
    if j >= n:
        raise ValueError(f"Cadena sin cerrar en la posición {i}")
    return j


def escanear(src: str) -> list[snbt.Cadena]:
    """Cadenas que son valores (no claves), con su clave y su ruta. Un JSON5 roto lanza ValueError."""
    try:
        json5.loads(src.lstrip(BOM))  # que el archivo sea JSON5 válido antes de tocar nada
    except RecursionError as e:  # miles de niveles de anidamiento: se trata como un archivo roto
        raise ValueError("JSON5 con demasiados niveles de anidamiento") from e
    res: list[snbt.Cadena] = []
    pila: list[tuple[str, str | None]] = []
    #: clave de cada nivel abierto, como en `snbt.escanear`: un nivel dentro de una lista hereda la de la lista
    claves: list[str | None] = []
    ultima: str | None = None
    i, n = 0, len(src)
    while True:
        i = _saltar_relleno(src, i)
        if i >= n:
            break
        c = src[i]
        if c in "\"'":
            j = _fin_de_cadena(src, i)
            if _es_clave(src, j + 1):
                ultima = json5.loads(src[i : j + 1])
            else:
                campo = pila[-1][1] if pila and pila[-1][0] == "[" else ultima
                res.append(snbt.Cadena(i + 1, j, campo, c, snbt.des_escapar(src[i + 1 : j], c), tuple(claves)))
            i = j + 1
        elif c in "{[":
            claves.append(claves[-1] if pila and pila[-1][0] == "[" else ultima)
            pila.append((c, ultima))
            i += 1
        elif c in "}]":
            if pila:
                pila.pop()
                claves.pop()
            i += 1
        elif m := _PALABRA.match(src, i):
            if _es_clave(src, m.end()):
                ultima = m.group()
            i = m.end()
        else:
            i += 1
    return res


def _es_clave(src: str, i: int) -> bool:
    k = _saltar_relleno(src, i)
    return k < len(src) and src[k] == ":"


def escapar(texto: str, comilla: str) -> str:
    """Como en SNBT, y además sin saltos de línea crudos, que JSON5 no admite dentro de una cadena."""
    salida: list[str] = []
    i = 0
    while i < len(texto):
        c = texto[i]
        if c == ESCAPE_CRUDO and i + 1 < len(texto):
            salida.append("\\" + texto[i + 1])  # un escape del original (también `\` + salto de línea), tal cual
            i += 2
            continue
        salida.append("\\\\" if c == "\\" else "\\" + c if c == comilla else _CRUDOS_PROHIBIDOS.get(c, c))
        i += 1
    return "".join(salida)


def reemplazar(src: str, cadenas: Sequence[snbt.Cadena], nuevos: Mapping[int, str]) -> str:
    """Escribe los textos nuevos (por posición de inicio) en su sitio; lo demás queda intacto."""
    partes: list[str] = []
    ultimo = 0
    for c in sorted(cadenas, key=lambda c: c.inicio):
        if c.inicio in nuevos and nuevos[c.inicio] != c.texto:
            partes.append(src[ultimo : c.inicio])
            partes.append(escapar(nuevos[c.inicio], c.comilla))
            ultimo = c.fin
    partes.append(src[ultimo:])
    return "".join(partes)
