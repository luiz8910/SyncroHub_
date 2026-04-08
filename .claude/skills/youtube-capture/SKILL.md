---
name: youtube-capture
description: Use when someone shares a YouTube URL, pastes a youtube.com or youtu.be link, or asks to capture/summarize/transcribe a YouTube video. Automatically triggers on YouTube URLs. Arguments: the YouTube video URL.
argument-hint: <youtube-url>
---

## O que esta skill faz

Recebe uma URL do YouTube, processa via NotebookLM (sem carregar a transcrição no contexto do Claude), gera um relatório de aprendizados em PT-BR e appenda no arquivo diário do hipocampo (`00 - Hipocampo/YYYY-MM-DD.md`).

## Passos

### 1. Extrair URL

Obtenha a URL do YouTube:
- Se invocada com `/youtube-capture <url>`: use `$1` como URL
- Se detectada automaticamente: use a URL colada pelo usuário

### 2. Verificar autenticação do NotebookLM

```bash
notebooklm status
```

Se retornar erro de autenticação, instrua o usuário a rodar `notebooklm login` e encerre.

### 3. Criar notebook temporário

```bash
notebooklm create "YT Capture" --json
```

Salve o `id` do notebook retornado.

### 4. Adicionar o vídeo como fonte

```bash
notebooklm source add "<URL>" --notebook <notebook_id> --json
```

Salve o `source_id` retornado.

### 5. Aguardar processamento da fonte

```bash
PYTHONUTF8=1 notebooklm source wait <source_id> --notebook <notebook_id> --timeout 120
```

**Importante (Windows):** No Windows, o comando pode falhar com `UnicodeEncodeError` ao tentar imprimir o caractere `✓` no console, mesmo quando a fonte foi processada com sucesso. Nesse caso, **ignore o erro e prossiga** — a fonte está pronta. Encerre apenas se o erro for explicitamente de timeout ou de fonte não encontrada.

### 6. Obter conteúdo estruturado via ask

```bash
PYTHONUTF8=1 notebooklm ask "Provide: 1) exact video title and channel name, 2) summary in 3 paragraphs, 3) top 8 key learnings as bullet points, 4) 2-3 notable quotes from the speaker" --notebook <notebook_id> --json > scripts/guide_tmp.txt 2>&1
```

Leia o arquivo `scripts/guide_tmp.txt` usando **no máximo as primeiras 100 linhas** (o arquivo pode ter centenas de KB de referências extras que excedem o limite do Read tool). As primeiras ~10 linhas já contêm o campo `answer` completo com título, canal, resumo, aprendizados e citações em inglês — o restante são metadados de referência desnecessários.

### 8. Gerar o relatório em PT-BR

Com base no output do guia (e resposta complementar, se houver), gere o relatório. **Não carregue o texto do guia integralmente no contexto** — use apenas os pontos essenciais para montar a estrutura abaixo:

```markdown
---

## 📺 [título do vídeo]

> **Canal:** [nome do canal] | **URL:** [url]

### Resumo
[2-4 parágrafos resumindo o conteúdo central do vídeo de forma objetiva]

### Principais Aprendizados
- [aprendizado 1]
- [aprendizado 2]
- [aprendizado 3]
- [continue conforme necessário]

### Citações Marcantes
> "[trecho relevante da fala]"

> "[outro trecho relevante]"

---
```

Regras:
- Sempre em PT-BR, mesmo que o vídeo seja em inglês
- Resumo: objetivo e fiel ao conteúdo, sem opiniões
- Aprendizados: insights concretos e acionáveis
- Citações: apenas trechos que realmente valem registrar (máx. 3)
- Não fabrique informações que não estão no guia

### 9. Appendar no arquivo do dia

Arquivo alvo: `00 - Hipocampo/YYYY-MM-DD.md` (data atual no formato ISO)

- Se existe: appenda ao final
- Se não existe: crie e escreva o relatório

### 10. Apagar o notebook temporário e o arquivo temporário

```bash
PYTHONUTF8=1 notebooklm delete -n <notebook_id> -y
rm scripts/guide_tmp.txt
```

Isso mantém o NotebookLM limpo. Execute sem pedir confirmação ao usuário.

## Notas

- **Dependência:** `pip install notebooklm-py` + `notebooklm login` (autenticação Google uma vez)
- **Vídeos não processados pelo NotebookLM:** avise o usuário e encerre
- **Não carregue a transcrição bruta no contexto** — o objetivo é usar o guia do NotebookLM para evitar gasto excessivo de tokens
- **Tempo de processamento:** fontes levam 30s–2min para ficar prontas no NotebookLM
