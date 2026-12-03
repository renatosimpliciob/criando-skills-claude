#!/usr/bin/env python3
"""Resume um CSV de vendas e imprime os números do relatório em JSON.

Uso:
    python3 resumir_vendas.py vendas.csv

Colunas obrigatórias: data (AAAA-MM-DD ou DD/MM/AAAA), vendedor, produto, valor.
Usa apenas a biblioteca padrão do Python.
"""
import csv
import json
import sys
from collections import defaultdict
from datetime import datetime

COLUNAS = {"data", "vendedor", "produto", "valor"}


def ler_data(texto):
    for formato in ("%Y-%m-%d", "%d/%m/%Y"):
        try:
            return datetime.strptime(texto.strip(), formato)
        except ValueError:
            pass
    raise ValueError(f"data inválida: {texto!r} (use AAAA-MM-DD ou DD/MM/AAAA)")


def ler_valor(texto):
    t = texto.strip().replace("R$", "").replace(" ", "")
    if "," in t:  # formato brasileiro: 1.299,90
        t = t.replace(".", "").replace(",", ".")
    return float(t)


def resumir(linhas):
    total = sum(l["valor"] for l in linhas)
    qtd = len(linhas)
    vendedores = defaultdict(lambda: {"vendas": 0, "faturamento": 0.0})
    produtos = defaultdict(lambda: {"vendas": 0, "faturamento": 0.0})
    for l in linhas:
        for grupo, chave in ((vendedores, l["vendedor"]), (produtos, l["produto"])):
            grupo[chave]["vendas"] += 1
            grupo[chave]["faturamento"] += l["valor"]

    ranking = sorted(
        ({"vendedor": k, **v} for k, v in vendedores.items()),
        key=lambda x: x["faturamento"], reverse=True,
    )
    por_produto = sorted(
        ({"produto": k, **v, "percentual": round(100 * v["faturamento"] / total, 1) if total else 0}
         for k, v in produtos.items()),
        key=lambda x: x["faturamento"], reverse=True,
    )
    for item in ranking + por_produto:
        item["faturamento"] = round(item["faturamento"], 2)
    return {
        "faturamento": round(total, 2),
        "vendas": qtd,
        "ticket_medio": round(total / qtd, 2) if qtd else 0,
        "ranking_vendedores": ranking,
        "por_produto": por_produto,
    }


def main():
    if len(sys.argv) != 2:
        sys.exit("Uso: python3 resumir_vendas.py <arquivo.csv>")

    with open(sys.argv[1], newline="", encoding="utf-8-sig") as f:
        leitor = csv.DictReader(f)
        cabecalho = {c.strip().lower() for c in (leitor.fieldnames or [])}
        faltando = COLUNAS - cabecalho
        if faltando:
            sys.exit(f"Erro: faltam as colunas {sorted(faltando)}. Encontradas: {sorted(cabecalho)}")
        linhas = []
        for n, bruta in enumerate(leitor, start=2):
            l = {k.strip().lower(): (v or "") for k, v in bruta.items()}
            try:
                linhas.append({
                    "data": ler_data(l["data"]),
                    "vendedor": l["vendedor"].strip(),
                    "produto": l["produto"].strip(),
                    "valor": ler_valor(l["valor"]),
                })
            except ValueError as e:
                sys.exit(f"Erro na linha {n}: {e}")

    if not linhas:
        sys.exit("Erro: o arquivo não tem vendas.")

    por_mes = defaultdict(list)
    for l in linhas:
        por_mes[l["data"].strftime("%Y-%m")].append(l)
    meses = sorted(por_mes)
    atual = meses[-1]

    resultado = {"mes": atual, **resumir(por_mes[atual])}
    if len(meses) > 1:
        anterior = resumir(por_mes[meses[-2]])
        resultado["mes_anterior"] = {"mes": meses[-2], "faturamento": anterior["faturamento"]}
        if anterior["faturamento"]:
            var = 100 * (resultado["faturamento"] - anterior["faturamento"]) / anterior["faturamento"]
            resultado["variacao_percentual"] = round(var, 1)

    print(json.dumps(resultado, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
