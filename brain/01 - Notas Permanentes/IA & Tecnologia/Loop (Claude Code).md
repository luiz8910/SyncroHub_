---
criado: 2026-04-08
atualizado: 2026-04-08
tags: [claude-code, loop, cron, automação, sessão]
tipo: ferramenta
area: IA & Tecnologia
---

# Loop (Claude Code)

Skill que permite configurar tarefas recorrentes usando linguagem natural dentro de uma sessão ativa. Usa `cron create`, `cron list` e `cron delete` internamente.

## Uso

```
/loop 5m verifique o status do deploy
/loop 1h consulte meu ClickUp e me avise se algo ficou atrasado
```

Sem especificar intervalo, o padrão é 10 minutos.

## Características

- **Session-bound:** completamente amarrado à sessão — fechar a aba cancela todos os loops imediatamente
- **Sem visibilidade cross-session:** um loop rodando em uma aba não pode ser visto ou gerenciado de outra
- **Limite de 3 dias:** expiram automaticamente como medida de segurança
- **Context rot:** loops frequentes na mesma sessão consomem tokens continuamente, preenchendo a janela de contexto

## Quando usar vs Scheduled Tasks

Use **Loop** para: monitorar deploy ativo, checar emails urgentes, lembretes de curto prazo (dias)

Use **[[Tarefas Agendadas Nativas (Claude Code)]]** para: automações persistentes (diário, semanal, mensal)

> "É uma pergunta simples: você precisa de ajuda agora em um projeto ou você precisa de ajuda todo dia ou toda semana?"

## Conexões

- [[Tarefas Agendadas Nativas (Claude Code)]]
- [[Context Rot]]
- [[Higiene de Contexto (Claude Code)]]
