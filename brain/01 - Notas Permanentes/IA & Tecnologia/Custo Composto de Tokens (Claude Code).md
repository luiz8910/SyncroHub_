---
criado: 2026-04-03
atualizado: 2026-04-03
tags: [tokens, claude-code, performance, custo, contexto]
tipo: conceito
area: IA & Tecnologia
---

# Custo Composto de Tokens (Claude Code)

O consumo de tokens em sessões longas não é linear — é **composto**. A cada mensagem nova, o modelo relê todo o histórico da conversa desde o início.

## A matemática do problema

- Mensagem 1: lê 1 mensagem
- Mensagem 30: lê as 30 mensagens anteriores
- **Mensagem 30 pode custar 31x mais tokens do que a mensagem 1**

Em uma sessão real com 100+ mensagens, um desenvolvedor descobriu que **98,5% dos tokens foram gastos apenas relendo o histórico antigo** — não executando trabalho novo.

## Duplo custo

1. **Financeiro** — tokens esgotados mais rápido do que o esperado
2. **Qualidade** — fenômeno "loss in the middle": o modelo ignora informações no meio de contextos longos (veja [[Context Rot]])

## A solução

Não é um problema de limite — é um problema de **higiene de contexto**. Veja [[Higiene de Contexto (Claude Code)]].

> "A maioria das pessoas não precisa de um plano maior — precisa parar de reenviar o histórico inteiro da conversa 30 vezes quando poderia enviar apenas 5."

## Conexões

- [[Context Rot]]
- [[Higiene de Contexto (Claude Code)]]
- [[Claude Code]]
