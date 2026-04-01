---
criado: 2026-04-01
atualizado: 2026-04-01
tags: [claude-code, anthropic, remote, mobile, agentes]
tipo: funcionalidade
area: IA & Tecnologia
---

# Remote Control (Claude Code)

Permite operar o Claude Code a partir de qualquer dispositivo (celular, tablet, browser) enquanto o processamento continua 100% no computador host.

## Como funciona

- Arquitetura **local-first**: arquivos nunca vão para a cloud; o dispositivo remoto é apenas uma "janela"
- O computador host deve estar ligado e com o terminal aberto (suspensão é tolerada; fechar o terminal encerra a sessão)
- Grace period de 10 minutos em caso de perda de conexão antes de desconectar

## Como ativar

1. Nova sessão: `claude remote-control` no terminal
2. Sessão ativa: `/remote-control`
3. Pressionar espaço gera QR Code para parear o dispositivo

## Requisitos

- Plano **Pro** (~$20/mês) ou **Max** ($100–200/mês)
- Autenticação via conta Anthropic (API keys não funcionam)
- Apenas planos individuais (Team/Enterprise ainda não suportados)

## Riscos de segurança

- **Sem 2FA** nos links de sessão gerados
- Quem tiver o URL ou QR Code tem acesso total ao sistema de arquivos local
- **Nunca** compartilhar QR Code em lives, prints ou streams

## Conexões

- [[Claude Code]]
- [[Bypass Permissions (Claude Code)]]
- [[Heartbeat (Agentes IA)]]
