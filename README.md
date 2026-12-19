# Generador de pruebas con IA

Agente que lee código Python, genera pruebas unitarias con **pytest** usando **Gemini**, las ejecuta y, si fallan, le pide a **Groq** que las corrija (hasta 2 veces). También se puede usar como herramienta **MCP** desde el modo Agente de GitHub Copilot en VS Code.

## Problema que resuelve

Escribir pruebas unitarias lleva tiempo y muchas veces se deja de lado. Este proyecto automatiza el primer borrador de las pruebas y comprueba que realmente funcionen antes de entregarlas.

## Cómo funciona

1. Se indica uno o más archivos Python.
2. **Gemini** (LLM 1) genera las pruebas con pytest.
3. Las pruebas se ejecutan en una carpeta temporal, con un límite de 30 segundos.
4. Si alguna falla, **Groq** (LLM 2) las corrige y se vuelven a ejecutar (máximo 2 correcciones).
5. Se guarda el archivo `test_<nombre>_generado.py` junto al original y se muestra un resumen.

## Tecnologías

| Componente | Herramienta |
|---|---|
| Lenguaje | Python |
| LLM que genera | Gemini (API gratuita de Google AI Studio) |
| LLM que corrige | Groq (API gratuita) |
| Pruebas | pytest |
| Integración continua | GitHub Actions |
| Agente / MCP | Servidor MCP con el paquete `mcp` |
| Editor | VS Code con GitHub Copilot Free y Cline |

## Cómo cumple la consigna

| Requisito | Dónde se cumple |
|---|---|
| Uso de Git y GitHub | Historial de commits, ramas y Pull Requests |
| Al menos dos LLMs | `src/generador/llm.py`: Gemini genera y Groq corrige |
| Claude Code o Cursor | Se usó Cursor hasta agotar los tokens de uso del plan gratuito y se reemplazó por Cline (ver `docs/uso-de-ia.md`) |
| Extensión de IA en VS Code | GitHub Copilot Free y Cline |
| Pruebas automatizadas | Carpeta `tests/` y workflow `.github/workflows/tests.yml` |
| MCP o agentes de IA | `src/generador/mcp_server.py` y `src/generador/agente.py` |
| Documentación técnica con IA | Este README y la carpeta `docs/`, generados con ayuda de IA y revisados manualmente |

## Estructura del proyecto

```
.
├── src/generador/
│   ├── llm.py           # Conexión con Gemini y Groq
│   ├── runner.py        # Ejecuta pytest en una carpeta temporal
│   ├── agente.py        # Ciclo: generar, ejecutar y corregir
│   ├── cli.py           # Uso desde la terminal (uno o varios archivos)
│   └── mcp_server.py    # Herramienta MCP para Copilot
├── tests/               # Pruebas del proyecto (con LLMs simulados)
├── ejemplos/            # Funciones de ejemplo para probar el agente
├── docs/                # Arquitectura, registro de uso de IA y resumen
├── .github/workflows/   # GitHub Actions
├── .vscode/mcp.json     # Configuración del servidor MCP
├── pyproject.toml
├── pytest.ini
├── requirements.txt
└── .env.example
```

## Instalación (Windows PowerShell)

```
python -m venv .venv
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.venv\Scripts\activate
pip install -r requirements.txt
pip install -e .
copy .env.example .env
```

En Mac o Linux, la activación es `source .venv/bin/activate` y la copia es `cp .env.example .env`.

## Configuración

1. Crear una clave gratuita de Gemini en [aistudio.google.com](https://aistudio.google.com).
2. Crear una clave gratuita de Groq en [console.groq.com](https://console.groq.com).
3. Completar el archivo `.env`, cada línea una sola vez, sin comillas ni espacios:

```
GEMINI_API_KEY=tu_clave_de_gemini
GROQ_API_KEY=tu_clave_de_groq
GEMINI_MODEL=gemini-3.5-flash-lite
GROQ_MODEL=openai/gpt-oss-20b
```

Los nombres de los modelos gratuitos cambian con frecuencia. Si una API responde 404, hay que revisar qué modelos están disponibles en cada servicio y actualizar el `.env`.

**El archivo `.env` contiene claves secretas y nunca debe subirse a GitHub.** El `.gitignore` ya lo excluye.

## Uso

Desde la carpeta raíz del proyecto, con el entorno virtual activado:

```
python -m generador.cli ejemplos/matematica.py
```

Para procesar varios archivos a la vez:

```
python -m generador.cli ejemplos/matematica.py ejemplos/otro.py
```

Al final se muestra un resumen con la cantidad de archivos cuyas pruebas pasan. Para ejecutar las pruebas generadas:

```
pytest ejemplos -v
```

## Pruebas del proyecto

```
pytest -v
```

Estas pruebas usan respuestas simuladas de los LLMs, por lo que no necesitan internet ni gastan el cupo gratuito de las APIs. Se ejecutan automáticamente con GitHub Actions en cada push y Pull Request.

## Uso como herramienta MCP

1. Abrir la carpeta del proyecto en VS Code.
2. Ejecutar `Ctrl + Shift + P`, elegir **MCP: List Servers**, seleccionar `generador-pruebas` y hacer clic en **Start Server**.
3. En el chat de GitHub Copilot, cambiar al modo **Agent**.
4. Pedir, por ejemplo: "Usá la herramienta generar_pruebas_pytest para generar pruebas de esta función".

La configuración está en `.vscode/mcp.json` y usa el Python del entorno virtual `.venv`.

## Problemas frecuentes

| Problema | Causa probable | Solución |
|---|---|---|
| `No module named 'generador'` | El paquete no está instalado | `pip install -e .` o `$env:PYTHONPATH="src"` |
| Error 400 "unexpected model name format" | Nombre de modelo repetido en el `.env` | Dejar `GEMINI_MODEL=nombre` una sola vez |
| Error 404 de Groq o Gemini | El modelo configurado ya no existe | Actualizar `GEMINI_MODEL` o `GROQ_MODEL` en el `.env` |
| Error 429 | Se superó el límite del plan gratuito | Esperar unos minutos y repetir |
| `getaddrinfo failed` | Falla de DNS o de conexión a internet | Revisar la red o usar un DNS público (8.8.8.8) |
| La activación del entorno virtual es bloqueada | Política de ejecución de PowerShell | `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass` |
| `No existe el archivo ejemplos\...` | La terminal está dentro de otra carpeta | Ejecutar desde la raíz del proyecto |

## Limitaciones

- El agente ejecuta el código que recibe para comprobar las pruebas. Debe usarse solo con código propio y de confianza.
- Que las pruebas pasen no garantiza que sean correctas: un modelo corrector puede ajustar una prueba para que coincida con un comportamiento erróneo del código. Las pruebas generadas deben revisarse manualmente.
- Las respuestas de los LLMs pueden variar entre ejecuciones.
- Los planes gratuitos de las APIs tienen límites de uso.

## Documentación adicional

- `docs/arquitectura.md`: diseño y responsabilidades de cada módulo.
- `docs/uso-de-ia.md`: registro de qué se le pidió a cada IA y qué se corrigió manualmente.
- `docs/resumen-proyecto.md`: resumen del desarrollo, problemas encontrados y soluciones.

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
