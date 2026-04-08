---
criado: 2026-04-03
atualizado: 2026-04-03
tags: [skills, claude-code, debugging, troubleshooting]
tipo: referência
area: IA & Tecnologia
---

# Debugging de Skills (Claude Code)

Três problemas comuns e suas soluções diretas.

## Tabela de diagnóstico

| Sintoma | Causa | Solução |
|---------|-------|---------|
| Skill não dispara | `description` no frontmatter está vago ou impreciso | Reescrever o campo `description` com palavras-chave que o usuário usa naturalmente |
| Skill dispara demais / em contextos errados | Gatilho muito amplo | Adicionar `disable-model-invocation: true` e usar gatilho explícito |
| Mesmo erro se repete em execuções diferentes | Regra implícita não documentada | Adicionar uma regra explícita no SKILL.md cobrindo aquele caso |

## Princípio geral

Cada erro recorrente é uma lacuna no SKILL.md. A skill melhora quando você documenta explicitamente o que aprendeu observando o agente falhar.

## Conexões

- [[Skills (Claude Code)]]
- [[Ciclo de Feedback de Skills (Claude Code)]]
- [[Carregamento Progressivo de Skills (Claude Code)]]
