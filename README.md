# 🧠 Criando Skills para o Claude

> Um guia prático, em português, para você criar, testar e publicar **skills** que ensinam o Claude a fazer tarefas do seu jeito.

[![Licença: MIT](https://img.shields.io/badge/licen%C3%A7a-MIT-blue.svg)](LICENSE)
[![Contribuições bem-vindas](https://img.shields.io/badge/contribui%C3%A7%C3%B5es-bem--vindas-brightgreen.svg)](CONTRIBUTING.md)

---

## O que você vai aprender

Uma **skill** é uma pasta com instruções (um arquivo `SKILL.md`) e, se quiser, scripts, modelos e materiais de referência. O Claude lê a skill quando a tarefa pede, e passa a seguir o seu processo: o seu formato de relatório, o seu checklist de revisão, a sua forma de organizar uma ata.

Ao final deste repositório você saberá:

- ✅ O que é uma skill e quando vale a pena criar uma
- ✅ Como é a estrutura de uma skill (e por que ela é assim)
- ✅ Escrever um `SKILL.md` que o Claude realmente usa
- ✅ Adicionar scripts, referências e modelos
- ✅ Instalar e testar no Claude.ai, no Claude Code e na API
- ✅ Validar e empacotar sua skill com os scripts deste repo

---

## 🚀 Comece em 5 minutos

```bash
# 1. Clone o repositório
git clone https://github.com/renatosimpliciob/criando-skills-claude.git
cd criando-skills-claude

# 2. Copie o modelo para uma nova skill
cp -r template minha-primeira-skill

# 3. Edite o SKILL.md (nome, descrição e instruções)

# 4. Valide
python3 scripts/validar_skill.py minha-primeira-skill

# 5. Empacote em .zip para enviar ao Claude.ai
bash scripts/empacotar_skill.sh minha-primeira-skill
```

A skill mais simples possível é só isto:

```markdown
---
name: ata-de-reuniao
description: Transforma anotações soltas de reunião em uma ata organizada. Use sempre que o usuário colar notas de reunião, transcrição ou pedir uma ata, resumo de reunião ou lista de próximos passos.
---

# Ata de reunião

1. Identifique participantes, data e objetivo.
2. Liste as decisões tomadas.
3. Liste as tarefas no formato: **Responsável** — tarefa — prazo.
4. Termine com pontos em aberto.
```

---

## 📚 Guia (leia na ordem)

| # | Capítulo | O que tem |
|---|----------|-----------|
| 1 | [O que é uma skill](docs/01-o-que-e-uma-skill.md) | Conceito, quando usar, skill × prompt × projeto |
| 2 | [Anatomia de uma skill](docs/02-anatomia.md) | Pastas, frontmatter, carregamento progressivo |
| 3 | [Passo a passo: sua primeira skill](docs/03-passo-a-passo.md) | Do zero até funcionando |
| 4 | [Escrevendo bem: boas práticas](docs/04-boas-praticas.md) | Descrição que dispara, instruções claras, erros comuns |
| 5 | [Instalar e testar](docs/05-instalar-e-testar.md) | Claude.ai, Claude Code e API |
| 6 | [Perguntas frequentes](docs/06-faq.md) | Dúvidas comuns e solução de problemas |

---

## 🧩 Exemplos prontos

Três skills completas, da mais simples para a mais avançada:

| Exemplo | Nível | Mostra como usar |
|---------|-------|------------------|
| [`ata-de-reuniao`](exemplos/ata-de-reuniao) | 🟢 Básico | Só o `SKILL.md` |
| [`revisor-de-texto`](exemplos/revisor-de-texto) | 🟡 Intermediário | `SKILL.md` + `references/` (guia de estilo) |
| [`relatorio-de-vendas`](exemplos/relatorio-de-vendas) | 🔴 Avançado | `SKILL.md` + `scripts/` (Python) + `assets/` (modelo) |

---

## 🗂️ Estrutura do repositório

```
criando-skills-claude/
├── README.md               ← você está aqui
├── docs/                   ← o guia, capítulo por capítulo
├── template/               ← modelo para copiar e começar
│   └── SKILL.md
├── exemplos/               ← skills completas para estudar
│   ├── ata-de-reuniao/
│   ├── revisor-de-texto/
│   └── relatorio-de-vendas/
├── scripts/
│   ├── validar_skill.py    ← confere frontmatter, nome e descrição
│   └── empacotar_skill.sh  ← gera o .zip para upload
├── CONTRIBUTING.md
└── LICENSE
```

---

## 🔗 Links oficiais

- Documentação de Agent Skills: https://docs.claude.com/en/docs/agents-and-tools/agent-skills/overview
- Central de ajuda do Claude: https://support.claude.com
- Repositório oficial de skills da Anthropic: https://github.com/anthropics/skills

> ⚠️ Os produtos evoluem rápido. Se algum menu ou caminho mudou, confira a documentação oficial e abra uma *issue* aqui para atualizarmos.

---

## 🤝 Contribua

Achou um erro, tem uma skill legal para virar exemplo ou quer traduzir algo? Veja o [CONTRIBUTING.md](CONTRIBUTING.md).

## 📄 Licença

[MIT](LICENSE) — use, copie e adapte à vontade.
