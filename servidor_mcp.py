"""Servidor MCP 'tarefas-mcp' — Exercício 4.2.

Expõe duas tools que chamam a API REST de tarefas do exercício 4.1
(que precisa estar rodando em http://localhost:8000).
Transporte: stdio (o cliente inicia este arquivo como subprocesso).
"""

import logging

import httpx

# Silencia os logs do httpx ("HTTP Request: ..."), para que a saída fique limpa.
logging.getLogger("httpx").setLevel(logging.WARNING)

# O SDK oficial do MCP renomeou FastMCP para MCPServer na versão 2.x.
# Este bloco funciona com as duas versões.
try:
    from mcp.server.mcpserver import MCPServer as Servidor  # mcp 2.x
except ImportError:
    from mcp.server.fastmcp import FastMCP as Servidor  # mcp 1.x

API = "http://localhost:8000"

mcp = Servidor("tarefas-mcp")


@mcp.tool()
def criar_tarefa(titulo: str) -> dict:
    """Cria uma tarefa na API de tarefas e devolve a tarefa criada (id, titulo, concluida)."""
    resposta = httpx.post(f"{API}/tarefas", json={"titulo": titulo}, timeout=10)
    resposta.raise_for_status()
    return resposta.json()


@mcp.tool()
def listar_tarefas() -> list:
    """Lista todas as tarefas cadastradas na API de tarefas."""
    resposta = httpx.get(f"{API}/tarefas", timeout=10)
    resposta.raise_for_status()
    return resposta.json()


if __name__ == "__main__":
    mcp.run()  # sem argumentos = transporte stdio
