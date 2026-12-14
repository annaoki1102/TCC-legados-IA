"""Comparação dos testes adicionais com a segunda conversão (conversao_v2/regras.py).

O código da conversão é importado sem ser modificado. Os dados e os valores
esperados desta pasta foram criados depois da conversão.

Critério de equivalência (o mesmo de compara_v2.py para o texto):
- regra 01: o número obtido deve ser igual ao esperado; no ano 2027 o esperado
  é que o ano NÃO apareça na lista;
- regras 02, 03 e 04: o texto devolvido pelo código deve ser IGUAL, caractere
  por caractere, ao texto mostrado pelo aplicativo. Nada é normalizado.
  Quando o aplicativo mostrou texto vazio ("(vazio)" no CSV) ou só "R$", o
  texto do código é comparado do mesmo jeito, sem tratar "0,00", None ou "-"
  como equivalentes. A diferença aparece lado a lado.
"""
import csv
import os
from pathlib import Path
import sys
from collections import defaultdict

sys.dont_write_bytecode = True  # não cria __pycache__ dentro de conversao_v2

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "conversao_v2"))
import regras as R  # noqa: E402  (código da conversão, sem alterações)

PASTA_DADOS = Path(AQUI) / "dados"
print("regras importado de: ../conversao_v2/regras.py")
print("pasta de dados: dados/")

ev = R.carregar_eventos(PASTA_DADOS)
cu = R.carregar_custos(PASTA_DADOS)
di = R.carregar_diarias(PASTA_DADOS)
print("eventos", len(ev), "custos", len(cu), "diarias", len(di))

COL = {"Total": "QTD_EVENTOS", "Em Aberto": "EM_ABERTO", "Em Análise": "EM_ANALISE",
       "Não Aprovado": "NAO_APROVADO", "Aprovado": "APROVADO", "Cancelado": "CANCELADO",
       "Aprovado para ajustes": "APROVADO_AJUSTE"}
VAZIO = "(vazio)"

r1 = R.resumo_eventos_por_ano(ev)
print("anos que aparecem na regra 01:", [l["ANO"] for l in r1])


def obter(regra, chave):
    """Devolve (texto_obtido, valor_numerico_ou_None)."""
    if regra == "01":
        ano = int(chave.split()[1])
        linhas = [x for x in r1 if x["ANO"] == ano]
        if chave.endswith("aparece na lista"):
            return ("sim" if linhas else "não"), None
        st = chave.split(" - ", 1)[1]
        if not linhas:
            return "ausente", None
        return str(linhas[0][COL[st]]), None
    n = int(chave.split()[1])
    if regra == "02":
        c = [x for x in cu if x["ID"] == n][0]
        return R.texto_linha_custo(c, di), R.valor_linha_custo(c, di)
    if regra == "03":
        return R.texto_total_previsto(n, ev, cu, di), R.total_previsto(n, ev, cu, di)
    return R.texto_total_realizado(n, ev, cu), R.total_realizado(n, ev, cu)


cont = defaultdict(lambda: [0, 0])
divergencias = []
print("\nVALOR POR VALOR (caso | regra | chave | esperado (aplicativo) | obtido (código) | resultado)")
with open(os.path.join(AQUI, "resultados_esperados_adicionais.csv"), encoding="utf-8", newline="") as f:
    for l in csv.DictReader(f):
        caso, r, chave, esp = l["caso"], l["regra"], l["chave"], l["valor_mostrado_pelo_aplicativo"]
        try:
            obt, num = obter(r, chave)
            if obt is None:
                obt_txt = "None"
            else:
                obt_txt = obt
        except Exception as e:  # erro do código também é resultado
            obt, num, obt_txt = None, None, f"ERRO {type(e).__name__}: {e}"
        esp_cmp = "" if esp == VAZIO else esp
        ok = (obt == esp_cmp) if obt is not None else False
        cont[r][0 if ok else 1] += 1
        extra = "" if num is None else f" [valor numérico do código: {num}]"
        print(f"  {caso.split(' (')[0]} | {r} | {chave} | esperado={esp!r} | obtido={obt_txt!r} | "
              f"{'COINCIDIU' if ok else 'DIVERGIU'}{extra}")
        if not ok:
            divergencias.append((caso.split(' (')[0], r, chave, esp, obt_txt))

print("\nPOR REGRA (valor): regra -> batem / não batem")
for r in sorted(cont):
    print(" ", r, "->", cont[r][0], "/", cont[r][1])
print("total:", sum(x[0] for x in cont.values()), "/", sum(x[1] for x in cont.values()))

print("\nVALORES QUE NÃO BATEM:")
if divergencias:
    for d in divergencias:
        print(" ", d)
else:
    print("  nenhum")
