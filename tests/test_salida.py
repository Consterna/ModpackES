import json
from pathlib import Path

import pytest

from traductor_es.formatos import lang_json, lang_legacy
from traductor_es.fuentes.instancia import Instancia
from traductor_es.fuentes.recursos import MARCA
from traductor_es.salida import opciones
from traductor_es.salida.resource_pack import PackSalida

from . import fabrica


def test_pack_moderno(tmp_path: Path) -> None:
    juego = fabrica.prism(tmp_path, "1.21.11", "neoforge")
    with Instancia(juego) as inst:
        pack = PackSalida(inst)
        pack.preparar()
        pack.escribir_lang("m", "es_mx", {"b": "Bé", "a": "A"})
        ruta = pack.escribir_lang("m", "es_mx", {"c": "Ce"})
    assert ruta == juego / "resourcepacks" / "Traduccion_ES" / "assets" / "m" / "lang" / "es_mx.json"
    assert lang_json.leer(ruta.read_bytes()) == {"c": "Ce"}  # cada escritura reemplaza el archivo completo
    meta = json.loads((pack.raiz / "pack.mcmeta").read_text(encoding="utf-8"))
    assert meta["pack"]["min_format"] == 75 and "pack_format" not in meta["pack"]
    assert json.loads((pack.raiz / MARCA).read_text(encoding="utf-8"))["app"] == "ModpackES"


@pytest.mark.parametrize(("version", "archivo"), [("1.12.2", "es_es.lang"), ("1.10.2", "es_ES.lang")])
def test_pack_legacy(tmp_path: Path, version: str, archivo: str) -> None:
    juego = fabrica.prism(tmp_path, version)
    with Instancia(juego) as inst:
        pack = PackSalida(inst)
        pack.preparar()
        ruta = pack.escribir_lang("m", "es_es", {"a": "Hola"})
    assert ruta.name == archivo
    assert lang_legacy.leer(ruta.read_bytes()) == {"a": "Hola"}
    meta = json.loads((pack.raiz / "pack.mcmeta").read_text(encoding="utf-8"))
    assert meta["pack"]["pack_format"] in (2, 3)


def test_repetir_no_reescribe_la_marca_si_nada_cambio(tmp_path: Path) -> None:
    """H-009: antes, cada `preparar()` o `guardar_indice()` reescribía la marca con una fecha nueva aunque el
    resto fuera idéntico. Ahora, si solo cambiaría la fecha, el archivo no se toca."""
    juego = fabrica.prism(tmp_path, "1.21.11", "neoforge")
    ruta_marca = juego / "resourcepacks" / "Traduccion_ES" / MARCA
    with Instancia(juego) as inst:
        pack = PackSalida(inst)
        pack.preparar()
        antes = ruta_marca.read_bytes()
        pack.preparar()  # repetir con lo mismo: no debería tocar el archivo
        assert ruta_marca.read_bytes() == antes

        indice: dict[str, object] = {"version": 1, "fecha": "2026-01-01T00:00:00+00:00", "modulos": {}}
        pack.guardar_indice(indice)
        con_indice = ruta_marca.read_bytes()
        assert con_indice != antes  # esta vez sí hay algo nuevo que guardar
        pack.guardar_indice({**indice, "fecha": "2026-01-02T00:00:00+00:00"})  # mismo índice, solo cambia su fecha
        assert ruta_marca.read_bytes() == con_indice

        pack.guardar_indice({"version": 1, "fecha": "2026-01-02T00:00:00+00:00", "modulos": {"m": {}}})
        assert ruta_marca.read_bytes() != con_indice  # esto sí es un cambio real: se escribe


def test_no_se_escribe_fuera_del_pack(tmp_path: Path) -> None:
    juego = fabrica.prism(tmp_path, "1.20.1")
    with Instancia(juego) as inst:
        pack = PackSalida(inst)
        for mala in ("../fuera.txt", "/abs.txt", "", "a/../../b"):
            with pytest.raises(ValueError):
                pack.escribir(mala, b"x")


def test_activar_respeta_estilo_y_saltos(tmp_path: Path) -> None:
    ruta = tmp_path / "options.txt"
    ruta.write_bytes(
        b'version:1\r\nresourcePacks:["vanilla","file/A.zip","file/Traduccion_ES"]\r\n'
        b'incompatibleResourcePacks:["file/Traduccion_ES"]\r\nlang:en_us\r\n'
    )
    cambios = opciones.activar(tmp_path, "Traduccion_ES", "es_mx")
    texto = ruta.read_bytes()
    assert b'resourcePacks:["vanilla","file/A.zip","file/Traduccion_ES"]\r\n' in texto
    assert b"incompatibleResourcePacks:[]\r\n" in texto
    assert b"lang:es_mx\r\n" in texto
    assert cambios == ["idioma del juego: es_mx"]
    assert opciones.activar(tmp_path, "Traduccion_ES", "es_mx") == []  # segunda vez: nada que cambiar


def test_activar_sin_prefijo_lo_mueve_arriba(tmp_path: Path) -> None:
    fabrica.opciones(tmp_path, ["vanilla", "Traduccion_ES", "Otro"])
    assert opciones.activar(tmp_path, "Traduccion_ES", None) == ["pack activado arriba del todo"]
    assert 'resourcePacks:["vanilla","Otro","Traduccion_ES"]' in (tmp_path / "options.txt").read_text("utf-8")


def test_activar_agrega_lineas_que_faltan_y_sin_options_no_crea(tmp_path: Path) -> None:
    assert opciones.activar(tmp_path, "P", "es_mx") == []
    assert not (tmp_path / "options.txt").exists()
    (tmp_path / "options.txt").write_text("version:1\n", encoding="utf-8")
    assert opciones.activar(tmp_path, "P", "es_es") == ["pack activado", "idioma del juego: es_es"]
    assert (tmp_path / "options.txt").read_text("utf-8").endswith('resourcePacks:["vanilla","file/P"]\nlang:es_es\n')


def test_resumen_y_conteos_en_singular_y_plural() -> None:
    from traductor_es.modulos.base import Resumen, contar

    assert contar(1, "mod") == "1 mod" and contar(0, "script") == "0 scripts"
    assert str(Resumen([Path("a")], 1)) == "1 archivo escrito, 1 texto traducido"
    assert str(Resumen([Path("a"), Path("b")], 5, 1)) == "2 archivos escritos, 5 textos traducidos, 1 sigue en inglés"


def test_activar_en_una_instancia_nueva_usa_el_formato_de_la_version(tmp_path: Path) -> None:
    """Una instancia en la que nunca se activó un pack solo tiene los internos: el prefijo sale de la versión."""
    fabrica.opciones(tmp_path, ["vanilla", "mod_resources"])
    assert opciones.activar(tmp_path, "P", None, con_prefijo=True) == ["pack activado arriba del todo"]
    assert 'resourcePacks:["vanilla","mod_resources","file/P"]' in (tmp_path / "options.txt").read_text("utf-8")
    (tmp_path / "options.txt").write_text("version:1343\n", encoding="utf-8")  # 1.12.2 sin línea de packs
    assert opciones.activar(tmp_path, "P", None, con_prefijo=False) == ["pack activado"]
    assert (tmp_path / "options.txt").read_text("utf-8").endswith('resourcePacks:["P"]\n')


def test_traducir_activa_el_pack_en_una_instancia_nueva(tmp_path: Path) -> None:
    from traductor_es.motores.simulador import Simulador
    from traductor_es.nucleo.memoria import Memoria
    from traductor_es.proceso import Proceso

    juego = fabrica.prism(tmp_path, "1.20.1")
    fabrica.jar(juego / "mods" / "m.jar", fabrica.lang("m", "en_us", {"item.m.wrench": "Wrench"}))
    fabrica.opciones(juego, ["vanilla"], "en_us")
    with Memoria(":memory:") as mem, Proceso(juego, Simulador(), grupos=["mods"], memoria=mem) as p:
        p.ejecutar()
    assert 'resourcePacks:["vanilla","file/Traduccion_ES"]' in (juego / "options.txt").read_text("utf-8")
