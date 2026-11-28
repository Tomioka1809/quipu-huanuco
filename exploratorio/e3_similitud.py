"""E3: segunda opinión por similitud de rasgos globales (exploratorio, posterior a la v2).

Hipótesis: si la firma v2 capta el "género" del modelo, los quipus más parecidos a QU1001 en rasgos
globales (independientes de la firma) deberían estar sobrerrepresentados entre los que pasan la v2.
Qué la refutaría: que el solapamiento entre los 30 más similares y los que pasan la v2 no supere lo esperado
por azar (prueba hipergeométrica).

Rasgos (nivel 1, cuerdas con valor), estandarizados (z) sobre el corpus evaluable:
  1 log10(mediana de valores)          2 fracción de valores múltiplos de 10
  3 fracción de valores repetidos       4 coeficiente de variación del tamaño de grupo
  5 log(número de grupos)               6 fracción de cuerdas sin valor
  7 fracción de grupos (≥2 cuerdas) cuyo primer valor es el máximo del grupo
Distancia euclídea a QU1001-Rojas. Los rasgos se eligieron sin mirar qué fichas resultan cercanas.
"""
import csv
import json
from math import comb
from pathlib import Path

import numpy as np

from quipu_huanuco.cargar import cargar_ficha, modelo_rojas

RAIZ = Path(__file__).resolve().parents[1]
SALIDA = RAIZ / "exploratorio" / "e3_resultados"


def rasgos(f):
    v = f.values[np.isfinite(f.values)]
    if len(v) < 3:
        return None
    _, cnt = np.unique(v, return_counts=True)
    sizes = np.array(f.group_sizes, float)
    ini = np.concatenate([[0], np.cumsum(f.group_sizes)])
    prim = []
    for g in range(len(sizes)):
        gv = f.values[ini[g]:ini[g + 1]]
        if len(gv) >= 2 and np.isfinite(gv).all():
            prim.append(gv[0] == gv.max())
    return np.array([np.log10(np.median(v) + 1), np.mean(v % 10 == 0), cnt[cnt > 1].sum() / len(v),
                     sizes.std() / sizes.mean(), np.log(len(sizes)), 1 - len(v) / f.n,
                     np.mean(prim) if prim else 0.0])


def hiper_sf(k, N, K, n):
    return sum(comb(K, i) * comb(N - K, n - i) for i in range(k, min(K, n) + 1)) / comb(N, n)


def main():
    SALIDA.mkdir(parents=True, exist_ok=True)
    filas = [x for x in csv.DictReader(open(RAIZ / "resultados_v2" / "fichas.csv")) if x["evaluable"] == "True"]
    ids, R = [], []
    for x in filas:
        r = rasgos(cargar_ficha(x["quipu_id"], int(x["record_index"])))
        if r is not None:
            ids.append(x)
            R.append(r)
    R = np.array(R)
    mu, sd = R.mean(0), R.std(0) + 1e-9
    ref = (rasgos(modelo_rojas()) - mu) / sd
    dist = np.linalg.norm((R - mu) / sd - ref, axis=1)
    orden = np.argsort(dist)
    pasa = np.array([x["pasa_alguna"] == "True" for x in ids])
    n_top = 30
    k = int(pasa[orden[:n_top]].sum())
    N, K = len(ids), int(pasa.sum())
    p = hiper_sf(k, N, K, n_top)
    out = [dict(puesto=i + 1, ficha=ids[j]["ficha"], procedencia=ids[j]["procedencia"],
                distancia=round(float(dist[j]), 3), pasa_v2=bool(pasa[j]), nivel_v2=ids[j]["nivel"])
           for i, j in enumerate(orden)]
    with open(SALIDA / "ranking_similitud.csv", "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(out[0]))
        w.writeheader()
        w.writerows(out)
    res = dict(fichas=N, pasan_v2=K, top_n=n_top, pasan_v2_en_top=k,
               esperado=round(n_top * K / N, 2), p_hipergeometrica=p,
               rasgos_QU1001_z=[round(float(z), 2) for z in ref], top10=out[:10])
    (SALIDA / "resumen.json").write_text(json.dumps(res, indent=2, ensure_ascii=False))
    print(json.dumps({k: v for k, v in res.items() if k != "top10"}, indent=2, ensure_ascii=False))
    for o in out[:10]:
        print(o)


if __name__ == "__main__":
    main()
