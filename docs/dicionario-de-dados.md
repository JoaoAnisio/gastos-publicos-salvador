# Dicionário de dados

Todos os arquivos de `dados/brutos` são gerados por `scripts/baixar_dados.py`. São CSV em UTF-8, separados por ponto e vírgula e com vírgula decimal. O script só troca o separador decimal e organiza as colunas. Os valores são os da fonte.

## `finbra_despesas_funcao_AAAA.csv`

Um arquivo por ano, de 2019 a 2024, com as 9 capitais do Nordeste. Fonte: API do Siconfi, DCA, Anexo I-E.

| Coluna | Tipo | Descrição |
| --- | --- | --- |
| `exercicio` | inteiro | Ano da despesa |
| `cod_ibge` | inteiro | Código do município no IBGE |
| `instituicao` | texto | Nome da prefeitura declarante |
| `uf` | texto | Sigla do estado |
| `populacao` | inteiro | População informada pelo Siconfi. **Não usar** (ver [decisões](decisoes.md)) |
| `anexo` | texto | Sempre `DCA-Anexo I-E` |
| `rotulo` | texto | Título do quadro na declaração |
| `coluna` | texto | Estágio da despesa: empenhada, liquidada, paga ou inscrita em restos a pagar |
| `cod_conta` | texto | Sempre `TotalDespesas`, sem uso na análise |
| `conta` | texto | Função, subfunção ou total |
| `valor` | decimal | Valor em reais, sem correção pela inflação |

### Cuidado antes de somar

A coluna `conta` mistura quatro níveis, e somar tudo conta o mesmo gasto mais de uma vez:

| Exemplo | O que é | Usar? |
| --- | --- | --- |
| `10 - Saúde` | Função | **Sim** |
| `10.301 - ...` | Subfunção, já incluída na função | Não |
| `FU10 - Demais Subfunções` | Resto das subfunções, já incluído na função | Não |
| `Despesas Exceto Intraorçamentárias` | Total das funções | Só para conferir |
| `Despesas Intraorçamentárias` | Operações entre órgãos do próprio município | Não |

## `ibge_populacao.csv`

| Coluna | Tipo | Descrição |
| --- | --- | --- |
| `ano` | inteiro | Ano de referência. Não existe 2023 |
| `cod_ibge` | inteiro | Código do município |
| `capital` | texto | Nome da capital |
| `populacao` | inteiro | Número de habitantes |
| `fonte` | texto | `Estimativa` (tabela SIDRA 6579) ou `Censo 2022` (tabela 4714) |

## `ibge_ipca_dezembro.csv`

| Coluna | Tipo | Descrição |
| --- | --- | --- |
| `ano` | inteiro | Ano |
| `indice_ipca` | decimal | Número-índice de dezembro (dez/1993 = 100), tabela SIDRA 1737 |

Fator de correção para preços de 2024: índice de 2024 ÷ índice do ano.

## Modelo (estrela)

| Tabela | Colunas |
| --- | --- |
| `fDespesas` | ano, código da capital, função, valor liquidado |
| `dCapitais` | código, nome, UF, região |
| `dFuncao` | função |
| `dAno` | ano, fator de correção do IPCA |
