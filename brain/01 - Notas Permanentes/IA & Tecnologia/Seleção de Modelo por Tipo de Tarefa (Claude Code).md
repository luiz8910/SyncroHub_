---
criado: 2026-04-03
atualizado: 2026-04-03
tags: [claude-code, modelos, haiku, sonnet, opus, tokens, custo]
tipo: referência
area: IA & Tecnologia
---

# Seleção de Modelo por Tipo de Tarefa (Claude Code)

Usar o modelo errado para uma tarefa é desperdício de tokens e velocidade. Cada modelo tem um perfil de custo-benefício diferente.

## Tabela de seleção

| Modelo | Usar quando |
|--------|-------------|
| **Haiku** | Sub-agentes, tarefas simples, lookups, classificações rápidas |
| **Sonnet** | Codificação geral, escrita, análise de complexidade média |
| **Opus** | Planejamento arquitetural profundo, problemas ambíguos, design de sistemas |

## Princípio

O custo de Opus pode ser 5-15x maior que Haiku para a mesma tarefa. Sub-agentes que fazem buscas repetitivas ou tarefas simples não precisam de Opus — e usar Haiku neles preserva os limites de sessão para o trabalho que realmente requer capacidade máxima.

## Aplicação prática

- No [[Framework WAT]], sub-agentes de ferramentas simples → Haiku
- Orquestrador principal que planeja e decide → Sonnet ou Opus
- Refatoração arquitetural ou design de sistema complexo → Opus

## Conexões

- [[Higiene de Contexto (Claude Code)]]
- [[Custo Composto de Tokens (Claude Code)]]
- [[Framework WAT]]
- [[Claude Code]]
