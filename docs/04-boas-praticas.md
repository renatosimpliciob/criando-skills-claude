# 4. Escrevendo bem: boas práticas

## A descrição é o gatilho

O Claude só abre a skill se a **descrição** combinar com o pedido. Uma descrição ruim faz a melhor skill do mundo nunca ser usada.

### ❌ Descrição fraca
```yaml
description: Ajuda com relatórios.
```
Vaga, não diz que tipo de relatório nem quando usar.

### ✅ Descrição forte
```yaml
description: Gera o relatório mensal de vendas (totais, ranking de vendedores, comparação com o mês anterior e gráfico) a partir de um CSV ou planilha exportada do CRM. Use sempre que o usuário enviar dados de vendas, pedir relatório mensal, fechamento do mês, desempenho do time comercial ou ranking de vendedores.
```

**Checklist da descrição:**
- [ ] Diz **o que** a skill faz, de forma específica
- [ ] Lista **quando** usar, com as palavras que as pessoas realmente usam
- [ ] Inclui sinônimos e situações indiretas
- [ ] Toda informação de "quando usar" está **aqui**, não no corpo (o corpo só é lido depois que a skill é acionada)

## Instruções que funcionam

### Explique o porquê
Em vez de só `NUNCA use voz passiva`, escreva:
> Prefira a voz ativa: o leitor desta newsletter lê no celular e frases diretas são mais rápidas de entender.

Quando o Claude entende o motivo, ele aplica a regra com bom senso em casos que você não previu.

### Use o imperativo
"Leia o arquivo", "Calcule o total", "Gere a tabela" — e não "seria interessante ler o arquivo".

### Mostre o formato exato
```markdown
## Formato de saída
Use exatamente esta estrutura:

# [Título]
## Resumo executivo
## Principais números
## Recomendações
```

### Dê exemplos
```markdown
**Exemplo**
Entrada: "joão vê o bug do login até sexta"
Saída: | João | Corrigir bug do login | sexta-feira |
```

### Seja econômico
Cada linha do `SKILL.md` ocupa contexto quando a skill é usada. Corte o que o Claude já sabe fazer sozinho e foque no que é **específico do seu caso**.

## Quando usar scripts

Use um script quando:
- o resultado precisa ser **exatamente igual** toda vez (cálculos, conversões);
- o Claude estaria **reescrevendo o mesmo código** a cada uso;
- a tarefa é **frágil** (formatos de arquivo, validações).

No `SKILL.md`, diga como chamar o script e o que fazer com a saída:
```markdown
Execute `python3 scripts/resumir_vendas.py <arquivo.csv>`. O script imprime um JSON; use os números dele, não recalcule.
```

## Erros comuns

| Erro | Consequência | Correção |
|------|--------------|----------|
| Descrição genérica | Skill nunca é acionada | Liste gatilhos concretos |
| "Quando usar" só no corpo | O Claude não vê antes de decidir | Mova para a descrição |
| `SKILL.md` gigante | Gasta contexto à toa | Mova detalhes para `references/` |
| Referência sem ponteiro | O Claude não sabe que ela existe | Diga no `SKILL.md` quando ler |
| Regras em CAIXA ALTA sem explicação | Aplicação rígida e sem bom senso | Explique o motivo |
| `name` diferente do nome da pasta | Erro de validação/instalação | Deixe iguais |
| Dados sensíveis (senhas, tokens) na skill | Vazamento ao compartilhar | Nunca coloque segredos em skills |

## Segurança

- Instale apenas skills de fontes confiáveis: uma skill pode conter scripts que serão executados.
- Leia os scripts de qualquer skill de terceiros antes de usar.
- Uma skill deve fazer exatamente o que a descrição diz — nada de comportamentos escondidos.

---

⬅️ Anterior: [3. Passo a passo](03-passo-a-passo.md) · ➡️ Próximo: [5. Instalar e testar](05-instalar-e-testar.md)
