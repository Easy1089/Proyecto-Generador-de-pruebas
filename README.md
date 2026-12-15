# Generador de pruebas con IA

Agente que lee una función Python, genera pruebas con **pytest** usando Gemini,
las ejecuta y, si fallan, pide a Groq (Llama) que las corrija (máx. 2 veces).

## Problema
Escribir pruebas lleva tiempo y a menudo se omite. Este proyecto automatiza el primer borrador.

## Instalación
```
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env    # y completar las claves
```

## Uso
```
python -m generador.cli ejemplos/matematica.py
pytest
```
Como herramienta MCP: abrir la carpeta en VS Code, usar Copilot en modo Agente y activar `generador-pruebas`.

## Cómo cumple la consigna
| Requisito | Dónde |
|---|---|
| Git y GitHub | Historial de commits y Pull Request |
| Dos LLMs | `src/generador/llm.py` (Gemini y Groq) |
| Cursor | docs/uso-de-ia.md |
| Extensión IA en VS Code | GitHub Copilot Free |
| Pruebas automáticas | `tests/` + `.github/workflows/tests.yml` |
| MCP / agentes | `mcp_server.py` y `agente.py` |
| Documentación con IA | README y `docs/` (revisados por mí) |
