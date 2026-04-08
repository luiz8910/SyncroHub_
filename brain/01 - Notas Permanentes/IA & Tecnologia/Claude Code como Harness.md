---
criado: 2026-04-08
atualizado: 2026-04-08
tags: [claude-code, arquitetura, harness, llm]
tipo: conceito
area: IA & Tecnologia
---

# Claude Code como Harness

Claude Code é um **harness** (chassis de execução) que envolve um LLM. Não é o modelo — é a estrutura que organiza arquivos, gerencia permissões, executa ferramentas e conduz planos de desenvolvimento.

## Analogia do carro e motor

- **O Carro (Claude Code):** chassis operacional — organiza o sistema de arquivos, gerencia permissões, executa planos complexos via ferramentas integradas
- **O Motor (LLM):** inteligência que processa pedidos e decide qual ferramenta usar — por padrão Sonnet/Opus/Haiku da Anthropic, mas **substituível**

"Abrir o capô" significa trocar o motor por um modelo open source (Ollama, Open Router) sem mudar o chassis.

## Por que isso importa

Desacoplar harness do motor permite:
- Escolher o modelo certo para cada tipo de tarefa (custo × performance)
- Executar 100% local com modelos open source
- Eliminar custo marginal por token em tarefas iterativas

## Conexões

- [[Modelos Open Source no Claude Code]]
- [[Haiku Leak (Claude Code)]]
- [[Seleção de Modelo por Tipo de Tarefa (Claude Code)]]
- [[Custo Composto de Tokens (Claude Code)]]
- [[Claude Code]]
