"""Uso: python -m generador.cli ejemplos/matematica.py"""
import sys
from pathlib import Path

from .agente import generar_pruebas


def main() -> int:
    if len(sys.argv) != 2:
        print("Uso: python -m generador.cli <archivo.py>")
        return 1
    archivo = Path(sys.argv[1])
    if not archivo.exists():
        print(f"No existe el archivo {archivo}")
        return 1

    res = generar_pruebas(archivo.read_text(encoding="utf-8"))
    destino = archivo.parent / f"test_{archivo.stem}_generado.py"
    destino.write_text(res.pruebas.replace("from modulo import", f"from {archivo.stem} import"), encoding="utf-8")

    estado = "PASARON" if res.exito else "FALLARON"
    print(f"Pruebas {estado} (correcciones: {res.intentos}). Guardadas en {destino}")
    return 0 if res.exito else 2


if __name__ == "__main__":
    sys.exit(main())
