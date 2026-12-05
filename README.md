# Exercício 4.2 — Servidor MCP para a API de tarefas

**Aluna:** Flavia Rios
**Disciplina:** IDP-TD 2026 — Transformação Digital no Governo

Servidor MCP local (`tarefas-mcp`) que expõe duas tools para um agente de IA usar a API REST de tarefas do exercício 4.1 (https://github.com/flaviarios-eng/exercicio-4.1).

## Tools

| Tool | Parâmetros | O que faz |
|---|---|---|
| `criar_tarefa` | `titulo: str` | POST /tarefas na API e devolve a tarefa criada |
| `listar_tarefas` | — | GET /tarefas na API e devolve a lista |

Transporte: stdio. A API do 4.1 precisa estar rodando em http://localhost:8000.

## Como executar

    python3 -m pip install -r requirements.txt
    python3 cliente_teste.py

O `cliente_teste.py` inicia o servidor, lista as tools, chama as duas e imprime um único JSON.

## Reflexão

**Que detalhe da sua API o MCP tornou irrelevante para quem chama?**
Com o MCP, quem chama não precisa saber a URL, o verbo HTTP, o formato do corpo JSON nem os códigos de status da API: basta chamar a tool `criar_tarefa` pelo nome, com um título.
