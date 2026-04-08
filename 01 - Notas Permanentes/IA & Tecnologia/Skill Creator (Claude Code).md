---
criado: 2026-04-08
atualizado: 2026-04-08
tags: [claude-code, skills, skill-creator, meta-skill, anthropic]
tipo: ferramenta
area: IA & Tecnologia
---

# Skill Creator (Claude Code)

**Skill Creator** é a meta-skill oficial da Anthropic que ensina o Claude a construir, testar, medir e refinar outras skills autonomamente. Em vez de estudar manualmente as 33 páginas de melhores práticas, você equipa o agente com essa skill e ele aplica as diretrizes automaticamente.

## O que faz

- Cria skills a partir de uma descrição em linguagem natural
- Executa avaliações (evals) para detectar regressões de modelo
- Roda benchmarks para rastrear uso de tokens
- Faz **trigger tuning** — reescreve a descrição da skill para que seja disparada acuradamente

## Trigger Tuning

Conforme se acumulam mais skills, o risco de a IA chamar a skill errada cresce. O trigger tuning analisa e reescreve a seção de descrição da skill para corresponder ao vocabulário natural do usuário.

## O futuro das skills

> "Vamos conseguir apenas dizer em linguagem natural muito mais alta o que queremos e o modelo vai descobrir passos, regras e formato sozinho."

A tendência é que a criação de skills migre de especificações técnicas para intenção em linguagem natural.

## Conexões

- [[Skills (Claude Code)]]
- [[Capability Uplift vs Encoded Preference Skills]]
- [[Framework de 6 Passos para Criar Skills (Claude Code)]]
- [[Ciclo de Feedback de Skills (Claude Code)]]
