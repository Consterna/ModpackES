"""Preferencias y clave de API. La clave va al almacén de credenciales del sistema (en Windows, el
Administrador de credenciales), nunca a un archivo de texto.
"""

from __future__ import annotations

import contextlib
import json
import os
import unicodedata
from collections.abc import Mapping
from pathlib import Path
from typing import Any, cast

import keyring
import platformdirs
from keyring.errors import KeyringError

from . import registro

# Nombres internos de la v2.0 (antes de llamarse ModpackES): cambiarlos perdería la clave y la memoria guardadas.
SERVICIO = "traductor-es"
USUARIO_CLAVE = "gemini"


def carpeta_datos() -> Path:
    """Memoria, glosario y preferencias. TRADUCTOR_ES_DATOS la cambia (p. ej. para pruebas o modo portátil)."""
    if os.environ.get("TRADUCTOR_ES_DATOS"):
        return Path(os.environ["TRADUCTOR_ES_DATOS"])
    return platformdirs.user_data_path("traductor-es", appauthor=False)


def ruta_memoria() -> Path:
    return carpeta_datos() / "memoria.db"


def ruta_glosario_usuario() -> Path:
    """Términos del usuario: {"inglés": "traducción"} que mandan sobre todo lo demás."""
    return carpeta_datos() / "glosario.json"


def _usuario_de(motor: str) -> str:
    """Nombre de la clave en el almacén: la de Gemini conserva el de la v2.0 para no perderla."""
    return USUARIO_CLAVE if motor == "gemini" else f"motor:{motor}"


def variable_de_entorno(motor: str) -> str:
    return "GEMINI_API_KEY" if motor == "gemini" else f"MODPACKES_CLAVE_{motor.upper()}"


def leer_clave(motor: str = "gemini") -> str | None:
    """La variable de entorno (GEMINI_API_KEY, MODPACKES_CLAVE_<MOTOR>) tiene prioridad; si no, la guardada."""
    variable = variable_de_entorno(motor)
    if os.environ.get(variable):
        clave: str | None = os.environ[variable].strip()
    else:
        try:
            clave = keyring.get_password(SERVICIO, _usuario_de(motor))
        except KeyringError:
            return None
    registro.ocultar(clave)
    return clave


#: Más corta que esto no es una clave de ningún motor conocido: casi siempre es un pegado que falló.
LARGO_MINIMO_CLAVE = 8


def problema_de_clave(clave: str, motor: str = "gemini") -> str | None:
    """Por qué no parece una clave válida, o None si está bien. Atrapa sobre todo el Ctrl+V que la terminal de
    Windows no pega en un aviso oculto y deja como el carácter de control 0x16. El largo no se exige al motor
    «personalizado»: un servidor propio puede usar cualquier clave."""
    clave = clave.strip()
    if any(unicodedata.category(c) == "Cc" for c in clave):
        return (
            "La clave tiene caracteres de control: parece que el pegado no funcionó. En la terminal de Windows pega "
            "con clic derecho (o Ctrl+Shift+V), no con Ctrl+V."
        )
    if motor != "personalizado" and len(clave) < LARGO_MINIMO_CLAVE:
        return f"La clave es demasiado corta ({len(clave)} caracteres): revisa que la copiaste entera."
    return None


def guardar_clave(clave: str, motor: str = "gemini") -> None:
    """Guarda la clave. Lanza ValueError, sin guardar nada, si no parece una clave (ver `problema_de_clave`)."""
    problema = problema_de_clave(clave, motor)
    if problema:
        raise ValueError(problema)
    registro.ocultar(clave)
    keyring.set_password(SERVICIO, _usuario_de(motor), clave.strip())


def olvidar_clave(motor: str = "gemini") -> None:
    with contextlib.suppress(KeyringError):
        keyring.delete_password(SERVICIO, _usuario_de(motor))


def _escribir_entero(ruta: Path, texto: str) -> None:
    """Escribe en un temporal y lo pone en su sitio: un corte no deja el archivo del usuario a medias."""
    ruta.parent.mkdir(parents=True, exist_ok=True)
    temporal = ruta.with_name(ruta.name + ".tmp")
    temporal.write_text(texto, encoding="utf-8")
    try:
        temporal.replace(ruta)
    except OSError:
        temporal.unlink(missing_ok=True)
        raise


def leer_preferencias() -> dict[str, Any]:
    try:
        datos: Any = json.loads((carpeta_datos() / "preferencias.json").read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}
    return cast(dict[str, Any], datos) if isinstance(datos, dict) else {}


def guardar_preferencias(datos: dict[str, Any]) -> None:
    datos.pop("clave", None)  # por si acaso: la clave nunca va a un archivo
    _escribir_entero(carpeta_datos() / "preferencias.json", json.dumps(datos, indent=2, ensure_ascii=False))


def guardar_glosario_usuario(terminos: Mapping[str, str]) -> None:
    """Guarda los términos del usuario ({inglés: español}); ignora los que tengan algo vacío."""
    limpios = {k.strip(): v.strip() for k, v in terminos.items() if k.strip() and v.strip()}
    _escribir_entero(ruta_glosario_usuario(), json.dumps(limpios, indent=2, ensure_ascii=False, sort_keys=True))


def leer_glosario_usuario() -> dict[str, str]:
    try:
        datos: Any = json.loads(ruta_glosario_usuario().read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}
    if not isinstance(datos, dict):
        return {}
    return {str(k): str(v) for k, v in cast(dict[str, Any], datos).items() if isinstance(v, str)}
