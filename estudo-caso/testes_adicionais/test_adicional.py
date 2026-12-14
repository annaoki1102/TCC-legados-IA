"""Testes adicionais da segunda conversão (conversao_v2/regras.py), em pytest.

O código da conversão é importado sem ser modificado. Os dados estão em
dados/ (pasta desta pasta) e os valores esperados são lidos de
resultados_esperados_adicionais.csv, sem serem escritos à mão aqui. Esses
valores foram lidos pela autora no aplicativo de teste do Power Apps,
rodando as fórmulas originais.

Critério (o mesmo de compara_adicional.py): texto exato, sem normalizar.
"(vazio)" no CSV significa que o aplicativo não mostrou nada; é comparado
com o texto vazio, e "R$ 0,00" não é tratado como equivalente.

Grupos: caso 1 (centavos, 2029), caso 2 (ano sem eventos aprovados, 2028),
caso 3 (ano só com eventos excluídos, 2027) e conferência (2025 e 2026).
Os cinco valores que divergem estão marcados com xfail(strict=True): o
teste é mantido, falha como esperado e continua visível na saída.
"""
import csv
import sys
from pathlib import Path

sys.dont_write_bytecode = True  # não cria __pycache__ dentro de conversao_v2

import pytest

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "conversao_v2"))
import regras as R  # noqa: E402  (código da conversão, sem alterações)

COL = {"Total": "QTD_EVENTOS", "Em Aberto": "EM_ABERTO", "Em Análise": "EM_ANALISE",
       "Não Aprovado": "NAO_APROVADO", "Aprovado": "APROVADO", "Cancelado": "CANCELADO",
       "Aprovado para ajustes": "APROVADO_AJUSTE"}
VAZIO = "(vazio)"

MOTIVO_CUSTO27 = (
    "custo 27 (3 pessoas x 333,335 = 1000,005): o aplicativo mostra R$ 1.000,00 "
    "e o código R$ 1.000,01 (diferença de arredondamento)"
)
MOTIVO_VAZIO = (
    "ano sem registros: o aplicativo mostra vazio (regra 03) ou só \"R$\" "
    "(regra 04) e o código devolve \"R$ 0,00\" (ver DUVIDA-7, Apêndice E)"
)
# (caso, regra, chave) -> motivo
DIVERGENCIAS = {
    ("1", "02", "custo 27"): MOTIVO_CUSTO27,
    ("2", "03", "ano 2028"): MOTIVO_VAZIO,
    ("2", "04", "ano 2028"): MOTIVO_VAZIO,
    ("3", "03", "ano 2027"): MOTIVO_VAZIO,
    ("3", "04", "ano 2027"): MOTIVO_VAZIO,
}


def _ler_esperados():
    with open(AQUI / "resultados_esperados_adicionais.csv", encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def _casos(grupo):
    """Gera os parâmetros de um grupo (número do caso no CSV)."""
    for l in _ler_esperados():
        caso = l["caso"].split(" - ", 1)[0]
        if caso != grupo:
            continue
        r, chave, esp = l["regra"], l["chave"], l["valor_mostrado_pelo_aplicativo"]
        nome = "conferencia" if caso == "4" else "caso" + caso
        id_ = f"{nome}-regra{r}-" + chave.lower().replace(" - ", "-").replace(" ", "")
        marcas = []
        if (caso, r, chave) in DIVERGENCIAS:
            marcas.append(pytest.mark.xfail(strict=True, reason=DIVERGENCIAS[(caso, r, chave)]))
        yield pytest.param(r, chave, esp, marks=marcas, id=id_)


@pytest.fixture(scope="module")
def dados():
    pasta = AQUI / "dados"
    return {
        "ev": R.carregar_eventos(pasta),
        "cu": R.carregar_custos(pasta),
        "di": R.carregar_diarias(pasta),
    }


def obter(dados, regra, chave):
    """Texto devolvido pelo código (ou None, ou "sim"/"não"/"ausente" na regra 01)."""
    ev, cu, di = dados["ev"], dados["cu"], dados["di"]
    if regra == "01":
        ano = int(chave.split()[1])
        linhas = [x for x in R.resumo_eventos_por_ano(ev) if x["ANO"] == ano]
        if chave.endswith("aparece na lista"):
            return "sim" if linhas else "não"
        if not linhas:
            return "ausente"
        return str(linhas[0][COL[chave.split(" - ", 1)[1]]])
    n = int(chave.split()[1])
    if regra == "02":
        c = [x for x in cu if x["ID"] == n][0]
        return R.texto_linha_custo(c, di)
    if regra == "03":
        return R.texto_total_previsto(n, ev, cu, di)
    return R.texto_total_realizado(n, ev, cu)


def _confere(dados, regra, chave, esperado):
    esp = "" if esperado == VAZIO else esperado
    assert obter(dados, regra, chave) == esp


@pytest.mark.parametrize("regra,chave,esperado", list(_casos("1")))
def test_caso1_centavos_e_arredondamento_2029(dados, regra, chave, esperado):
    _confere(dados, regra, chave, esperado)


@pytest.mark.parametrize("regra,chave,esperado", list(_casos("2")))
def test_caso2_ano_sem_eventos_aprovados_2028(dados, regra, chave, esperado):
    _confere(dados, regra, chave, esperado)


@pytest.mark.parametrize("regra,chave,esperado", list(_casos("3")))
def test_caso3_ano_so_com_eventos_excluidos_2027(dados, regra, chave, esperado):
    _confere(dados, regra, chave, esperado)


@pytest.mark.parametrize("regra,chave,esperado", list(_casos("4")))
def test_conferencia_dados_originais_2025_2026(dados, regra, chave, esperado):
    _confere(dados, regra, chave, esperado)
