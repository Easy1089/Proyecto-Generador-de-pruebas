from generador.runner import ejecutar_pruebas, limpiar_codigo

CODIGO = "def suma(a, b):\n    return a + b\n"


def test_limpiar_quita_backticks():
    assert limpiar_codigo("```python\nx = 1\n```") == "x = 1\n"


def test_pruebas_correctas_pasan():
    pruebas = "from modulo import suma\ndef test_ok():\n    assert suma(1, 2) == 3\n"
    ok, _ = ejecutar_pruebas(CODIGO, pruebas)
    assert ok


def test_pruebas_incorrectas_fallan():
    pruebas = "from modulo import suma\ndef test_mal():\n    assert suma(1, 2) == 99\n"
    ok, salida = ejecutar_pruebas(CODIGO, pruebas)
    assert not ok
    assert "failed" in salida.lower()
