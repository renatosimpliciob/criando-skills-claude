# 2. Anatomia de uma skill

## A estrutura de pastas

```
nome-da-skill/
├── SKILL.md          ← obrigatório
├── scripts/          ← opcional: código executável
├── references/       ← opcional: documentos lidos quando necessário
└── assets/           ← opcional: arquivos usados no resultado (modelos, logos…)
```

Só o `SKILL.md` é obrigatório. Comece simples e adicione pastas quando sentir necessidade.

## O arquivo `SKILL.md`

Ele tem duas partes: o **frontmatter** (metadados em YAML, entre `---`) e o **corpo** (instruções em Markdown).

```markdown
---
name: relatorio-de-vendas
description: Gera o relatório mensal de vendas a partir de um CSV. Use sempre que o usuário enviar uma planilha ou CSV de vendas, pedir um relatório, resumo mensal, ranking de vendedores ou comparação entre meses.
---

# Relatório de vendas

## Passo 1 — Ler os dados
...
```

### Campos do frontmatter

| Campo | Obrigatório | Regras |
|-------|-------------|--------|
| `name` | ✅ | Só letras minúsculas, números e hífens. Até 64 caracteres. Não pode conter as palavras "anthropic" ou "claude". Deve bater com o nome da pasta. |
| `description` | ✅ | Até 1024 caracteres. Diz **o que** a skill faz **e quando** usar. Sem tags XML (`<` `>`). |

> Algumas plataformas aceitam campos extras (como `license` ou `allowed-tools` no Claude Code). Eles são opcionais; o essencial é `name` + `description`.

### O corpo

É texto livre em Markdown. Boas skills costumam ter:

1. **Visão geral** — uma ou duas frases sobre o objetivo;
2. **Passo a passo** — o processo, em ordem, no imperativo ("Leia", "Calcule", "Gere");
3. **Formato de saída** — um modelo exato do resultado esperado;
4. **Exemplos** — entrada → saída;
5. **Regras e armadilhas** — o que evitar e por quê;
6. **Ponteiros** para arquivos de `references/` e `scripts/`, dizendo **quando** usar cada um.

## As pastas opcionais

### `scripts/`
Código que o Claude **executa** em vez de reescrever toda vez. Ideal para tarefas determinísticas: converter formatos, calcular métricas, validar arquivos. Vantagem extra: o código do script não precisa entrar no contexto — só a saída dele.

### `references/`
Documentos que o Claude **lê quando precisa**: guia de estilo, tabela de preços, glossário, documentação de API. Mantêm o `SKILL.md` curto.

### `assets/`
Arquivos usados **no resultado**, não lidos como instrução: um modelo `.docx`, uma logo, um HTML base, uma planilha com fórmulas.

## Carregamento progressivo (o segredo da eficiência)

Skills são carregadas em três níveis:

```
Nível 1 ─ nome + descrição ........ sempre no contexto (~100 palavras)
Nível 2 ─ corpo do SKILL.md ....... quando a skill é acionada
Nível 3 ─ references/, scripts/ ... só quando o SKILL.md manda usar
```

Isso significa que você pode ter dezenas de skills instaladas sem "pesar" o Claude: ele só gasta contexto com o que for realmente usado.

**Regras práticas que derivam disso:**

- Mantenha o `SKILL.md` com **menos de ~500 linhas**. Passou disso? Mova detalhes para `references/`.
- No `SKILL.md`, diga **explicitamente** quando ler cada referência: _"Se o texto for jurídico, leia `references/juridico.md`."_
- Referências grandes (300+ linhas) devem ter um **sumário** no topo.
- Se a skill cobre variações (ex.: AWS, GCP, Azure), crie um arquivo por variação; o Claude lê só o relevante.

---

⬅️ Anterior: [1. O que é uma skill](01-o-que-e-uma-skill.md) · ➡️ Próximo: [3. Passo a passo](03-passo-a-passo.md)
