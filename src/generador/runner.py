"""Ejecuta las pruebas generadas en una carpeta temporal."""
import subprocess
import sys
import tempfile
from pathlib import Path


def limpiar_codigo(texto: str) -> str:
    """Saca los ```python ... ``` que suelen agregar los LLMs."""
    lineas = [l for l in texto.strip().splitlines() if not l.strip().startswith("```")]
    return "\n".join(lineas).strip() + "\n"


def ejecutar_pruebas(codigo_fuente: str, codigo_pruebas: str) -> tuple[bool, str]:
    """Devuelve (pasaron_todas, salida_de_pytest)."""
    with tempfile.TemporaryDirectory() as carpeta:
        base = Path(carpeta)
        (base / "modulo.py").write_text(codigo_fuente, encoding="utf-8")
        (base / "test_modulo.py").write_text(codigo_pruebas, encoding="utf-8")
        try:
            r = subprocess.run(
                [sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider"],
                cwd=base, capture_output=True, text=True, timeout=30,
            )
        except subprocess.TimeoutExpired:
            return False, "Las pruebas tardaron más de 30 segundos (¿bucle infinito?)."
        return r.returncode == 0, r.stdout + r.stderr
