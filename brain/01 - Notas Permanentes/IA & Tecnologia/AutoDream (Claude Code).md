---
criado: 2026-04-08
atualizado: 2026-04-08
tags: [claude-code, autodream, memória, contexto, experimental]
tipo: ferramenta
area: IA & Tecnologia
---

# AutoDream (Claude Code)

Feature experimental que atua como sistema automático de limpeza e organização dos arquivos de memória do Claude Code. Opera como o cérebro humano consolida memória durante o sono.

## O que faz

- Consolida, mescla e limpa arquivos de memória (`.md`, `.mmd`) periodicamente
- Mantém contexto importante, elimina informação redundante
- **Não altera código ou scripts** — apenas arquivos de contexto

## Por que importa

Sem AutoDream, arquivos de memória crescem indefinidamente → janela de contexto fica "suja" → Claude precisa ser re-explicado sobre coisas que já sabia. Com AutoDream, cada sessão nova começa "afiada".

> "Remover tokens em excesso torna muito mais fácil para o Claude localizar informação específica — como encontrar uma bola rosa em um poço de bolas quando metade das azuis são removidas."

## Arquitetura de 3 camadas

1. **Sessões de código padrão** — execução de tarefas
2. **Auto-memória** — registra decisões e padrões automaticamente
3. **AutoDream** — consolida e poda a camada 2 periodicamente

## Ativação

- Manualmente: `/dream` ou linguagem natural ("faça o dream agora")
- Automaticamente: baseado em intervalos de tempo configuráveis ou número de sessões acumuladas
- **Ativação global, execução por projeto** — gerencia independentemente o contexto de cada projeto

## Conexões

- [[Higiene de Contexto (Claude Code)]]
- [[Context Rot]]
- [[claude.md como Índice (Claude Code)]]
