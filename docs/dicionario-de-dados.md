# Dicionário de dados

## Arquivo bruto: FINBRA, Despesas por Função

Preencher ao abrir o primeiro CSV.

| Item | Valor |
| --- | --- |
| Data do download | |
| Anos baixados | |
| Separador e codificação | |
| Linhas de cabeçalho a pular | |

| Coluna | Tipo | Descrição | Observações |
| --- | --- | --- | --- |
| | | | |

### Conferir antes de somar

- [ ] A coluna de contas mistura funções, subfunções e totais? Se sim, manter só as funções, para não contar o mesmo gasto mais de uma vez.
- [ ] O arquivo traz vários estágios da despesa? Filtrar só "Despesas Liquidadas".
- [ ] As 9 capitais do Nordeste aparecem em todos os anos?

## Modelo (estrela)

| Tabela | Colunas |
| --- | --- |
| `fDespesas` | ano, código da capital, função, valor liquidado |
| `dCapitais` | código, nome, UF, região |
| `dFuncao` | função |
| `dAno` | ano, fator de correção do IPCA |

A população varia por capital **e** por ano. Onde ela fica no modelo está em aberto em [decisões](decisoes.md).
