# Para onde vai o dinheiro de Salvador?

Análise das despesas da Prefeitura de Salvador por área, de 2019 a 2024, e comparação com as outras capitais do Nordeste. Painel feito em Power BI com dados públicos do Tesouro Nacional.

> **Status:** em construção. Os achados e o link do painel entram aqui quando a análise terminar.

## Problema

O painel foi pensado para alguém da Fazenda municipal que precisa preparar um resumo para o prefeito. Ele responde a três perguntas:

1. **Para onde vai o dinheiro de Salvador?** Fatia de cada área no gasto total e como ela mudou de 2019 a 2024.
2. **Salvador gasta mais ou menos que as outras capitais do Nordeste?** Gasto por habitante em saúde, educação e urbanismo, com o ranking entre as 9 capitais.
3. **Qual área mais cresceu de verdade?** Crescimento entre 2019 e 2024, corrigido pelo IPCA.

## Dados

| Dado | Fonte |
| --- | --- |
| Despesas por função das capitais | [Siconfi](https://siconfi.tesouro.gov.br/siconfi/index.jsf), Tesouro Nacional, Contas Anuais, Anexo I-E |
| População das capitais | IBGE, Censo 2022 e estimativas anuais |
| Inflação | IPCA, número-índice de dezembro, IBGE |

A descrição das colunas está no [dicionário de dados](docs/dicionario-de-dados.md).

## Método

1. Download pelas APIs públicas do Tesouro e do IBGE, com `python3 scripts/baixar_dados.py`.
2. Limpeza no Power Query: tipos, nulos e padronização dos nomes de funções e capitais.
3. Modelo estrela, com `fDespesas` ligada a `dCapitais`, `dFuncao` e `dAno`.
4. Medidas em DAX: total, % do total, gasto por habitante, ranking e variação real.

O valor usado em toda a análise é o de **despesas liquidadas**. Os motivos estão em [decisões](docs/decisoes.md).

## Achados

_Em construção._

## Limitações

- As despesas são declaradas ao Tesouro pelos próprios municípios.
- As estimativas de população até 2021 são anteriores ao Censo 2022 e não são comparáveis com as posteriores.

## Estrutura

```
scripts/          download dos dados
dados/brutos/     arquivos baixados das fontes
dados/tratados/   tabelas de apoio (população, IPCA)
docs/             dicionário de dados e decisões
powerbi/          arquivo do painel
imagens/          prints do painel
```

## Autor

João Anísio · [GitHub](https://github.com/JoaoAnisio)
