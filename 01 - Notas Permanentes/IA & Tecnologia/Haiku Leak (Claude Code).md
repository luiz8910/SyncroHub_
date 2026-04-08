---
criado: 2026-04-08
atualizado: 2026-04-08
tags: [claude-code, open-router, custo, gotcha, configuração]
tipo: gotcha
area: IA & Tecnologia
---

# Haiku Leak (Claude Code)

Ao redirecionar o Claude Code para o Open Router, se **Haiku não for mapeado explicitamente**, o Claude Code invoca silenciosamente a API paga da Anthropic para tarefas menores (pesquisas, sub-agentes leves) — gerando cobranças inesperadas.

## Causa

O Claude Code usa três modelos distintos: Opus, Sonnet e Haiku. Se apenas Opus e Sonnet forem redirecionados, o Haiku continua apontando para a Anthropic.

## Solução

Mapear **todos os três** no `settings.local.json`:

```json
{
  "env": {
    "ANTHROPIC_AUTH_TOKEN": "SUA_CHAVE_OPEN_ROUTER",
    "ANTHROPIC_API_KEY": "",
    "CLAUDE_OPUS_MODEL": "openrouter/modelo",
    "CLAUDE_SONNET_MODEL": "openrouter/modelo",
    "CLAUDE_HAIKU_MODEL": "openrouter/modelo"
  }
}
```

A chave `ANTHROPIC_API_KEY` deve ser definida como string **vazia** para forçar o uso do `ANTHROPIC_AUTH_TOKEN` do Open Router.

## Conexões

- [[Modelos Open Source no Claude Code]]
- [[Claude Code como Harness]]
- [[Custo Composto de Tokens (Claude Code)]]
