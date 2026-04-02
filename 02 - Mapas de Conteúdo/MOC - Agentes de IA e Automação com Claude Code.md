---
tipo: moc
area: IA & Tecnologia
atualizado: 2026-04-02
---

# MOC — Agentes de IA e Automação com Claude Code

Mapa central de tudo que aprendi sobre construção de workflows agênticos, orquestração de agentes e deploy de automações.

---

## Fundamentos Conceituais

- [[Workflows Agênticos com Claude Code]] — o que são, analogia do restaurante, framework WAT, self-healing, context rot
- [[Claude Code - Framework WAT e Deploy na Nuvem]] — estrutura em 3 camadas (Workflows/Agents/Tools), Plan Mode, autocura, deploy com Modal

## Ferramentas e Integrações

- [[Firecrawl - Extração Web com IA]] — scraping, mapping, crawling, branding, screenshots via MCP; plano gratuito: 500 créditos
- [[Paperclip - Orquestração de Times de Agentes]] — multi-agente, Soul + Tools + Heartbeat, hierarquia CEO→Equipe, humano como "The Board"
- [[Trigger.dev - Hospedagem de Agentes na Nuvem]] — deploy com orquestração, sub-tasks, retries automáticos, dashboard visual; alternativa ao Modal para workflows complexos
- [[Arquivos de Contexto como RAG-lite]] — fornecer `[api]_ref.md` na raiz do projeto reduz alucinações e força padrões corretos desde a 1ª iteração

## Padrões e Boas Práticas

| Padrão | Onde Aplicar |
|---|---|
| **Plan Mode primeiro** | Qualquer automação nova — força clareza de requisitos |
| **Self-healing** | Logs de erro → IA corrige `tool.py` e atualiza `workflow.md` |
| **Heartbeat** | Agentes que precisam rodar proativamente sem gatilho humano |
| **Context rot** | Compactar conversa quando contexto passa de ~60% de capacidade |
| **Linha de chegada** | Sempre definir condição de parada (ex: "pare com 75 resultados") |
| **`.env` + Secrets** | Nunca colar API keys no chat — sempre arquivos de ambiente |
| **Idempotência** | Search-before-Create + ID único da fonte (ex: Place ID) evita duplicatas em workflows recorrentes |

## Stack Recomendada

```
Claude Code (VS Code)
├── MCP Servers (Firecrawl, Gmail, etc.)
├── Skills (design, domínios específicos)
├── Framework WAT (workflows.md + tools.py)
├── Deploy → Modal (execuções simples / webhooks)
└── Deploy → Trigger.dev (workflows complexos, sub-tasks, retries)

Para times de agentes:
└── Paperclip (CEO → Equipe, Heartbeats)
```

---
*Este mapa é atualizado conforme novas capturas em [[00 - Hipocampo/IA & Tecnologia]].*
