---
criado: 2026-04-08
atualizado: 2026-04-08
tags: [claude-code, open-source, ollama, open-router, custo, llm]
tipo: guia
area: IA & Tecnologia
---

# Modelos Open Source no Claude Code

O motor do Claude Code pode ser substituído por modelos open source via **Ollama** (local) ou **Open Router** (nuvem), reduzindo custo de tokens a quase zero.

## Método 1 — Ollama (local, custo zero por inferência)

Modelo recomendado: `qwen2.5:9b` (equilíbrio velocidade × precisão)

**Atenção:** mesmo para uso 100% local, a Anthropic exige conta ativa com chave de API e **depósito mínimo de $5** para validação inicial do harness. O saldo não é consumido pelo Ollama.

**Hardware mínimo:** 16GB RAM para modelos 9B — RAM insuficiente força swap de disco e torna o sistema inutilizável.

## Método 2 — Open Router (nuvem, baixo custo)

Configuração em `settings.local.json`:

```json
{
  "env": {
    "ANTHROPIC_AUTH_TOKEN": "SUA_CHAVE_OPEN_ROUTER",
    "ANTHROPIC_API_KEY": "",
    "ANTHROPIC_MODEL": "openrouter/modelo-escolhido",
    "CLAUDE_OPUS_MODEL": "openrouter/modelo-escolhido",
    "CLAUDE_SONNET_MODEL": "openrouter/modelo-escolhido",
    "CLAUDE_HAIKU_MODEL": "openrouter/modelo-escolhido"
  }
}
```

Mapear **todos os três modelos** é obrigatório — ver [[Haiku Leak (Claude Code)]].

## Comparativo de custo

| Modelo | Custo/M tokens |
|--------|---------------|
| Gemma 4 (Open Router) | ~$0,14 |
| Claude 3.5 Opus | ~$5,00 |

Economia de ~35x usando open source via Open Router.

## Tier de requisições Open Router

Depósito de $10 eleva o limite de 50 → **1.000 pedidos/dia**.

## Quando usar cada motor

| Tarefa | Motor ideal |
|--------|-------------|
| Scaffolding, organização de pastas | Qwen 2.5:9b (local) ou Minimax-m2.7 (Open Router) |
| Resolução de bugs complexos | Modelo mais robusto (Open Router) |
| Revisão final de lógica crítica | Sonnet nativo (Anthropic) |

## Conexões

- [[Claude Code como Harness]]
- [[Haiku Leak (Claude Code)]]
- [[Seleção de Modelo por Tipo de Tarefa (Claude Code)]]
- [[Custo Composto de Tokens (Claude Code)]]
