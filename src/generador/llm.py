"""Conexión con los dos LLMs gratuitos: Gemini (Google) y Groq (Llama)."""
import os

import requests
from dotenv import load_dotenv

load_dotenv()
TIMEOUT = 60


def _clave(nombre: str) -> str:
    valor = os.getenv(nombre)
    if not valor:
        raise RuntimeError(f"Falta la variable {nombre} en el archivo .env")
    return valor


def preguntar_gemini(prompt: str) -> str:
    """LLM 1: genera las pruebas."""
    modelo = os.getenv("GEMINI_MODEL", "gemini-flash-latest")
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{modelo}:generateContent"
    r = requests.post(
        url,
        headers={"x-goog-api-key": _clave("GEMINI_API_KEY")},
        json={"contents": [{"parts": [{"text": prompt}]}]},
        timeout=TIMEOUT,
    )
    r.raise_for_status()
    return r.json()["candidates"][0]["content"]["parts"][0]["text"]


def preguntar_groq(prompt: str) -> str:
    """LLM 2: corrige las pruebas cuando fallan."""
    modelo = os.getenv("GROQ_MODEL", "llama-3.3-70b-versatile")
    r = requests.post(
        "https://api.groq.com/openai/v1/chat/completions",
        headers={"Authorization": f"Bearer {_clave('GROQ_API_KEY')}"},
        json={"model": modelo, "messages": [{"role": "user", "content": prompt}]},
        timeout=TIMEOUT,
    )
    r.raise_for_status()
    return r.json()["choices"][0]["message"]["content"]
