---
criado: 2026-04-08
atualizado: 2026-04-08
tags: [claude-code, permissões, segurança, auto-mode, configuração]
tipo: conceito
area: IA & Tecnologia
---

# Auto Mode (Claude Code)

Modo de permissão intermediário entre o modo conservador padrão e o [[Bypass Permissions (Claude Code)]] — permite tarefas longas com menos interrupções mantendo controle de segurança.

## O problema que resolve

| Modo | Comportamento | Problema |
|------|--------------|---------|
| Padrão ("ask before edits") | Para a cada escrita de arquivo ou comando bash | Impossibilita tarefas longas sem supervisão |
| Bypass permissions | Executa tudo sem confirmação | IA pode fazer qualquer coisa — perigoso em sessões não supervisionadas |
| **Auto Mode** | Classifier avalia cada tool call | Equilíbrio: velocidade + segurança |

## Como funciona

Um classificador avalia cada tool call antes da execução:
- **Ação segura** (ler arquivos, criar pastas, mover arquivos) → executa automaticamente
- **Ação arriscada** (deletar arquivos, modificações sensíveis, suspeita de prompt injection) → pausa e solicita confirmação explícita

## Vantagens sobre Bypass

- Elimina a necessidade de manter listas de allow/deny em arquivos de configuração local
- Detecta prompt injections automaticamente
- Permite "kick off e sair" sem o risco do bypass total

## Disponibilidade

Atualmente em research preview apenas para **planos em equipe** — expansão prevista.

## Conexões

- [[Bypass Permissions (Claude Code)]]
- [[Plan Mode (Claude Code)]]
- [[Self-Healing Agêntico]]
