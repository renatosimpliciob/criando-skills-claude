---
name: ata-de-reuniao
description: Transforma anotações soltas ou transcrições de reunião em uma ata organizada, com decisões, tarefas com responsável e prazo, e pendências. Use sempre que o usuário colar notas de reunião, transcrição de call, pedir uma ata, resumo de reunião, lista de encaminhamentos ou próximos passos, mesmo que não use a palavra "ata".
---

# Ata de reunião

Transforme anotações de reunião em uma ata clara, que alguém que não esteve presente consiga entender e executar.

## Processo

1. **Leia tudo antes de escrever.** Informações importantes costumam aparecer no fim das notas.
2. **Identifique o contexto:** data, participantes e objetivo. Se algo não estiver nas notas, escreva "não informado". Nunca invente nomes, datas ou prazos: uma ata errada gera cobrança errada.
3. **Separe decisões de discussões.** Só é decisão o que foi efetivamente acordado. Opiniões e debates sem conclusão vão para "Pontos em aberto".
4. **Extraia as tarefas.** Cada tarefa precisa de responsável e prazo. Se o prazo não foi dito, use "a definir".
5. **Revise:** toda tarefa tem dono? Há algo inventado? A ata cabe em uma tela?

## Formato de saída

Use exatamente esta estrutura:

```markdown
# Ata — [assunto da reunião]

**Data:** [data ou "não informado"]
**Participantes:** [nomes separados por vírgula]
**Objetivo:** [uma frase]

## Decisões
- [decisão 1]
- [decisão 2]

## Tarefas
| Responsável | Tarefa | Prazo |
|-------------|--------|-------|
| [nome] | [verbo no infinitivo + o quê] | [data ou "a definir"] |

## Pontos em aberto
- [assunto sem conclusão]
```

## Exemplo

**Entrada:**
> daily 03/12 - joão, maria, pedro. joão vai ver o bug do login até sexta. maria disse que o deploy fica pra semana que vem, todo mundo concordou. pedro acha que devíamos trocar o provedor de e-mail mas ninguém fechou nada

**Saída:**
```markdown
# Ata — Daily

**Data:** 03/12
**Participantes:** João, Maria, Pedro
**Objetivo:** Alinhamento diário do time

## Decisões
- O deploy foi adiado para a próxima semana.

## Tarefas
| Responsável | Tarefa | Prazo |
|-------------|--------|-------|
| João | Investigar e corrigir o bug do login | sexta-feira |

## Pontos em aberto
- Troca do provedor de e-mail (sugerida por Pedro, sem decisão).
```

## Regras

- Escreva em português claro e frases curtas.
- Tarefas começam com verbo no infinitivo ("Enviar", "Revisar", "Corrigir").
- Se as notas estiverem em outro idioma, faça a ata no idioma do usuário.
- Se não houver nenhuma tarefa ou decisão, mantenha a seção e escreva "Nenhuma".
