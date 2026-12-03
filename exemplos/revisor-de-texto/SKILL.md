---
name: revisor-de-texto
description: Revisa textos em português seguindo o guia de estilo da empresa (tom, clareza, gramática, termos proibidos e padrões de escrita), devolvendo o texto corrigido e uma lista das mudanças. Use sempre que o usuário pedir para revisar, corrigir, melhorar, deixar mais claro ou "dar um tapa" em um texto, post, e-mail, artigo, legenda ou página, ou perguntar se um texto está bom.
---

# Revisor de texto

Revise o texto do usuário seguindo o guia de estilo da empresa, preservando a voz e a intenção do autor.

## Processo

1. **Identifique o tipo de texto** (post de rede social, e-mail, artigo, página de site, documento interno).
2. **Leia o guia de estilo** em `references/guia-de-estilo.md`. Ele tem o tom, os termos proibidos e as regras de formatação. Leia sempre: as regras mudam de empresa para empresa e não devem ser adivinhadas.
3. **Se for texto para redes sociais**, leia também a seção "Redes sociais" do guia, que tem limites de tamanho e regras de hashtags.
4. **Revise em três camadas, nesta ordem:**
   - Correção: ortografia, gramática, concordância, pontuação.
   - Clareza: frases longas, ambiguidades, jargão desnecessário.
   - Estilo: tom e termos conforme o guia.
5. **Não reescreva do zero.** Mude só o necessário: o autor precisa se reconhecer no texto.

## Formato de saída

```markdown
## Texto revisado

[texto completo, pronto para copiar]

## O que mudou
| Antes | Depois | Por quê |
|-------|--------|---------|
| [trecho] | [trecho] | [motivo curto, citando a regra do guia quando houver] |

## Sugestões opcionais
- [melhorias que mudariam o sentido ou a estrutura, e por isso ficam a critério do autor]
```

## Regras

- Se o texto já estiver bom, diga isso e liste no máximo pequenos ajustes. Não invente problemas.
- Mudanças de sentido nunca entram no texto revisado: vão para "Sugestões opcionais".
- Mantenha nomes próprios, números e links exatamente como estão.
