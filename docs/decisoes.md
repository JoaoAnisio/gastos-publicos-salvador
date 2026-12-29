# Decisões

## Tomadas

**Usar sempre despesas liquidadas.** Empenhado, liquidado e pago são estágios diferentes da mesma despesa, e misturá-los distorce a comparação. O liquidado mostra o que foi de fato entregue ao município.

**Período de 2019 a 2024.** As 9 capitais têm dados em todos esses anos. Em cada uma, a soma das funções liquidadas bate com o total declarado (conferido em 29/12/2026).

**Baixar pela API do Siconfi.** São os dados de despesas por função declarados ao Tesouro, e o download pode ser repetido por qualquer pessoa com um script.

**Não usar a população que vem no arquivo do Siconfi.** Ela está defasada: a de 2020, por exemplo, é a estimativa do IBGE para 2019, e a de 2023 repete a de 2022.

## Em aberto

- [ ] **População no gasto por habitante.** As estimativas até 2021 são anteriores ao Censo 2022, que contou bem menos gente em algumas capitais. Em Salvador, o número cai de 2.900.319 (estimativa de 2021) para 2.417.678 (Censo 2022). Uma série histórica por habitante mostraria um salto que não é aumento de gasto. Sugestão: calcular o gasto por habitante só em 2024, com a estimativa de 2024, o que já responde à pergunta 2.
- [ ] **IPCA.** Confirmar 2024 como ano-base e o uso do índice de dezembro. A alternativa é a média do ano, já que o gasto acontece ao longo dos 12 meses.
