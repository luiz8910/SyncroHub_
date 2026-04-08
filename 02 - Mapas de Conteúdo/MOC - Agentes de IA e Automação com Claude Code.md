---
tipo: moc
area: IA & Tecnologia
atualizado: 2026-04-03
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
- [[Agent Teams (Claude Code)]] — times de agentes experimentais com comunicação direta entre teammates; use Tmux para visualizar em paralelo

## Automação e Agendamento

- [[Tarefas Agendadas Nativas (Claude Code)]] — scheduled tasks nativas, stateless, catch-up 7 dias; exclusivo do app desktop
- [[Loop (Claude Code)]] — tarefas recorrentes session-bound via cron; limite de 3 dias; risco de context rot
- [[AutoDream (Claude Code)]] — consolidação automática de memória em background; comando `/dream`

## Arquitetura e Motor

- [[Claude Code como Harness]] — Claude Code é o chassis; o LLM é o motor substituível
- [[Modelos Open Source no Claude Code]] — Ollama (local, $0/token) e Open Router (nuvem, ~$0,14/M tokens)
- [[Haiku Leak (Claude Code)]] — gotcha ao usar Open Router: mapear Haiku ou gerar cobranças inesperadas

## Skills — SOPs para Agentes

- [[Skills (Claude Code)]] — visão geral; anatomy; locais vs. globais
- [[Carregamento Progressivo de Skills (Claude Code)]] — 3 níveis de carregamento por custo
- [[Framework de 6 Passos para Criar Skills (Claude Code)]] — como construir uma skill do zero
- [[Ciclo de Feedback de Skills (Claude Code)]] — iterar até excelência em 10-20 execuções
- [[Debugging de Skills (Claude Code)]] — diagnóstico de problemas comuns
- [[Skill Creator (Claude Code)]] — meta-skill oficial Anthropic para construir, testar e refinar skills autonomamente
- [[Capability Uplift vs Encoded Preference Skills]] — skills que expiram vs. skills que duram para sempre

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
| **Higiene de contexto** | `/clear` entre tarefas, MCP desconectado, `claude.md` < 200 linhas, `/compact` em 60% |
| **Modelo certo por tarefa** | Haiku (sub-agentes simples) → Sonnet (geral) → Opus (planejamento arquitetural) |
| **Auto Mode** | Caminho do meio entre modo conservador e bypass — classifier avalia cada tool call |
| **Agent Teams** | Máximo 3–5 agentes; atribuir territórios de arquivo para evitar sobrescrita |
| **Scheduled Tasks vs Loop** | Persistente longo prazo → Scheduled Tasks; monitoramento imediato → Loop |

## Stack Recomendada

```
Claude Code (VS Code)
├── MCP Servers (Firecrawl, Gmail, etc.)
├── Skills (design, domínios específicos, SOPs)
├── Framework WAT (workflows.md + tools.py)
├── Deploy → Modal (execuções simples / webhooks)
└── Deploy → Trigger.dev (workflows complexos, sub-tasks, retries)

Para times de agentes:
└── Paperclip (CEO → Equipe, Heartbeats)

Para usuários não-técnicos:
└── Claude Co-work (desktop, Pro/Max, connectors)
```

---
*Este mapa é atualizado conforme novas capturas em [[00 - Hipocampo/IA & Tecnologia]].*
