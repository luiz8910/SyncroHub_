---
criado: 2026-04-02
atualizado: 2026-04-02
tags: [contexto, prompt-engineering, claude-code, rag, alucinações]
tipo: técnica
area: IA & Tecnologia
---

# Arquivos de Contexto como RAG-lite

Fornecer documentação técnica como arquivos de referência na raiz do projeto reduz alucinações do Claude Code e melhora a qualidade do código gerado para APIs específicas.

## O problema que resolve

Quando o Claude Code usa uma API pouco conhecida ou recente (ex: Trigger.dev), ele pode gerar código com padrões incorretos ou deprecados. Arquivos de contexto corrigem isso injetando a documentação correta antes do prompt.

## Como implementar

Criar na raiz do projeto:

- `trigger_ref.md` (ou `[ferramenta]_ref.md`) — documentação técnica, padrões de TypeScript, exemplos de código da API
- `claw.mmd` — diretrizes estratégicas e objetivos de alto nível do projeto

Colocar esses arquivos **antes** de iniciar qualquer prompt. Claude os utiliza como "few-shot" automático.

## Por que funciona

É uma forma de RAG manual e simples: em vez de buscar documentação dinamicamente, você a fornece diretamente no contexto. O modelo prioriza o que está no contexto sobre o que aprendeu no treinamento.

## Analogia

É como dar ao desenvolvedor o manual da API antes de pedir o código — em vez de deixá-lo adivinhar pela memória.

## Conexões

- [[Claude Code]]
- [[Context Rot]]
- [[Trigger.dev - Hospedagem de Agentes na Nuvem]]
- [[MCP Servers]]
