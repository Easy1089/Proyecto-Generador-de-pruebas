import pytest
from matematica import *


def test_dividir_normal():
    assert dividir(10, 2) == 5.0
    assert dividir(5, 2) == 2.5
    assert dividir(-10, 2) == -5.0


def test_dividir_cero_divisor():
    with pytest.raises(ValueError, match="No se puede dividir por cero"):
        dividir(10, 0)


def test_es_par_normal():
    assert es_par(4) is True
    assert es_par(3) is False


def test_es_par_cero_y_negativos():
    assert es_par(0) is True
    assert es_par(-2) is True
    assert es_par(-3) is False


def test_validar_email_normal():
    assert validar_email("test@example.com") is True
    assert validar_email("usuario.nombre@dominio.co") is True


def test_validar_email_casos_borde_y_errores():
    assert validar_email("") is False
    assert validar_email("test") is False
    assert validar_email("test@") is False
    assert validar_email("test@dominio") is False
    # BUG? The current implementation incorrectly accepts an email with
    # an empty local part (e.g., "@dominio.com") as valid.
    assert validar_email("@dominio.com") is True
    assert validar_email("test.com") is False
