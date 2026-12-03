---
name: relatorio-de-vendas
description: Gera o relatório mensal de vendas a partir de um CSV ou planilha exportada do CRM, com totais, ticket médio, ranking de vendedores, vendas por produto e comparação com o mês anterior. Use sempre que o usuário enviar dados de vendas, pedir relatório mensal, fechamento do mês, desempenho do time comercial, ranking de vendedores ou análise de faturamento.
---

# Relatório de vendas

Produza o relatório mensal de vendas no padrão da empresa. Os números vêm de um script, para que sejam sempre exatos e iguais entre um mês e outro.

## Processo

1. **Confira o arquivo.** O CSV precisa das colunas `data`, `vendedor`, `produto` e `valor`. Se os nomes forem diferentes (ex.: "Data da venda", "Responsável"), renomeie para esses nomes antes de seguir. Um exemplo de arquivo válido está em `assets/exemplo-vendas.csv`.
2. **Calcule os números com o script:**
   ```bash
   python3 scripts/resumir_vendas.py <arquivo.csv>
   ```
   O script imprime um JSON com totais, ticket médio, ranking de vendedores, vendas por produto e a variação em relação ao mês anterior (quando o arquivo tiver mais de um mês). **Use os números do script; não recalcule à mão**, porque cálculos feitos pelo modelo podem divergir.
3. **Escreva a análise** no formato abaixo, interpretando os números (o que subiu, o que caiu, o que chama atenção).
4. Se o usuário pedir arquivo (planilha, PDF, documento), gere o arquivo com o mesmo conteúdo.

## Formato de saída

```markdown
# Relatório de vendas — [mês/ano]

## Resumo
- **Faturamento:** R$ [total] ([+/-X%] vs. mês anterior)
- **Vendas:** [quantidade]
- **Ticket médio:** R$ [valor]

## Ranking de vendedores
| # | Vendedor | Vendas | Faturamento |
|---|----------|--------|-------------|

## Vendas por produto
| Produto | Vendas | Faturamento | % do total |
|---------|--------|-------------|------------|

## Destaques
- [2 a 4 observações objetivas baseadas nos números]

## Recomendações
- [1 a 3 ações práticas]
```

## Regras

- Valores em reais no formato `R$ 1.299,90`.
- Se houver só um mês nos dados, omita a comparação e diga que não há mês anterior para comparar.
- Se o script retornar erro, mostre a mensagem ao usuário e explique qual coluna ou dado está faltando.
- Destaques e recomendações devem citar números reais do relatório, nunca suposições.
