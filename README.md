# Segundo Cérebro

Sistema de gestão de conhecimento pessoal — construído para uma mente que absorve muito e precisa de estrutura sem fricção.

---

## Como funciona

Este vault opera em dois modos: **captura** e **consolidação**.

### Captura (tempo real)
Fale para o Claude o que aprendeu, qualquer insight, qualquer ideia — sem filtro, sem formatação. Ele anota no hipocampo do dia em `00 - Hipocampo/`.

**Exemplos do que você pode dizer:**
- *"Aprendi hoje que juros compostos funcionam assim..."*
- *"Tive um insight sobre como o GPT-4 lida com contexto..."*
- *"Vi um dado interessante: 80% das startups falham por falta de mercado, não de produto"*

### Consolidação ("consolida minha memória")
Quando quiser processar tudo, diga **"consolida minha memória"**. O Claude vai:
1. Ler tudo no hipocampo
2. Filtrar o que tem valor
3. Criar notas permanentes atômicas em `01 - Notas Permanentes/`
4. Linkar as notas entre si e com os MOCs
5. Mover o hipocampo processado para `03 - Arquivo/`

---

## Estrutura

```
00 - Hipocampo/          → UM arquivo por dia (YYYY-MM-DD.md) — entrada bruta
01 - Notas Permanentes/  → Notas atômicas (1 ideia = 1 nota, quanto mais melhor)
02 - Mapas de Conteúdo/  → MOCs: nós centrais da rede neural
03 - Arquivo/            → Hipocampos já processados
Templates/               → Modelos de nota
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

## Graph View

Para ver a rede neural no Obsidian:
- Abra o **Graph View** (`Ctrl+G`)
- Os **MOCs** em `02 - Mapas de Conteúdo/` funcionam como nós centrais
- Cada nota permanente está conectada ao seu MOC e a notas relacionadas

---

## Princípios

- **1 nota = 1 ideia** — notas atômicas são mais fáceis de conectar; nota grande = nota errada
- **Hipocampo = relatório bruto** — conteúdo detalhado e narrativo fica só no arquivo diário
- **Notas permanentes = fragmentos** — quanto mais notas pequenas e linkadas, mais rico o graph
- **Links > pastas** — o conhecimento se organiza por conexões, não hierarquia
- **Captura sem julgamento** — anote tudo, o filtro vem na consolidação
- **Sistema vivo** — novas áreas surgem naturalmente conforme você aprende
