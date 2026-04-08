---
criado: 2026-04-03
atualizado: 2026-04-03
tags: [skills, claude-code, tokens, performance]
tipo: conceito
area: IA & Tecnologia
---

# Carregamento Progressivo de Skills (Claude Code)

O Claude não carrega todas as skills de uma vez — ele lê em 3 níveis, do mais leve ao mais pesado, e para quando tiver o suficiente.

## Os 3 níveis

| Nível | O que lê | Custo |
|-------|----------|-------|
| 1 | Frontmatter do `SKILL.md` | ~100 tokens — identifica se a skill é relevante |
| 2 | `SKILL.md` completo | ~1-2k tokens — instrução suficiente para executar |
| 3 | Arquivos de suporte | Variável — só carregados se necessários para a tarefa |

## Por que isso importa

- Permite ter muitas skills registradas sem pagar tokens por todas elas em toda mensagem
- Motiva manter o frontmatter (`description`) preciso e descritivo — é o "filtro" que decide se a skill entra em ação
- Arquivos pesados (PDFs, CSVs, exemplos longos) ficam fora do SKILL.md e são puxados sob demanda

## Conexões

- [[Skills (Claude Code)]]
- [[Context Rot]]
- [[Higiene de Contexto (Claude Code)]]
