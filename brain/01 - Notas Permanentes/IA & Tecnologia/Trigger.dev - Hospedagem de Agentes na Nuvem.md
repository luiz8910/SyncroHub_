---
criado: 2026-04-02
atualizado: 2026-04-02
tags: [trigger.dev, deploy, nuvem, orquestração, agentes, automação]
tipo: ferramenta
area: IA & Tecnologia
---

# Trigger.dev — Hospedagem de Agentes na Nuvem

Plataforma para rodar agentes e workflows agênticos 24/7, com foco em orquestração e resiliência — alternativa ao [[Modal - Deploy na Nuvem]] quando o fluxo é complexo e interdependente.

## Por que Trigger.dev em vez de Modal

| Pilar | Trigger.dev | Modal |
|---|---|---|
| Agendamento (CRON) | Nativo no código | Serverless sob demanda |
| Retentativas automáticas | Configurável por tarefa | Manual |
| Orquestração (sub-tasks, filas) | Avançada | Limitada |
| Dashboard visual | Logs de ferramentas, runs, variáveis | Logs técnicos |

Use **Modal** para execuções rápidas e isoladas. Use **Trigger.dev** quando o workflow tem sub-tarefas granulares, retries e precisa de monitoramento visual.

## Integração com Claude Code

1. Fornecer `trigger_ref.md` + `claw.mmd` na raiz do projeto (RAG-lite para reduzir alucinações)
2. Instalar o **MCP Server do Trigger.dev** — permite ao Claude disparar execuções de teste diretamente
3. Claude Code gera os agentes em `/src/trigger`
4. Testar local com CLI → conectar GitHub → cada push faz deploy automático

## Deployment

```
Dev local (CLI + Project Ref)
    ↓ git push
GitHub → Trigger.dev (deploy automático no branch principal)
```

## Segurança

- Segredos em `.env` localmente (nunca no chat do Claude)
- No dashboard: Environment Variables em Development **e** Production
- Trigger.dev Secret Key: inserir diretamente no arquivo de config, nunca colar no chat

## Conexões

- [[Claude Code]]
- [[Modal - Deploy na Nuvem]]
- [[Idempotência com Search-before-Create]]
- [[Arquivos de Contexto como RAG-lite]]
- [[Plan Mode (Claude Code)]]
