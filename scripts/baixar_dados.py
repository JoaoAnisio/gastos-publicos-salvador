"""Baixa os dados brutos do projeto e salva em dados/brutos.

Fontes (APIs públicas):
  - Siconfi/Tesouro Nacional: DCA, Anexo I-E (despesas por função)
  - IBGE/SIDRA: população (tabelas 6579 e 4714) e IPCA (tabela 1737)

Uso: python3 scripts/baixar_dados.py
Só usa a biblioteca padrão do Python.
"""

import csv
import json
import os
import re
import sys
import time
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import Request, urlopen

ANOS = range(2019, 2025)

CAPITAIS = {
    2800308: "Aracaju",
    2304400: "Fortaleza",
    2507507: "João Pessoa",
    2704302: "Maceió",
    2408102: "Natal",
    2611606: "Recife",
    2927408: "Salvador",
    2111300: "São Luís",
    2211001: "Teresina",
}

SICONFI = os.environ.get("SICONFI_URL", "https://apidatalake.tesouro.gov.br/ords/siconfi/tt/dca")
SIDRA = os.environ.get("SIDRA_URL", "https://apisidra.ibge.gov.br/values")
DESTINO = Path(__file__).resolve().parent.parent / "dados" / "brutos"

COLUNAS_FINBRA = [
    "exercicio", "cod_ibge", "instituicao", "uf", "populacao",
    "anexo", "rotulo", "coluna", "cod_conta", "conta", "valor",
]


def buscar(url, tentativas=4):
    """Faz a requisição e devolve o JSON, tentando de novo se a rede falhar."""
    for tentativa in range(1, tentativas + 1):
        try:
            with urlopen(Request(url, headers={"Accept": "application/json"}), timeout=90) as r:
                # parse_float=str preserva o número exatamente como veio da fonte
                return json.loads(r.read().decode("utf-8"), parse_float=str)
        except (HTTPError, URLError, TimeoutError, ConnectionError, json.JSONDecodeError) as erro:
            if tentativa == tentativas:
                sys.exit(f"\nFalha ao acessar {url}\n{erro}")
            time.sleep(2 * tentativa)


def decimal_br(valor):
    """Troca o ponto decimal por vírgula, para Excel e Power BI em português."""
    return str(valor).replace(".", ",")


def salvar(nome, colunas, linhas):
    with open(DESTINO / nome, "w", newline="", encoding="utf-8-sig") as f:
        escritor = csv.writer(f, delimiter=";")
        escritor.writerow(colunas)
        escritor.writerows(linhas)
    print(f"  {nome}: {len(linhas)} linhas")


def conferir(itens, ano, capital):
    """A soma das funções precisa bater com o total declarado (liquidado)."""
    liquidadas = [i for i in itens if i["coluna"] == "Despesas Liquidadas"]
    soma = sum(float(i["valor"]) for i in liquidadas if re.match(r"\d\d - ", i["conta"]))
    total = sum(float(i["valor"]) for i in liquidadas
                if i["conta"] == "Despesas Exceto Intraorçamentárias")
    if not total or abs(soma - total) > 1:
        print(f"  ATENÇÃO {capital} {ano}: funções somam {soma:.2f}, total declarado {total:.2f}")


def baixar_finbra():
    print("Despesas por função (Siconfi)")
    for ano in ANOS:
        linhas = []
        for codigo, capital in CAPITAIS.items():
            filtro = urlencode({"an_exercicio": ano, "no_anexo": "DCA-Anexo I-E", "id_ente": codigo})
            resposta = buscar(f"{SICONFI}?{filtro}")
            itens = resposta["items"]
            if not itens or resposta.get("hasMore"):
                sys.exit(f"{capital} {ano}: resposta vazia ou incompleta da API")
            conferir(itens, ano, capital)
            for item in itens:
                item["valor"] = decimal_br(item["valor"])
                linhas.append([item[c] for c in COLUNAS_FINBRA])
        salvar(f"finbra_despesas_funcao_{ano}.csv", COLUNAS_FINBRA, linhas)


def baixar_populacao():
    print("População (IBGE)")
    codigos = ",".join(map(str, CAPITAIS))
    consultas = [
        ("Estimativa", f"{SIDRA}/t/6579/n6/{codigos}/v/9324/p/all?formato=json"),
        ("Censo 2022", f"{SIDRA}/t/4714/n6/{codigos}/v/93/p/2022?formato=json"),
    ]
    linhas = []
    for fonte, url in consultas:
        for r in buscar(url)[1:]:  # a primeira linha é o cabeçalho
            if int(r["D3C"]) in ANOS and r["V"].isdigit():
                linhas.append([r["D3C"], r["D1C"], CAPITAIS[int(r["D1C"])], r["V"], fonte])
    linhas.sort()
    salvar("ibge_populacao.csv", ["ano", "cod_ibge", "capital", "populacao", "fonte"], linhas)


def baixar_ipca():
    print("IPCA, número-índice de dezembro (IBGE)")
    meses = ",".join(f"{ano}12" for ano in ANOS)
    dados = buscar(f"{SIDRA}/t/1737/n1/all/v/2266/p/{meses}?formato=json")[1:]
    linhas = [[r["D3C"][:4], decimal_br(r["V"].rstrip("0").rstrip("."))] for r in dados]
    salvar("ibge_ipca_dezembro.csv", ["ano", "indice_ipca"], linhas)


if __name__ == "__main__":
    DESTINO.mkdir(parents=True, exist_ok=True)
    baixar_finbra()
    baixar_populacao()
    baixar_ipca()
    print(f"\nPronto. Arquivos em {DESTINO}")
