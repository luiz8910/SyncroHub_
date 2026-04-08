---
criado: 2026-04-03
atualizado: 2026-04-03
tags: [tokens, claude-code, produtividade, contexto, boas-práticas]
tipo: referência
area: IA & Tecnologia
---

# Higiene de Contexto (Claude Code)

Conjunto de hábitos para manter o consumo de tokens baixo e a qualidade das respostas alta. Organizado em 3 tiers de complexidade crescente.

## Tier 1 — Hábitos simples

- **`/clear` entre tarefas não relacionadas** — começar nova sessão é exponencialmente mais barato que continuar uma longa
- **Desconectar servidores MCP não utilizados** — cada servidor carrega suas definições de ferramentas no contexto a cada mensagem
- **Agrupar prompts** — envie múltiplas instruções em uma única mensagem em vez de mensagens separadas sequenciais

## Tier 2 — Estratégias intermediárias

- **`claude.md` abaixo de 200 linhas** — tratar como índice (aponta onde os dados estão), não como repositório; veja [[claude.md como Índice (Claude Code)]]
- **Plan Mode antes de agir** — força o Claude a mapear a abordagem e tirar dúvidas antes de gastar tokens em caminhos errados; veja [[Plan Mode (Claude Code)]]
- **`/compact` em ~60% de capacidade** — compactamento manual com instruções específicas preservadas, antes que o contexto se degrade naturalmente em 95%

## Tier 3 — Otimizações avançadas

- **Escolha o modelo certo para cada tarefa** — veja [[Seleção de Modelo por Tipo de Tarefa (Claude Code)]]
- **Agende workloads pesados fora do horário de pico** — limites são drenados mais lentamente nas tardes, noites e fins de semana (pico = 8h-14h ET em dias úteis)
- **Sub-agentes para buscas pesadas** — delegar lookups volumosos sem inflar o contexto principal

## Conexões

- [[Custo Composto de Tokens (Claude Code)]]
- [[Context Rot]]
- [[Plan Mode (Claude Code)]]
- [[claude.md como Índice (Claude Code)]]
- [[Seleção de Modelo por Tipo de Tarefa (Claude Code)]]
- [[Claude Code]]
