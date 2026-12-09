"""Claves de los motores: lo que no parece una clave no se guarda, y la CLI manda también la clave opcional."""

from __future__ import annotations

import pytest

from traductor_es import __main__ as cli
from traductor_es import configuracion


@pytest.mark.parametrize(
    ("clave", "motivo"),
    [("\x16", "clic derecho"), ("sk-or-v1\x16", "clic derecho"), ("abc", "corta"), ("   ", "corta")],
)
def test_no_guarda_lo_que_no_parece_una_clave(clave: str, motivo: str) -> None:
    # \x16 es lo que deja un Ctrl+V en el aviso oculto de la terminal de Windows
    with pytest.raises(ValueError, match=motivo):
        configuracion.guardar_clave(clave, "openrouter")
    assert configuracion.leer_clave("openrouter") is None


def test_una_clave_normal_no_tiene_problema() -> None:
    assert configuracion.problema_de_clave("  sk-or-v1-0123456789abcdef  ") is None


def test_un_servidor_personalizado_puede_usar_una_clave_corta() -> None:
    assert configuracion.problema_de_clave("abc", "personalizado") is None
    assert configuracion.problema_de_clave("ab\x16", "personalizado") is not None


def test_la_cli_no_guarda_un_pegado_fallido(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    def pegado_fallido(_aviso: str = "") -> str:
        return "\x16"

    monkeypatch.setattr(cli.getpass, "getpass", pegado_fallido)
    assert cli.main(["clave", "guardar", "--motor", "openrouter"]) == 1
    assert "clic derecho" in capsys.readouterr().out
    assert configuracion.leer_clave("openrouter") is None


class _MotorQueLista:
    def listar_modelos(self) -> list[str]:
        return ["m"]


def test_la_cli_manda_la_clave_opcional_de_personalizado(monkeypatch: pytest.MonkeyPatch) -> None:
    recibidas: list[str | None] = []

    def crear(_motor: str, clave: str | None, *_a: object, **_k: object) -> _MotorQueLista:
        recibidas.append(clave)
        return _MotorQueLista()

    monkeypatch.setenv("MODPACKES_CLAVE_PERSONALIZADO", "clave-propia-1234")
    monkeypatch.setattr(cli.fabrica, "crear", crear)
    orden = ["modelos", "--motor", "personalizado", "--direccion", "http://localhost:8000/v1"]
    assert cli.main(orden) == 0
    assert recibidas == ["clave-propia-1234"]
