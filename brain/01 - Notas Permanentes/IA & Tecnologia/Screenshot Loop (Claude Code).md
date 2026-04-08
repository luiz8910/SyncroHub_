---
criado: 2026-03-31
atualizado: 2026-03-31
tags: [claude-code, puppeteer, ui, design, automação]
tipo: técnica
area: IA & Tecnologia
---

# Screenshot Loop (Claude Code)

Técnica onde o Claude Code captura screenshots do site em localhost via Puppeteer, analisa visualmente o resultado e corrige o código — tudo de forma autônoma.

## Como funciona

1. Configurar uma seção "Screenshot Workflow" no `claude.md`
2. O agente sobe o site em localhost
3. Captura screenshot com Puppeteer
4. Analisa visualmente alinhamento, cores e layout
5. Corrige o código automaticamente
6. Repete o ciclo até atingir o padrão estético definido

## Por que importa

Permite que a IA realize polimento de UI/UX sem intervenção manual. O agente vê o que o usuário veria no browser.

## Aviso crítico

Ao usar [[21st.dev]] com animações em movimento, **desativar o screenshot loop** (`/stop screenshot loop`). Capturar elementos animados causa loops de erro e consumo excessivo de tokens.

## Conexões

- [[Claude Code]]
- [[Brand Assets (Claude Code)]]
- [[21st.dev]]
