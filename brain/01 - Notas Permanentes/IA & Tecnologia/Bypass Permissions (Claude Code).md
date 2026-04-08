---
criado: 2026-03-31
atualizado: 2026-03-31
tags: [claude-code, segurança, configuração, permissões]
tipo: conceito
area: IA & Tecnologia
---

# Bypass Permissions (Claude Code)

Modo de operação que remove as confirmações de segurança do Claude Code, permitindo execução rápida sem interrupções.

## Ativação

"Allow dangerously skip permissions" nas configurações do agente.

## Quando usar

**Somente** quando o usuário está supervisionando o agente em tempo real.

## Trade-off

- **Com bypass:** Execução rápida, sem pausas para confirmação
- **Sem bypass:** Camadas de segurança ativas, agente pede autorização antes de comandos destrutivos

## Regra de ouro

Nunca ativar bypass em sessões não supervisionadas. Combinar com [[Plan Mode (Claude Code)]] para primeiro planejar, depois executar com velocidade.

## Alternativa recomendada

**[[Auto Mode (Claude Code)]]** — modo intermediário com classifier que avalia cada tool call. Permite tarefas longas com menos interrupções sem abrir mão da segurança. Preferível ao bypass na maioria dos casos.

## Conexões

- [[Claude Code]]
- [[Auto Mode (Claude Code)]]
- [[Plan Mode (Claude Code)]]
- [[Self-Healing Agêntico]]
