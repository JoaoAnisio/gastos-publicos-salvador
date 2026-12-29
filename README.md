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
| Despesas por função das capitais | [FINBRA/Siconfi](https://siconfi.tesouro.gov.br/siconfi/index.jsf), Contas Anuais, Anexo I-E |
| População das capitais | IBGE, Censo 2022 e estimativas anuais |
| Inflação | IPCA anual, IBGE |

A descrição das colunas está no [dicionário de dados](docs/dicionario-de-dados.md).

## Método

1. Download dos arquivos do Siconfi para `dados/brutos`, sem edição manual.
2. Limpeza no Power Query: tipos, nulos e padronização dos nomes de funções e capitais.
3. Modelo estrela, com `fDespesas` ligada a `dCapitais`, `dFuncao` e `dAno`.
4. Medidas em DAX: total, % do total, gasto por habitante, ranking e variação real.

O valor usado em toda a análise é o de **despesas liquidadas**. Os motivos estão em [decisões](docs/decisoes.md).

## Achados

_Em construção._

## Limitações

- Os dados do FINBRA são declarados pelos próprios municípios.

## Estrutura

```
dados/brutos/     arquivos como vieram da fonte
dados/tratados/   tabelas de apoio (população, IPCA)
docs/             dicionário de dados e decisões
powerbi/          arquivo do painel
imagens/          prints do painel
```

## Autor

João Anísio · [GitHub](https://github.com/JoaoAnisio)
