"""Agente: genera pruebas, las ejecuta y las corrige si fallan."""
from dataclasses import dataclass

from .llm import preguntar_gemini, preguntar_groq
from .runner import ejecutar_pruebas, limpiar_codigo

MAX_REINTENTOS = 2

PROMPT_GENERAR = """Sos un experto en Python y pytest.
Escribí pruebas unitarias para este código. El código está en un archivo llamado
modulo.py, así que importalo con: from modulo import *
Incluí casos normales, casos borde (vacío, cero, negativos) y errores esperados.
Respondé SOLO con el código de las pruebas, sin explicaciones.

CÓDIGO:
{codigo}
"""

PROMPT_CORREGIR = """Estas pruebas de pytest fallaron. Corregilas.
Si el error está en el CÓDIGO y no en las pruebas, ajustá la prueba para que
refleje el comportamiento real y agregá un comentario # BUG? explicándolo.
Respondé SOLO con el código completo de las pruebas.

CÓDIGO:
{codigo}

PRUEBAS:
{pruebas}

SALIDA DE PYTEST:
{salida}
"""


@dataclass
class Resultado:
    pruebas: str
    exito: bool
    intentos: int
    salida: str


def generar_pruebas(codigo: str, generador=preguntar_gemini, corrector=preguntar_groq) -> Resultado:
    """generador y corrector se pueden reemplazar por funciones falsas en los tests."""
    if not codigo.strip():
        raise ValueError("El código está vacío")

    pruebas = limpiar_codigo(generador(PROMPT_GENERAR.format(codigo=codigo)))
    exito, salida = ejecutar_pruebas(codigo, pruebas)
    intentos = 0

    while not exito and intentos < MAX_REINTENTOS:
        intentos += 1
        prompt = PROMPT_CORREGIR.format(codigo=codigo, pruebas=pruebas, salida=salida)
        pruebas = limpiar_codigo(corrector(prompt))
        exito, salida = ejecutar_pruebas(codigo, pruebas)

    return Resultado(pruebas, exito, intentos, salida)
