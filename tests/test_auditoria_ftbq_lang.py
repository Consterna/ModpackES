"""FTB Quests contrastado con su código (`.auditoria/investigacion/dominio_mods.md`, D2 y D6).

- 1.21 con carpeta lang: solo pasan a lang el título, el subtítulo y la descripción. El texto de una recompensa de
  aviso, el `lock_message` de data.snbt, los nombres de los objetos de recompensa y el de las cajas de botín siguen
  en los capítulos, y antes se saltaban (H-042).
- `loot_crate.item_name` no se traducía en ninguna versión; `string_id`, a su lado, es un id.
- 26.x guarda todo en JSON5: los textos de lang/ por idioma, y lo que sigue en línea (aviso de recompensa, mensaje de
  bloqueo, nombres de recompensa y de cajas) en los capítulos, `data.json5` y las tablas, que se traducen en el sitio.
"""

from __future__ import annotations

from collections.abc import Iterator
from pathlib import Path

import json5
import pytest

from traductor_es.formatos import json5_cadenas, lang_json5, snbt
from traductor_es.fuentes import vanilla
from traductor_es.fuentes.instancia import Instancia
from traductor_es.modulos.base import Contexto
from traductor_es.modulos.misiones import FTBQuests
from traductor_es.motores.simulador import Simulador
from traductor_es.nucleo.memoria import Memoria
from traductor_es.proceso import Proceso
from traductor_es.salida.copias import Respaldo

from . import fabrica

CAPITULO_LANG = """{
\tid: "0000000000000001"
\tquests: [{
\t\tid: "0A1B2C3D4E5F6071"
\t\ttasks: [{ id: "1A1B2C3D4E5F6071", type: "checkmark" }]
\t\trewards: [
\t\t\t{ id: "2A1B2C3D4E5F6071", type: "toast", description: "You did it!" }
\t\t\t{ id: "3A1B2C3D4E5F6071", type: "item", item: { id: "minecraft:diamond", count: 1, components: { "minecraft:custom_name": "Shiny Reward" } } }
\t\t]
\t}]
}
"""
TABLA = '{\n\tid: "4A1B2C3D4E5F6071"\n\tloot_crate: { string_id: "common", item_name: "Common Crate", color: 123 }\n}\n'


@pytest.fixture(autouse=True)
def _sin_juego_real(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(vanilla, "raices_de_lanzadores", list)


@pytest.fixture
def memoria() -> Iterator[Memoria]:
    with Memoria(":memory:") as m:
        yield m


def _pack_lang(tmp_path: Path) -> Path:
    juego = fabrica.prism(tmp_path, "1.21.1", "neoforge")
    quests = juego / "config" / "ftbquests" / "quests"
    (quests / "lang").mkdir(parents=True)
    (quests / "lang" / "en_us.snbt").write_text('{\n\tquest.0A1B2C3D4E5F6071.title: "Find Iron"\n}\n', "utf-8")
    (quests / "chapters").mkdir()
    (quests / "chapters" / "uno.snbt").write_text(CAPITULO_LANG, encoding="utf-8")
    (quests / "chapters" / "vacio.snbt").write_text('{ id: "0000000000000002" }', encoding="utf-8")
    (quests / "data.snbt").write_text('{\n\tlock_message: "Finish the intro first"\n\tversion: 13\n}\n', "utf-8")
    (quests / "reward_tables").mkdir()
    (quests / "reward_tables" / "t.snbt").write_text(TABLA, encoding="utf-8")
    return juego


def test_con_carpeta_lang_se_traduce_lo_que_sigue_en_los_capitulos(tmp_path: Path, memoria: Memoria) -> None:
    juego = _pack_lang(tmp_path)
    quests = juego / "config" / "ftbquests" / "quests"
    with Proceso(juego, Simulador(), memoria=memoria) as p:
        p.ejecutar()
    capitulo = {c.texto for c in snbt.escanear((quests / "chapters" / "uno.snbt").read_text(encoding="utf-8"))}
    assert "«ES» You did it!" in capitulo
    assert "«ES» Shiny Reward" in capitulo
    assert "toast" in capitulo and "minecraft:diamond" in capitulo  # tipo e id, intactos
    assert "«ES» Finish the intro first" in (quests / "data.snbt").read_text(encoding="utf-8")
    tabla = (quests / "reward_tables" / "t.snbt").read_text(encoding="utf-8")
    assert 'item_name: "«ES» Common Crate"' in tabla and 'string_id: "common"' in tabla
    assert "«ES» Find Iron" in (quests / "lang" / "es_mx.snbt").read_text(encoding="utf-8")
    # un capítulo sin nada en línea no se reescribe
    assert (quests / "chapters" / "vacio.snbt").read_text(encoding="utf-8") == '{ id: "0000000000000002" }'


def test_la_version_de_espana_no_vuelve_a_tocar_los_capitulos(tmp_path: Path, memoria: Memoria) -> None:
    juego = _pack_lang(tmp_path)
    inst = Instancia(juego)
    with inst:
        ctx = Contexto(inst, Respaldo(juego), solo_por_idioma=True)
        modulo = FTBQuests(ctx)
        textos = {p.texto for p in modulo.recolectar()}  # una vez por variante, solo lo de la carpeta lang
    assert textos == {"Find Iron"}


def test_la_caja_de_botin_tambien_en_120(tmp_path: Path, memoria: Memoria) -> None:
    juego = fabrica.prism(tmp_path, "1.20.1")
    tabla = juego / "config" / "ftbquests" / "quests" / "reward_tables" / "t.snbt"
    tabla.parent.mkdir(parents=True)
    tabla.write_text(TABLA, encoding="utf-8")
    (tabla.parent.parent / "chapters").mkdir()
    with Proceso(juego, Simulador(), memoria=memoria) as p:
        p.ejecutar()
    texto = tabla.read_text(encoding="utf-8")
    assert 'item_name: "«ES» Common Crate"' in texto and 'string_id: "common"' in texto


#: FTB Quests 26.x (rama `main`): `lang/<idioma>/**/*.json5`, un objeto plano por archivo; `quest_desc` es una lista
INTRO_JSON5 = """{
  // escrito por FTB Quests con de.marhali.json5
  'quest.0123456789ABCDEF.title': 'Welcome',
  "quest.0123456789ABCDEF.quest_desc": ["Hello there.", "", "{@pagebreak}", "Second page"],
  "chapter.0A0B0C0D0E0F0102.title": "Intro",
}
"""


def _pack_26(tmp_path: Path) -> Path:
    juego = fabrica.prism(tmp_path, "26.1.2", "neoforge")
    quests = juego / "config" / "ftbquests" / "quests"
    (quests / "lang" / "en_us" / "chapters").mkdir(parents=True)
    (quests / "data.json5").write_text("{ version: 13 }", encoding="utf-8")
    (quests / "chapters").mkdir()
    (quests / "chapters" / "intro.json5").write_text('{ id: "0A0B0C0D0E0F0102" }', encoding="utf-8")
    (quests / "lang" / "en_us" / "chapters" / "intro.json5").write_text(INTRO_JSON5, encoding="utf-8")
    (quests / "lang" / "en_us" / "chapter_group.json5").write_text('{"chapter_group.1A.title": "Basics"}', "utf-8")
    return juego


def test_json5_de_26_se_traduce_en_cada_idioma(tmp_path: Path, memoria: Memoria) -> None:
    juego = _pack_26(tmp_path)
    lang = juego / "config" / "ftbquests" / "quests" / "lang"
    # el modpack ya trae su propio es_es para el título del capítulo: se respeta
    (lang / "es_es" / "chapters").mkdir(parents=True)
    (lang / "es_es" / "chapters" / "intro.json5").write_text(
        '{"chapter.0A0B0C0D0E0F0102.title": "Introducción"}', "utf-8"
    )
    avisos: list[str] = []
    with Proceso(juego, Simulador(), memoria=memoria, registro=avisos.append) as p:
        p.ejecutar()
    mx = lang_json5.leer((lang / "es_mx" / "chapters" / "intro.json5").read_bytes())
    assert mx == {
        "quest.0123456789ABCDEF.title": "«ES» Welcome",
        "quest.0123456789ABCDEF.quest_desc": ["«ES» Hello there.", "", "{@pagebreak}", "«ES» Second page"],
        "chapter.0A0B0C0D0E0F0102.title": "«ES» Intro",
    }
    es = lang_json5.leer((lang / "es_es" / "chapters" / "intro.json5").read_bytes())
    assert es["chapter.0A0B0C0D0E0F0102.title"] == "Introducción"  # lo del modpack manda
    assert es["quest.0123456789ABCDEF.title"] == "«ES» Welcome"
    assert lang_json5.leer((lang / "es_ar" / "chapter_group.json5").read_bytes()) == {
        "chapter_group.1A.title": "«ES» Basics"
    }
    assert (lang / "en_us" / "chapters" / "intro.json5").read_text(
        encoding="utf-8"
    ) == INTRO_JSON5  # el inglés no se toca
    assert not (lang / "es_mx.json5").exists()  # FTB Quests 26.x no lee un archivo suelto por idioma
    assert not any("dentro de los capítulos" in a for a in avisos)  # ya no queda nada en inglés que avisar


def test_json5_de_26_se_restaura(tmp_path: Path, memoria: Memoria) -> None:
    juego = _pack_26(tmp_path)
    lang = juego / "config" / "ftbquests" / "quests" / "lang"
    with Proceso(juego, Simulador(), memoria=memoria) as p:
        p.ejecutar()
        assert (lang / "es_mx" / "chapters" / "intro.json5").is_file()
        p.restaurar()
    assert (lang / "es_mx" / "chapters" / "intro.json5").read_bytes() == b"{}\n"  # vacío: el juego usa en_us
    assert (lang / "en_us" / "chapters" / "intro.json5").read_text(encoding="utf-8") == INTRO_JSON5


def test_json5_en_la_version_de_espana(tmp_path: Path) -> None:
    juego = _pack_26(tmp_path)
    inst = Instancia(juego)
    with inst:
        modulo = FTBQuests(Contexto(inst, Respaldo(juego), solo_por_idioma=True))
        assert modulo.detectar()
        assert modulo.formato(modulo.raices()[0]) == "json5"
        assert "JSON5" in modulo.describir()
        assert {p.texto for p in modulo.recolectar()} == {"Welcome", "Hello there.", "Second page", "Intro", "Basics"}


def test_json5_danado_se_salta_con_aviso(tmp_path: Path, memoria: Memoria) -> None:
    juego = _pack_26(tmp_path)
    lang = juego / "config" / "ftbquests" / "quests" / "lang"
    (lang / "en_us" / "roto.json5").write_text("{ 'quest.X.title': ", encoding="utf-8")
    avisos: list[str] = []
    inst = Instancia(juego)
    with inst:
        modulo = FTBQuests(Contexto(inst, Respaldo(juego), registro=avisos.append))
        assert {p.texto for p in modulo.recolectar()} >= {"Welcome", "Basics"}
    assert "roto.json5 está dañado: se deja igual" in avisos


@pytest.mark.parametrize(
    "texto",
    ['Comillas "dobles" y \\ barra', "Línea\u2028separada", "Un 'apóstrofo'", "Tab\tdentro"],
)
def test_lang_json5_ida_y_vuelta(texto: str) -> None:
    datos = {"quest.A.title": texto, "quest.A.quest_desc": [texto, ""]}
    escrito = lang_json5.escribir(datos)
    assert lang_json5.leer(escrito) == datos
    assert "\u2028".encode() not in escrito  # nunca un U+2028 crudo: va escapado


#: Capítulo de FTB Quests 26.x como lo escribe `de.marhali.json5` (`Json5Options.DEFAULT`): claves sin comillas si
#: son identificadores, coma final y comentarios. El objeto se guarda con el codec de `ItemStack`.
CAPITULO_JSON5 = """{
\t// "comillas" en un comentario: no son texto
\tid: "0A0B0C0D0E0F0102",
\tquests: [
\t\t{
\t\t\tid: "0A1B2C3D4E5F6071",
\t\t\ttitle: "Old inline title", /* viejo: FTB Quests lo pasa a en_us */
\t\t\ttasks: [
\t\t\t\t{ id: "1A1B2C3D4E5F6071", type: "item", item: { id: "minecraft:paper", components: { "minecraft:custom_name": "Secret Note" } } },
\t\t\t],
\t\t\trewards: [
\t\t\t\t{ id: "2A1B2C3D4E5F6071", type: "toast", description: 'You "did" it!\\nWell done' },
\t\t\t\t{
\t\t\t\t\tid: "3A1B2C3D4E5F6071",
\t\t\t\t\ttype: "item",
\t\t\t\t\titem: {
\t\t\t\t\t\tid: "minecraft:diamond",
\t\t\t\t\t\tcount: 1,
\t\t\t\t\t\tcomponents: {
\t\t\t\t\t\t\t"minecraft:custom_name": { text: "Shiny Reward", italic: false, color: "gold" },
\t\t\t\t\t\t\t"minecraft:lore": ["Shines bright", { translate: "item.minecraft.diamond" }],
\t\t\t\t\t\t},
\t\t\t\t\t},
\t\t\t\t},
\t\t\t\t{ id: "4A1B2C3D4E5F6071", type: "item", item: { id: "minecraft:paper", components: { "minecraft:custom_name": "Secret Note" } } },
\t\t\t],
\t\t},
\t],
}
"""
DATA_JSON5 = '{\n\tlock_message: "Finish the intro first",\n\tversion: 13,\n}\n'
TABLA_JSON5 = (
    '{\n\tid: "4A1B2C3D4E5F6071",\n\tloot_crate: { string_id: "common", item_name: "Common Crate", color: 123 },\n}\n'
)


def _pack_26_en_linea(tmp_path: Path) -> Path:
    juego = _pack_26(tmp_path)
    quests = juego / "config" / "ftbquests" / "quests"
    (quests / "chapters" / "uno.json5").write_text(CAPITULO_JSON5, encoding="utf-8")
    (quests / "data.json5").write_text(DATA_JSON5, encoding="utf-8")
    (quests / "reward_tables").mkdir()
    (quests / "reward_tables" / "t.json5").write_text(TABLA_JSON5, encoding="utf-8")
    return juego


def test_json5_de_26_traduce_lo_que_sigue_en_los_capitulos(tmp_path: Path, memoria: Memoria) -> None:
    juego = _pack_26_en_linea(tmp_path)
    quests = juego / "config" / "ftbquests" / "quests"
    with Proceso(juego, Simulador(), memoria=memoria) as p:
        p.ejecutar()
    texto = (quests / "chapters" / "uno.json5").read_text(encoding="utf-8")
    capitulo = json5.loads(texto)  # sigue siendo JSON5 válido
    quest = capitulo["quests"][0]
    aviso, premio, nota = quest["rewards"]
    assert aviso["description"] == '«ES» You "did" it!\nWell done'  # el salto escapado vuelve igual
    componentes = premio["item"]["components"]
    assert componentes["minecraft:custom_name"] == {"text": "«ES» Shiny Reward", "italic": False, "color": "gold"}
    assert componentes["minecraft:lore"] == ["«ES» Shines bright", {"translate": "item.minecraft.diamond"}]
    # lo que pide una tarea no se toca, ni la recompensa que da ese mismo objeto (si no, ya no coincidiría)
    assert quest["tasks"][0]["item"]["components"]["minecraft:custom_name"] == "Secret Note"
    assert nota["item"]["components"]["minecraft:custom_name"] == "Secret Note"
    assert quest["title"] == "Old inline title"  # texto viejo: FTB Quests lo pasa a lang al cargar
    assert '// "comillas" en un comentario: no son texto' in texto and "/* viejo:" in texto
    assert "minecraft:diamond" in texto and 'type: "toast"' in texto
    assert 'lock_message: "«ES» Finish the intro first",' in (quests / "data.json5").read_text(encoding="utf-8")
    tabla = (quests / "reward_tables" / "t.json5").read_text(encoding="utf-8")
    assert 'item_name: "«ES» Common Crate"' in tabla and 'string_id: "common"' in tabla
    # un capítulo sin nada en línea no se reescribe
    assert (quests / "chapters" / "intro.json5").read_text(encoding="utf-8") == '{ id: "0A0B0C0D0E0F0102" }'


def test_json5_de_26_en_linea_se_restaura(tmp_path: Path, memoria: Memoria) -> None:
    juego = _pack_26_en_linea(tmp_path)
    quests = juego / "config" / "ftbquests" / "quests"
    with Proceso(juego, Simulador(), memoria=memoria) as p:
        p.ejecutar()
        assert "«ES»" in (quests / "chapters" / "uno.json5").read_text(encoding="utf-8")
        p.restaurar()
    assert (quests / "chapters" / "uno.json5").read_text(encoding="utf-8") == CAPITULO_JSON5
    assert (quests / "data.json5").read_text(encoding="utf-8") == DATA_JSON5
    assert (quests / "reward_tables" / "t.json5").read_text(encoding="utf-8") == TABLA_JSON5


def test_json5_de_26_en_linea_no_en_la_version_de_espana(tmp_path: Path) -> None:
    juego = _pack_26_en_linea(tmp_path)
    inst = Instancia(juego)
    with inst:
        modulo = FTBQuests(Contexto(inst, Respaldo(juego), solo_por_idioma=True))
        textos = {p.texto for p in modulo.recolectar()}
    assert "Common Crate" not in textos and "Finish the intro first" not in textos  # un solo idioma: ya lo hizo


def test_json5_de_26_capitulo_danado_se_salta_con_aviso(tmp_path: Path, memoria: Memoria) -> None:
    juego = _pack_26(tmp_path)
    (juego / "config" / "ftbquests" / "quests" / "chapters" / "roto.json5").write_text("{ id: ", encoding="utf-8")
    avisos: list[str] = []
    inst = Instancia(juego)
    with inst:
        FTBQuests(Contexto(inst, Respaldo(juego), registro=avisos.append)).recolectar()
    assert "roto.json5 está dañado: se deja igual" in avisos


def test_json5_cadenas_claves_y_rutas() -> None:
    src = """{
  // 'no': "es texto"
  a: 'uno', /* "tampoco" */ "b-c" : "dos",
  lista: ["tres", { text: "cuatro" }], n: -1.5e3, x: Infinity, ok: true,
}"""
    cadenas = json5_cadenas.escanear(src)
    assert [(c.campo, c.texto, c.ruta) for c in cadenas] == [
        ("a", "uno", (None,)),
        ("b-c", "dos", (None,)),
        ("lista", "tres", (None, "lista")),
        ("text", "cuatro", (None, "lista", "lista")),
    ]


@pytest.mark.parametrize(
    "texto",
    ['Comillas "dobles"', "Un 'apóstrofo'", "Barra \\ suelta", "Salto\nde línea", "Línea\u2028separada", "§aVerde"],
)
@pytest.mark.parametrize("comilla", ["'", '"'])
def test_json5_cadenas_reemplazo_valido(texto: str, comilla: str) -> None:
    src = "{ a: " + comilla + "x" + comilla + ", b: 1 }"
    cadenas = json5_cadenas.escanear(src)
    nuevo = json5_cadenas.reemplazar(src, cadenas, {cadenas[0].inicio: texto})
    assert json5.loads(nuevo) == {"a": texto, "b": 1}  # un salto de línea va escapado: sigue siendo JSON5 válido


def test_json5_cadenas_conserva_los_escapes_del_original() -> None:
    src = r'{ a: "\u00a7aHola\n" }'
    (c,) = json5_cadenas.escanear(src)
    assert json5_cadenas.reemplazar(src, [c], {c.inicio: c.texto + "!"}) == r'{ a: "\u00a7aHola\n!" }'


@pytest.mark.parametrize("salto", ["\n", "\r", "\r\n", "\u2028", "\u2029"])
def test_json5_cadenas_comentario_hasta_cualquier_fin_de_linea(salto: str) -> None:
    src = "{ // nota" + salto + 'a: "uno" }'
    assert [c.texto for c in json5_cadenas.escanear(src)] == ["uno"]


def test_json5_cadenas_roto() -> None:
    with pytest.raises(ValueError):
        json5_cadenas.escanear("{ a: ")


def test_json5_de_26_con_bom_lo_conserva(tmp_path: Path, memoria: Memoria) -> None:
    juego = _pack_26(tmp_path)
    data = juego / "config" / "ftbquests" / "quests" / "data.json5"
    data.write_bytes(b"\xef\xbb\xbf" + DATA_JSON5.encode())
    with Proceso(juego, Simulador(), memoria=memoria) as p:
        p.ejecutar()
    datos = data.read_bytes()
    assert datos.startswith(b"\xef\xbb\xbf") and "«ES» Finish the intro first".encode() in datos
