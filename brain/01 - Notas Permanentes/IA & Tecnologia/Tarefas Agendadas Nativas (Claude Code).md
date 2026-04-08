---
criado: 2026-04-08
atualizado: 2026-04-08
tags: [claude-code, scheduled-tasks, automação, agêntico, desktop]
tipo: ferramenta
area: IA & Tecnologia
---

# Tarefas Agendadas Nativas (Claude Code)

Funcionalidade que transforma o Claude Code em um "funcionário 24/7" — workflows agênticos que rodam automaticamente em horários definidos, sem gatilho manual.

## Como funciona

- Configurado via aba de agenda no app desktop ou comando `/schedule`
- Cada execução é uma **sessão stateless** (sem memória de execuções anteriores)
- O agente usa **self-healing agêntico**: ao encontrar erro, tenta alternativas em vez de apenas falhar

## Limitações

- Exclusivo do **app desktop** do Claude (não funciona em VS Code extension ou terminal)
- Requer o computador ligado e o app aberto para disparar no horário
- **Catch-up de 7 dias:** se o computador estiver desligado, ao religar o app executa tarefas perdidas dos últimos 7 dias

## Estratégia de contexto entre sessões

Como as sessões são stateless, para dar "memória" às tarefas:
1. Agente lê um arquivo de log antes de trabalhar
2. Ao terminar, sobrescreve esse mesmo arquivo com status, problemas e progresso
3. Próxima execução começa lendo o arquivo atualizado

## Diferença de Loop

| Aspecto | Scheduled Tasks | [[Loop (Claude Code)]] |
|---------|----------------|----------------------|
| Persistência | Armazenado em disco | Ligado à sessão ativa |
| Duração máxima | Indefinida | 3 dias |
| Recuperação | Catch-up automático | Não — se fechar a aba, cancela |
| Uso ideal | Automações recorrentes (diário/semanal) | Monitoramento imediato de sessão |

## Conexões

- [[Loop (Claude Code)]]
- [[Self-Healing Agêntico]]
- [[Higiene de Contexto (Claude Code)]]
- [[Claude Code]]
