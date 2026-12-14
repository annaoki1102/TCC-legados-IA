# Testes adicionais da segunda conversão

Esta pasta traz três testes adicionais, independentes da segunda conversão (`../conversao_v2/regras.py`). Os dados novos e os valores esperados foram criados **depois** da conversão, no aplicativo de teste do Power Apps, rodando as fórmulas originais (`../formulas/`). O agente da conversão não os viu.

**O código da conversão não foi alterado.** O script apenas o importa. Nenhum arquivo existente de `estudo-caso/` foi modificado. Quando há divergência, ela fica registrada como está.

## Os três casos

1. **Centavos e arredondamento (ano 2029).** O evento 14 (Aprovado) tem o custo 26 (complementar, 10,005) e o custo 27 (passagem, 3 pessoas × 333,335 = 1000,005).
2. **Ano sem eventos aprovados (ano 2028).** Os eventos 12 (Em Aberto) e 13 (Em Análise) não são aprovados.
3. **Ano só com eventos excluídos (ano 2027).** O único evento do ano (11, Aprovado) está excluído (`*`).

Também foram conferidos os anos 2026 e 2025 (regra 01) e o total de 2026 (regras 03 e 04), que não devem mudar (caso 4 no CSV).

## Arquivos

- `dados/` – dados completos (originais mais os novos: eventos 11 a 14 e custos 24 a 27). Decimais com ponto, lidos como texto exato.
- `power_apps_onstart_adicional.txt` – linhas acrescentadas ao `App.OnStart` do aplicativo de teste, com decimais em vírgula.
- `resultados_esperados_adicionais.csv` – o que o aplicativo mostrou, um valor por linha. `(vazio)` indica que nada foi escrito.
- `compara_adicional.py` – compara o código com esses valores.
- `saida_adicional.txt` – saída real da execução.

## Como rodar

A partir de `estudo-caso/testes_adicionais`:

```
python -B compara_adicional.py
```

## Critério de comparação

- Regra 01: o número obtido deve ser igual ao esperado. No ano 2027, o esperado é que o ano não apareça na lista.
- Regras 02, 03 e 04: o texto do código deve ser igual, caractere por caractere, ao texto do aplicativo (mesmo critério de `../comparacao_v2/compara_v2.py`). Nada é normalizado. Se o aplicativo não mostrou nada, ou só `R$`, o texto do código é comparado do mesmo jeito. Assim, `R$ 0,00` não é tratado como equivalente.

## Testes em pytest

`test_adicional.py` repete a mesma comparação como testes em pytest. Ele importa `../conversao_v2/regras.py` sem modificá-lo, usa os dados de `dados/` e lê os valores esperados de `resultados_esperados_adicionais.csv`, sem escrevê-los à mão. O critério é o mesmo: texto exato, sem normalizar. Os testes estão em quatro grupos: caso 1, caso 2, caso 3 e conferência (2025 e 2026).

Para rodar, a partir de `estudo-caso/testes_adicionais` (precisa do pytest instalado):

```
python -B -m pytest -q -p no:cacheprovider -rx test_adicional.py
```

Os cinco valores que divergem estão marcados com `xfail(strict=True)`. Um teste `xfail` é um teste que se sabe que não passa. Ele é mantido, com o motivo escrito, para que a divergência continue visível. Com `strict=True`, se um deles passasse, a execução seria marcada como falha, o que chamaria a atenção para a mudança. Os motivos são:

- custo 27 (ano 2029): o aplicativo mostra `R$ 1.000,00` e o código, `R$ 1.000,01` (arredondamento);
- regras 03 e 04 nos anos 2027 e 2028: o aplicativo mostra vazio (regra 03) ou só `R$` (regra 04), e o código devolve `R$ 0,00` (DUVIDA-7).

`saida_pytest_adicional.txt` guarda a saída real da execução: 36 testes passaram e 5 foram registrados como `xfail`.