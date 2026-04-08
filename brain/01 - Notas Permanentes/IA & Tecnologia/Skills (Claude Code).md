---
criado: 2026-03-31
atualizado: 2026-04-03
tags: [skills, claude-code, conhecimento-dinâmico, sop]
tipo: conceito
area: IA & Tecnologia
---

# Skills (Claude Code)

Skills são **SOPs para agentes de IA** — você escreve uma vez e o agente segue o processo toda vez, com resultados consistentes. Da mesma forma que um funcionário humano é treinado lendo um SOP, o agente é treinado na skill.

## Anatomia

A pasta de uma skill vive em `.claude/skills/nome-da-skill/` e contém:
- `SKILL.md` — frontmatter YAML (name, description, campos opcionais) + instruções
- Arquivos de referência e scripts (opcionais, carregados sob demanda)

O carregamento é **progressivo** — veja [[Carregamento Progressivo de Skills (Claude Code)]].

## Diferença de MCP

- [[MCP Servers]] → conectam a serviços externos (ações)
- Skills → injetam conhecimento/contexto (saber como agir)

## Boas práticas

- **Hardcode dados fixos** (ex: IDs de listas do ClickUp) diretamente no SKILL.md — não busque via API se nunca mudam
- **`allowed-tools`** restringe quais ferramentas o agente pode usar, controlando custos e permissões
- Skills de 50 linhas já resolvem problemas reais; não precisa ser complexa
- Veja [[Framework de 6 Passos para Criar Skills (Claude Code)]] e [[Ciclo de Feedback de Skills (Claude Code)]]

## Locais vs. Globais

- **Locais** → `.claude/skills/` do projeto (específicas do contexto)
- **Globais** → `~/` (funcionam em qualquer projeto)

## Conexões

- [[Claude Code]]
- [[MCP Servers]]
- [[Framework WAT]]
- [[Carregamento Progressivo de Skills (Claude Code)]]
- [[Ciclo de Feedback de Skills (Claude Code)]]
- [[Framework de 6 Passos para Criar Skills (Claude Code)]]
- [[Debugging de Skills (Claude Code)]]
