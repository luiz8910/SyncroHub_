---
criado: 2026-03-31
atualizado: 2026-03-31
tags: [framework-WAT, agentic-workflows, claude-code, estrutura]
tipo: conceito
area: IA & Tecnologia
---

# Framework WAT

Estrutura de 3 camadas para organizar automações agênticas com [[Claude Code]].

Sem estrutura, a precisão do agente cai de 90% → 59% após 5 passos.

## As 3 camadas

| Camada | Arquivo | Função |
|---|---|---|
| **Workflows** | `.md` | SOPs em linguagem natural — o quê, inputs, como tratar erros |
| **Agents** | Claude Code | Lê workflows, toma decisões, coordena ferramentas |
| **Tools** | `.py` | Scripts gerados pela IA para ações específicas |

O `claude.md` no início do projeto ensina o Claude a seguir essa estrutura.

## Conexões

- [[Claude Code]]
- [[Self-Healing Agêntico]]
- [[Plan Mode (Claude Code)]]
- [[Automação vs Agentes IA]]
