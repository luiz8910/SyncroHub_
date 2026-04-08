---
criado: 2026-04-03
atualizado: 2026-04-03
tags: [claude-co-work, contexto, consistência, produtividade]
tipo: prática
area: IA & Tecnologia
---

# Contexto Persistente no Claude Co-work

O Co-work "esquece" entre sessões como qualquer LLM. A solução é criar uma camada de contexto persistente via arquivos `.md` + instruções globais.

## Como montar

1. Crie uma pasta dedicada de workspace (ex: `~/Claude Workspace/`)
2. Adicione arquivos `.md` de referência:
   - **Sobre Mim** — cargo, empresa, objetivos, contexto pessoal
   - **Voz de Marca** — tom, estilo de escrita, palavras que usa ou evita
   - **Preferências de Trabalho** — como quer os outputs, ferramentas preferidas, fluxos comuns
3. Aponte o Co-work para essa pasta com acesso de leitura
4. Configure **instruções globais** no painel de configurações do app

## Resultado

- Menos orientação manual a cada novo projeto
- Outputs alinhados ao estilo do usuário desde a primeira execução
- Comportamento mais previsível e consistente

## Analogia

É o equivalente a dar ao funcionário um "manual de integração" que ele relê antes de cada tarefa.

## Conexões

- [[Claude Co-work]]
- [[Arquivos de Contexto como RAG-lite]]
- [[claude.md como Índice (Claude Code)]]
