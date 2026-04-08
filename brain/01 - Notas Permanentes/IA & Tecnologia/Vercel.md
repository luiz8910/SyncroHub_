---
criado: 2026-03-31
atualizado: 2026-03-31
tags: [deploy, hosting, frontend, vercel, ci-cd]
tipo: ferramenta
area: IA & Tecnologia
---

# Vercel

Plataforma de hosting para frontends estáticos com auto-deploy integrado ao GitHub.

## Pipeline recomendada com Claude Code

| Fase | Plataforma | Função |
|------|-----------|--------|
| Desenvolvimento | Localhost | Testes iterativos e design |
| Controle de versão | GitHub | Histórico de commits |
| Front-end | Vercel | Hosting com auto-deploy |
| Back-end / automações | [[Modal - Deploy na Nuvem]] | Scripts Python, cron jobs |

## Como usar

1. Autenticar Claude no GitHub e fazer push inicial
2. Importar repositório no Vercel → gera URL de produção
3. Configurar domínios e DNS

## Regra de ouro

Sempre testar exaustivamente em localhost antes de autorizar o push para GitHub.

## Conexões

- [[Claude Code]]
- [[Modal - Deploy na Nuvem]]
- [[Framework WAT]]
