import pytest

from generador.agente import generar_pruebas

CODIGO = "def suma(a, b):\n    return a + b\n"
BUENA = "from modulo import suma\ndef test_ok():\n    assert suma(1, 2) == 3\n"
MALA = "from modulo import suma\ndef test_mal():\n    assert suma(1, 2) == 99\n"


def test_codigo_vacio_da_error():
    with pytest.raises(ValueError):
        generar_pruebas("   ", generador=lambda p: "", corrector=lambda p: "")


def test_exito_a_la_primera_no_usa_corrector():
    llamadas = []
    res = generar_pruebas(CODIGO, generador=lambda p: BUENA, corrector=lambda p: llamadas.append(p))
    assert res.exito and res.intentos == 0 and not llamadas


def test_corrector_arregla_pruebas_fallidas():
    res = generar_pruebas(CODIGO, generador=lambda p: MALA, corrector=lambda p: BUENA)
    assert res.exito and res.intentos == 1


def test_se_detiene_tras_dos_reintentos():
    res = generar_pruebas(CODIGO, generador=lambda p: MALA, corrector=lambda p: MALA)
    assert not res.exito and res.intentos == 2
