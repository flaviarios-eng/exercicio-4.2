"""Cliente de teste do servidor MCP — Exercício 4.2.

Inicia servidor_mcp.py via stdio, lista as tools, chama criar_tarefa e
listar_tarefas, e imprime UM único JSON no stdout (lido pelo autograder).
"""

import asyncio
import json
import os
import sys

from mcp import ClientSession, StdioServerParameters, stdio_client

PASTA = os.path.dirname(os.path.abspath(__file__))


def extrair(resultado):
    """Converte o resultado de uma tool em objeto Python (dict ou list)."""
    estruturado = getattr(resultado, "structured_content", None)
    if estruturado is None:
        estruturado = getattr(resultado, "structuredContent", None)
    if estruturado is not None:
        # Listas e valores simples vêm embrulhados como {"result": ...}
        if isinstance(estruturado, dict) and list(estruturado.keys()) == ["result"]:
            return estruturado["result"]
        return estruturado
    itens = []
    for bloco in resultado.content:
        texto = getattr(bloco, "text", None)
        if texto is None:
            continue
        try:
            itens.append(json.loads(texto))
        except json.JSONDecodeError:
            itens.append(texto)
    return itens[0] if len(itens) == 1 else itens


async def main():
    parametros = StdioServerParameters(
        command=sys.executable,
        args=[os.path.join(PASTA, "servidor_mcp.py")],
    )
    # Os logs do servidor (stderr) são descartados: a saída deve ser só o JSON.
    with open(os.devnull, "w") as descarte:
        async with stdio_client(parametros, errlog=descarte) as (leitura, escrita):
            async with ClientSession(leitura, escrita) as sessao:
                await sessao.initialize()
                tools = await sessao.list_tools()
                nomes = [t.name for t in tools.tools]
                criado = extrair(await sessao.call_tool("criar_tarefa", {"titulo": "tarefa via mcp"}))
                lista = extrair(await sessao.call_tool("listar_tarefas", {}))

    if isinstance(lista, dict):  # lista com um único item, em versões antigas do SDK
        lista = [lista]

    envelope = {"tools": nomes, "criar_resultado": criado, "listar_resultado": lista}
    print(json.dumps(envelope, ensure_ascii=False))


if __name__ == "__main__":
    asyncio.run(main())
