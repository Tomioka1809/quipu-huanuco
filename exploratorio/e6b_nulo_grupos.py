"""E6b: sensibilidad de E6 con nulo de grupos (declarado después de ver E6; ver README)."""
import csv
import json
import zlib
from math import comb
from pathlib import Path

import numpy as np

from e6_alineamiento import TOP5, evaluar_grupos, preparar_ref
from quipu_huanuco.cargar import cargar_ficha, modelo_murra, modelo_rojas

RAIZ = Path(__file__).resolve().parents[1]
SAL = RAIZ / "exploratorio" / "e6b_resultados"
SAL.mkdir(parents=True, exist_ok=True)


def main():
    codigos = {}
    refs = {"rojas": preparar_ref(modelo_rojas(), codigos), "murra": preparar_ref(modelo_murra(), codigos)}
    filas = []
    for x in csv.DictReader(open(RAIZ / "resultados_v2" / "fichas.csv")):
        if x["evaluable"] != "True":
            continue
        f = cargar_ficha(x["quipu_id"], int(x["record_index"]))
        e = evaluar_grupos(f, refs, codigos, 1000, [20261128, 66, zlib.crc32(f.ficha_id.encode())])
        filas.append(dict(ficha=f.ficha_id, procedencia=x["procedencia"], p_rojas=e["rojas"][1],
                          p_murra=e["murra"][1], pasa_v2=x["pasa_alguna"] == "True"))
    filas.sort(key=lambda f: f["p_rojas"])
    N = len(filas)
    binom = lambda k: sum(comb(N, i) * 0.05 ** i * 0.95 ** (N - i) for i in range(k, N + 1))
    k_r = sum(f["p_rojas"] <= 0.05 for f in filas)
    k_m = sum(f["p_murra"] <= 0.05 for f in filas)
    e4b = {r["ficha"] for r in csv.DictReader(open(RAIZ / "exploratorio" / "e4b_resultados" / "lista.csv"))}
    K = sum(f["ficha"] in e4b for f in filas)
    k = sum(f["ficha"] in e4b for f in filas[:30])
    hip = sum(comb(K, i) * comb(N - K, 30 - i) for i in range(k, min(K, 30) + 1)) / comb(N, 30)
    pos = {f["ficha"]: i + 1 for i, f in enumerate(filas)}
    res = dict(fichas=N,
               exceso=dict(rojas=dict(p_le_005=k_r, esperado=round(0.05 * N, 1), p=round(binom(k_r), 4)),
                           murra=dict(p_le_005=k_m, esperado=round(0.05 * N, 1), p=round(binom(k_m), 4))),
               top30_e4b=dict(k=k, K=K, esperado=round(30 * K / N, 2), p=round(hip, 4)),
               puestos_embudo={t: pos[t] for t in TOP5}, top10=filas[:10])
    with open(SAL / "ranking.csv", "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(filas[0]))
        w.writeheader()
        w.writerows(filas)
    (SAL / "resumen.json").write_text(json.dumps(res, indent=2, ensure_ascii=False))
    print(json.dumps(res, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
