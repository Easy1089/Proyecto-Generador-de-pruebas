"""Conexión con los dos LLMs gratuitos: Gemini (Google) y Groq."""
import os

import requests
from dotenv import load_dotenv

load_dotenv()
TIMEOUT = 120


def _clave(nombre: str) -> str:
    valor = os.getenv(nombre)
    if not valor:
        raise RuntimeError(f"Falta la variable {nombre} en el archivo .env")
    return valor


def _verificar(respuesta, servicio: str) -> None:
    """Si la API devolvió un error, lo mostramos con su motivo (no solo el número)."""
    if not respuesta.ok:
        raise RuntimeError(f"{servicio} respondió {respuesta.status_code}: {respuesta.text[:300]}")


def preguntar_gemini(prompt: str) -> str:
    """LLM 1: genera las pruebas."""
    modelo = os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite")
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{modelo}:generateContent"
    r = requests.post(
        url,
        headers={"x-goog-api-key": _clave("GEMINI_API_KEY")},
        json={"contents": [{"parts": [{"text": prompt}]}]},
        timeout=TIMEOUT,
    )
    _verificar(r, "Gemini")
    return r.json()["candidates"][0]["content"]["parts"][0]["text"]


def preguntar_groq(prompt: str) -> str:
    """LLM 2: corrige las pruebas cuando fallan."""
    modelo = os.getenv("GROQ_MODEL", "openai/gpt-oss-20b")
    r = requests.post(
        "https://api.groq.com/openai/v1/chat/completions",
        headers={"Authorization": f"Bearer {_clave('GROQ_API_KEY')}"},
        json={"model": modelo, "messages": [{"role": "user", "content": prompt}]},
        timeout=TIMEOUT,
    )
    _verificar(r, "Groq")
    return r.json()["choices"][0]["message"]["content"]