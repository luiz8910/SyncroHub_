---
criado: 2026-04-03
atualizado: 2026-04-03
tags: [claude-code, claude-md, contexto, tokens, configuração]
tipo: prática
area: IA & Tecnologia
---

# claude.md como Índice (Claude Code)

O arquivo `claude.md` é recarregado a cada mensagem — por isso seu tamanho impacta diretamente o consumo de tokens da sessão inteira.

## A regra

**Manter abaixo de 200 linhas.** Tratar como um índice, não como uma enciclopédia.

## O que vai no claude.md

- Ponteiros para onde encontrar informações (ex: "regras de estilo → `docs/style-guide.md`")
- Instruções críticas que se aplicam a todo contexto
- Links para skills relevantes

## O que NÃO vai no claude.md

- Documentação completa de APIs
- Exemplos longos de código
- Qualquer conteúdo que poderia viver em um arquivo separado carregado sob demanda

## Por que isso importa

Um `claude.md` de 500 linhas adicionado a cada uma das 50 mensagens de uma sessão = 25.000 tokens gastos apenas com o arquivo de configuração — sem contar o histórico da conversa.

## Conexões

- [[Higiene de Contexto (Claude Code)]]
- [[Custo Composto de Tokens (Claude Code)]]
- [[Carregamento Progressivo de Skills (Claude Code)]]
- [[Context Rot]]
