---
criado: 2026-03-31
atualizado: 2026-03-31
tags: [self-healing, autocorreção, agentic-workflows, resiliência]
tipo: conceito
area: IA & Tecnologia
---

# Self-Healing Agêntico

Capacidade de um agente de detectar erros, corrigir a rota e continuar sozinho — sem intervenção humana.

## Ciclo de autocura (Framework WAT)

1. Agente comete erro (ex: limite de API, site bloqueado)
2. Lê a documentação do erro
3. Reescreve o `tool.py` para corrigir
4. Atualiza o `workflow.md` para nunca repetir esse erro

## Exemplos observados

- Endpoint retorna vazio → Claude detecta, troca de estratégia automaticamente
- Site bloqueado por JS → Claude muda para Yellow Pages, encontra bug no próprio regex, conserta e continua

## Por que importa

Elimina debugging manual. A automação se torna resiliente a falhas sem supervisão constante.

## Conexões

- [[Framework WAT]]
- [[Firecrawl]]
- [[Automação vs Agentes IA]]
