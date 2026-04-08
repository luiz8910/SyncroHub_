---
criado: 2026-04-08
atualizado: 2026-04-08
tags: [claude-code, agent-teams, multi-agente, experimental, tmux]
tipo: ferramenta
area: IA & Tecnologia
---

# Agent Teams (Claude Code)

Funcionalidade experimental que permite múltiplos agentes especializados trabalhando **em paralelo**, com comunicação direta entre si.

## Diferença de sub-agentes padrão

- **Sub-agentes padrão:** trabalham independentemente e sequencialmente, reportam só ao orquestrador
- **Agent Teams:** teammates compartilham uma lista de tarefas e podem se **mensagear diretamente**, permitindo iteração (ex: agente QA rejeita trabalho e devolve ao agente front-end)

## Setup

1. Ativar a feature experimental adicionando variável JSON no `settings.json`
2. Fornecer documentação oficial de agent teams como arquivo markdown no projeto (treina o Claude a construir teams melhores)

## Boas práticas

- **Sempre declare o objetivo primeiro** — agentes acordam sem contexto algum; o prompt principal deve explicitar o objetivo final
- **Atribua territórios de arquivo** — cada agente deve ownar arquivos específicos para evitar sobrescrita
- **Limite a 3–5 agentes** — cada agente ativo multiplica custo de tokens
- **Use Tmux** para visualizar agentes em painéis paralelos e interagir com teammates individuais

## Quando usar

**Use Agent Teams para:** tarefas complexas que exigem especialização paralela e iteração de qualidade (ex: frontend + backend + QA rodando simultâneos)

**Não use para:** tarefas simples ou sequenciais — sub-agentes padrão são mais rápidos e baratos

## Conexões

- [[Custo Composto de Tokens (Claude Code)]]
- [[Paperclip]]
- [[Self-Healing Agêntico]]
- [[Claude Code]]
