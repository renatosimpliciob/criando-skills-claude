# 3. Passo a passo: sua primeira skill

Vamos criar juntos a skill **`ata-de-reuniao`**, que transforma anotações bagunçadas em uma ata organizada. A versão final está em [`exemplos/ata-de-reuniao`](../exemplos/ata-de-reuniao).

## Passo 1 — Defina o objetivo (antes de escrever qualquer coisa)

Responda a quatro perguntas:

1. **O que a skill faz?** → Organiza notas de reunião em uma ata padronizada.
2. **Quando deve ser usada?** → Quando alguém cola notas/transcrição de reunião ou pede ata, resumo de reunião, próximos passos.
3. **Qual o formato da saída?** → Markdown com cabeçalho, decisões, tarefas (responsável, prazo) e pendências.
4. **Como saber se funcionou?** → Todas as tarefas têm responsável; nada inventado; decisões separadas de discussões.

> 💡 Dica: faça a tarefa uma vez com o Claude no chat, corrigindo até ficar bom. Depois peça: _"transforme o que fizemos numa skill"_. As correções que você fez viram regras.

## Passo 2 — Crie a pasta

```bash
cp -r template ata-de-reuniao
```

O nome da pasta deve ser igual ao campo `name`.

## Passo 3 — Escreva o frontmatter

```yaml
---
name: ata-de-reuniao
description: Transforma anotações soltas ou transcrições de reunião em uma ata organizada, com decisões, tarefas com responsável e prazo, e pendências. Use sempre que o usuário colar notas de reunião, transcrição de call, pedir uma ata, resumo de reunião, lista de encaminhamentos ou próximos passos, mesmo que não use a palavra "ata".
---
```

Repare que a descrição:
- começa com **o que faz**;
- lista **gatilhos** concretos (palavras e situações);
- é um pouco "insistente" ("use sempre que…", "mesmo que não use a palavra…"). Isso ajuda, porque modelos tendem a usar skills **de menos**, não de mais.

## Passo 4 — Escreva as instruções

```markdown
# Ata de reunião

## Processo
1. Leia todas as anotações antes de escrever.
2. Identifique data, participantes e objetivo. Se faltar, escreva "não informado" — nunca invente.
3. Separe o que foi **decidido** do que foi apenas **discutido**.
4. Extraia cada tarefa com responsável e prazo.
5. Liste o que ficou em aberto.

## Formato de saída
(modelo exato aqui — veja o exemplo completo)
```

Escreva no **imperativo**, explique o **porquê** das regras importantes e mostre o **formato exato** do resultado.

## Passo 5 — Valide

```bash
python3 scripts/validar_skill.py ata-de-reuniao
```

O script confere se o frontmatter existe, se o `name` segue as regras e bate com a pasta, e se a descrição tem tamanho adequado.

## Passo 6 — Instale e teste

Veja o [capítulo 5](05-instalar-e-testar.md). Em resumo:
- **Claude.ai:** empacote com `bash scripts/empacotar_skill.sh ata-de-reuniao` e envie o `.zip`;
- **Claude Code:** copie a pasta para `~/.claude/skills/`.

## Passo 7 — Teste com prompts reais

Escreva 3 a 5 pedidos **do jeito que uma pessoa real escreveria**, incluindo casos difíceis:

```
1. "segue as notas da daily: joão vai ver o bug do login até sexta, maria falou que o deploy fica pra semana que vem"
2. "resume essa call pra mim" + transcrição longa
3. "faz uma ata" + notas sem data e sem participantes
4. "quais foram os encaminhamentos?" + notas
```

Para cada um, confira:
- [ ] A skill foi acionada?
- [ ] O formato saiu igual ao modelo?
- [ ] Algo foi inventado?

## Passo 8 — Itere

- **Skill não foi acionada?** → Melhore a descrição: adicione as palavras que a pessoa usou.
- **Foi acionada quando não devia?** → Deixe a descrição mais específica.
- **Resultado fora do padrão?** → Deixe a instrução mais clara ou adicione um exemplo.
- **O Claude fez a mesma conta/conversão várias vezes?** → Vire um script em `scripts/`.

Repita até ficar consistente. 🎉

---

⬅️ Anterior: [2. Anatomia](02-anatomia.md) · ➡️ Próximo: [4. Boas práticas](04-boas-praticas.md)
