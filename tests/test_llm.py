import pytest

from generador import llm


class RespuestaFalsa:
    def __init__(self, ok, status=200, texto="", datos=None):
        self.ok, self.status_code, self.text, self._datos = ok, status, texto, datos

    def json(self):
        return self._datos


def test_falta_la_clave(monkeypatch):
    monkeypatch.delenv("GEMINI_API_KEY", raising=False)
    with pytest.raises(RuntimeError, match="GEMINI_API_KEY"):
        llm.preguntar_gemini("hola")


def test_gemini_devuelve_el_texto(monkeypatch):
    monkeypatch.setenv("GEMINI_API_KEY", "clave-falsa")
    datos = {"candidates": [{"content": {"parts": [{"text": "hola"}]}}]}
    monkeypatch.setattr(llm.requests, "post", lambda *a, **k: RespuestaFalsa(True, datos=datos))
    assert llm.preguntar_gemini("hola") == "hola"


def test_groq_devuelve_el_texto(monkeypatch):
    monkeypatch.setenv("GROQ_API_KEY", "clave-falsa")
    datos = {"choices": [{"message": {"content": "hola"}}]}
    monkeypatch.setattr(llm.requests, "post", lambda *a, **k: RespuestaFalsa(True, datos=datos))
    assert llm.preguntar_groq("hola") == "hola"


def test_error_de_api_muestra_el_motivo(monkeypatch):
    monkeypatch.setenv("GROQ_API_KEY", "clave-falsa")
    monkeypatch.setattr(llm.requests, "post", lambda *a, **k: RespuestaFalsa(False, 404, "model not found"))
    with pytest.raises(RuntimeError, match="404"):
        llm.preguntar_groq("hola")