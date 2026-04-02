---
criado: 2026-04-02
atualizado: 2026-04-02
tags: [idempotência, deduplicação, agentes, workflow, boas-práticas]
tipo: padrão
area: IA & Tecnologia
---

# Idempotência com Search-before-Create

Padrão para evitar duplicatas em workflows agênticos que criam registros (leads, tarefas, entradas de banco de dados).

## O padrão

Antes de criar um registro, o agente **busca primeiro** usando um identificador único universal.

```
Executar workflow
  → Search: existe registro com este ID único?
      → Sim: pular (idempotente)
      → Não: Create
```

## Exemplo prático (gerador de leads para clínicas)

- Fonte dos dados: SERP API
- Identificador único: **Place ID** (estável, universal, não muda)
- Destino: ClickUp

Mesmo rodando o workflow toda semana, o ClickUp mantém registros únicos e limpos.

## Por que usar ID da fonte, não campos como nome/telefone

Nome e telefone podem ter pequenas variações de formatação. O ID da fonte de dados (Place ID, produto ID, etc.) é imutável — escolha sempre ele como chave de deduplicação.

## Conexões

- [[Trigger.dev - Hospedagem de Agentes na Nuvem]]
- [[Automação vs Agentes IA]]
