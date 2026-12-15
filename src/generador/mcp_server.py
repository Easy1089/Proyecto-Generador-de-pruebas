"""Servidor MCP: permite que Copilot (u otro agente) use nuestra herramienta."""
from mcp.server.fastmcp import FastMCP

from .agente import generar_pruebas

mcp = FastMCP("generador-pruebas")


@mcp.tool()
def generar_pruebas_pytest(codigo: str) -> str:
    """Genera pruebas pytest para el código Python recibido y las verifica."""
    res = generar_pruebas(codigo)
    estado = "OK" if res.exito else "CON FALLOS"
    return f"# Estado: {estado} (correcciones: {res.intentos})\n{res.pruebas}"


if __name__ == "__main__":
    mcp.run()
