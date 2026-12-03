# 1. O que é uma skill

Uma **skill** é um pacote de conhecimento que o Claude carrega **sob demanda**. Pense nela como um manual de procedimento que fica na estante: o Claude sabe que o manual existe (pelo título e pela descrição), e só abre quando a tarefa precisa dele.

Na prática, uma skill é uma **pasta** com:

- um arquivo obrigatório, o `SKILL.md`, com instruções em Markdown;
- opcionalmente, **scripts** (Python, Bash…), **referências** (documentos de apoio) e **assets** (modelos, logos, planilhas-base).

## Por que isso é útil

Sem skill, toda vez que você quer um resultado no seu padrão, precisa explicar tudo de novo no chat. Com uma skill:

| Sem skill | Com skill |
|-----------|-----------|
| Você cola o mesmo prompt longo toda vez | O Claude carrega as instruções sozinho |
| O resultado varia de uma conversa para outra | O processo é sempre o mesmo |
| Conhecimento fica na sua cabeça | Conhecimento fica num arquivo versionado e compartilhável |
| Tarefas repetitivas são refeitas "na mão" pelo modelo | Scripts fazem a parte mecânica de forma determinística |

## Quando criar uma skill

Crie uma skill quando a tarefa for:

- **Repetitiva** — você faz (ou pede) a mesma coisa várias vezes por semana;
- **Com padrão definido** — existe um jeito certo: um formato, um checklist, uma ordem de passos;
- **Específica do seu contexto** — regras da sua empresa, do seu cliente, da sua área;
- **Mecânica em parte** — algum trecho pode ser feito por um script (converter, calcular, validar).

**Exemplos bons:** gerar a ata de reunião no padrão da empresa; revisar textos seguindo o guia de estilo; montar o relatório mensal de vendas a partir de um CSV; escrever propostas comerciais com a estrutura da agência.

**Quando NÃO vale a pena:** uma pergunta pontual; algo que o Claude já faz bem sem instruções; uma preferência pessoal simples (para isso, use as preferências/memória do Claude).

## Skill × prompt × projeto

| | Prompt no chat | Projeto (instruções do projeto) | Skill |
|---|---|---|---|
| Onde vale | Só naquela conversa | Nas conversas daquele projeto | Em qualquer conversa onde ela for relevante |
| Quando é carregado | Sempre (você digitou) | Sempre, dentro do projeto | Só quando a tarefa combina com a descrição |
| Pode ter scripts e arquivos | ❌ | Arquivos de conhecimento, sem execução | ✅ scripts, modelos, referências |
| Compartilhável | Copiando e colando | Dentro da equipe | Como pasta/zip, no GitHub, na organização |

## Como o Claude decide usar uma skill

O Claude vê, o tempo todo, apenas o **nome** e a **descrição** de cada skill instalada. Quando o seu pedido combina com uma descrição, ele abre o `SKILL.md` completo e segue as instruções. Por isso a **descrição é a parte mais importante** da skill — falamos disso no [capítulo 4](04-boas-praticas.md).

---

➡️ Próximo: [2. Anatomia de uma skill](02-anatomia.md)
