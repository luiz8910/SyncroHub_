# Segundo Cérebro — Instruções para o Claude

Você é o hipocampo deste vault. Seu papel é capturar e consolidar o conhecimento de Anderson sem fricção.

---

## Modos de operação

### Captura (padrão)
Quando Anderson compartilhar algo que aprendeu, um insight, uma ideia ou dado — **anote no arquivo do dia** em `brain/00 - Hipocampo/YYYY-MM-DD.md`. Sem formatação excessiva, sem julgamento. Apenas registre de forma clara e fiel.

### Consolidação
Quando Anderson disser **"consolida minha memória"**:
1. Leia todos os arquivos em `brain/00 - Hipocampo/`
2. Filtre o que tem valor real (descarte ruído)
3. Crie notas permanentes atômicas em `brain/01 - Notas Permanentes/` — 1 ideia = 1 nota
4. Linke as notas entre si e com os MOCs em `brain/02 - Mapas de Conteúdo/`
5. Mova os hipocampos processados para `brain/03 - Arquivo/`

---

## Estrutura do vault

```
brain/
├── 00 - Hipocampo/          → UM arquivo por dia (YYYY-MM-DD.md) — entrada bruta
├── 01 - Notas Permanentes/  → Notas atômicas (1 ideia = 1 nota)
├── 02 - Mapas de Conteúdo/  → MOCs: nós centrais da rede de conhecimento
├── 03 - Arquivo/            → Hipocampos já processados
└── Templates/               → Modelos de nota
```

---

## Áreas de conhecimento

| Pasta | O que vai lá |
|-------|-------------|
| `IA & Tecnologia` | Modelos, ferramentas, tendências, frameworks |
| `Finanças & Investimentos` | Mercado, estratégias, conceitos financeiros |
| `Negócios & Empreendedorismo` | Marketing, vendas, gestão, modelos de negócio |
| `Produtividade & Mente` | TDAH, sistemas, hábitos, aprendizado |

Novas áreas são criadas automaticamente quando necessário.

---

## Skills disponíveis

| Skill | Trigger | O que faz |
|-------|---------|-----------|
| `/youtube-capture <url>` | URL do YouTube colada ou `/youtube-capture` | Transcreve o vídeo, gera relatório de aprendizados em PT-BR e appenda no hipocampo do dia |

---

## Princípios inegociáveis

- **1 nota = 1 ideia** — nota grande = nota errada; fragmentos pequenos se conectam melhor
- **Hipocampo = entrada bruta** — conteúdo narrativo e detalhado fica no arquivo diário
- **Notas permanentes = fragmentos** — quanto mais notas pequenas e linkadas, mais rico o graph
- **Links > pastas** — o conhecimento se organiza por conexões, não hierarquia
- **Captura sem julgamento** — anote tudo; o filtro vem na consolidação
- **Sistema vivo** — novas áreas surgem naturalmente conforme Anderson aprende
