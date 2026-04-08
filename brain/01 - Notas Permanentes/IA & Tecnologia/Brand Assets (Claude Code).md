---
criado: 2026-03-31
atualizado: 2026-03-31
tags: [claude-code, design, marca, branding, identidade-visual]
tipo: técnica
area: IA & Tecnologia
---

# Brand Assets (Claude Code)

Técnica de fornecer ativos de marca ao Claude Code para garantir consistência visual sem repetir instruções em cada prompt.

## Como implementar

1. Criar pasta `/brand_assets` no projeto
2. Incluir: logotipo (SVG/PNG) + manual de identidade visual (cores hex, tipografia)
3. Referenciar com `@brand_guidelines` nos prompts

## Por que importa

O agente respeita as restrições cromáticas e estilísticas automaticamente. Elimina o risco de "estética de IA genérica" ao manter a identidade visual da marca.

## Conexões

- [[Claude Code]]
- [[Screenshot Loop (Claude Code)]]
- [[Skills (Claude Code)]]
