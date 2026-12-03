---
name: nome-da-skill
description: [O QUE a skill faz, de forma específica]. Use sempre que o usuário [situação 1], [situação 2] ou mencionar [palavras-chave], mesmo que não peça explicitamente por [nome da tarefa].
---

<!--
  COMO USAR ESTE MODELO
  1. Renomeie a pasta para o mesmo valor de `name` (minúsculas, números e hífens).
  2. Preencha a descrição: ela é o que faz o Claude escolher esta skill.
  3. Substitua as seções abaixo. Apague o que não usar (inclusive este comentário).
  4. Valide: python3 scripts/validar_skill.py <pasta>
-->

# Nome da Skill

Uma ou duas frases explicando o objetivo e para quem é o resultado.

## Processo

1. **Entenda a entrada.** O que conferir antes de começar.
2. **Faça a etapa principal.** Explique o porquê se a regra não for óbvia.
3. **Revise.** O que checar antes de entregar.

## Formato de saída

Use exatamente esta estrutura:

```
# [Título]

## Seção 1
...

## Seção 2
...
```

## Exemplos

**Entrada:**
> exemplo de pedido real

**Saída:**
> exemplo do resultado esperado

## Regras

- Regra importante — e o motivo dela.
- O que fazer quando faltar informação (ex.: escrever "não informado", nunca inventar).

## Arquivos de apoio (opcional)

- Para [caso específico], leia `references/arquivo.md`.
- Para [tarefa mecânica], execute `python3 scripts/script.py <entrada>` e use a saída dele.
- O modelo final está em `assets/modelo.ext`.
