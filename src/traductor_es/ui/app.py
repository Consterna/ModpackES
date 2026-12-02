"""Punto de entrada de la ventana. Con `--autoprueba CARPETA SALIDA.json` comprueba sin pantalla que
la app (también empaquetada como .exe) arranca y analiza una instancia, y escribe el resultado.
"""

from __future__ import annotations

import json
import sys
from collections.abc import Sequence
from pathlib import Path
from typing import cast

from PySide6.QtCore import QEvent, QObject, Signal
from PySide6.QtGui import QIcon
from PySide6.QtWidgets import QApplication, QMessageBox

from .. import NOMBRE, __version__, configuracion, dll_sistema, registro
from ..motores.simulador import Simulador
from ..proceso import Proceso
from . import iconos, tema
from .ventana import Ventana

ICONO = Path(__file__).with_name("icono.png")


class Avisador(QObject):
    """Muestra los errores no previstos en el hilo de la ventana, vengan del hilo que vengan."""

    aviso = Signal(str)

    def __init__(self) -> None:
        super().__init__()
        self.aviso.connect(self._mostrar)

    def _mostrar(self, texto: str) -> None:
        QMessageBox.critical(None, NOMBRE, texto)


def _autoprueba(carpeta: str, salida: str) -> int:
    ventana = Ventana(buscar_instancias=list, avisar_version=False)
    ventana.close()
    ventana.deleteLater()  # que Qt la destruya ahora y no Python al salir, cuando Qt ya se cerró
    QApplication.sendPostedEvents(None, QEvent.Type.DeferredDelete)
    registro.LOGGER.info("Autoprueba de %s", carpeta)
    with Proceso(carpeta, Simulador()) as p:
        informe = p.analizar()
        datos = {
            "version_app": __version__,
            "icono": ICONO.is_file(),
            "iconos": len(iconos.disponibles()),
            "registro": bool(registro.ultimas_lineas(5)),
            "minecraft": str(p.instancia.version),
            "loader": p.instancia.loader,
            #: de dónde cargó Windows dwmapi.dll: en el .exe tiene que ser System32 (H-016)
            "dwmapi": str(dll_sistema.ruta_cargada("dwmapi.dll") or ""),
            "system32": str(dll_sistema.carpeta_sistema() or ""),
            "modulos": [{"grupo": m.grupo, "textos": m.textos, "a_traducir": m.a_traducir} for m in informe.modulos],
        }
    Path(salida).write_text(json.dumps(datos, indent=2, ensure_ascii=False), encoding="utf-8")
    return 0


def main(argv: Sequence[str] | None = None) -> int:
    argumentos = list(sys.argv[1:] if argv is None else argv)
    if argumentos[:1] == ["--version"]:
        # El .exe de la ventana (H-017) no tenía esto: `--version` abría la ventana igual y se quedaba
        # esperando, porque antes de aquí todo lo que no era --autoprueba caía en mostrar la ventana.
        print(f"{NOMBRE} {__version__}")
        return 0
    app = QApplication.instance() or QApplication([sys.argv[0], *argumentos])
    QApplication.setApplicationName(NOMBRE)
    QApplication.setApplicationVersion(__version__)
    QApplication.setWindowIcon(QIcon(str(ICONO)))
    registro.configurar(configuracion.carpeta_datos())
    tema.instalar(cast(QApplication, app), str(configuracion.leer_preferencias().get("tema", "sistema")))
    registro.LOGGER.info("Inicio de %s %s", NOMBRE, __version__)
    if argumentos[:1] == ["--autoprueba"] and len(argumentos) == 3:
        return _autoprueba(argumentos[1], argumentos[2])
    avisador = Avisador()
    registro.instalar_manejadores(avisador.aviso.emit)
    ventana = Ventana()
    ventana.show()
    return app.exec()


if __name__ == "__main__":
    raise SystemExit(main())
