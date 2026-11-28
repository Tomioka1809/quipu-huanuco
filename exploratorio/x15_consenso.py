"""X15: consenso de cinco líneas de evidencia. Pre-registro en exploratorio/README.md (Ronda 3)."""
import csv
import json
from pathlib import Path

import numpy as np

RAIZ = Path(__file__).resolve().parents[1]
EX = RAIZ / "exploratorio"
SAL = EX / "x15_resultados"
TOP = 40          # 10 % de 398
N_PERM = 10_000


def leer(p):
    return list(csv.DictReader(open(p, encoding="utf-8")))


def main():
    SAL.mkdir(exist_ok=True)
    ev = [x for x in leer(RAIZ / "resultados_v2" / "fichas.csv") if x["evaluable"] == "True"]
    fichas = [x["ficha"] for x in ev]
    proc = {x["ficha"]: x["procedencia"] for x in ev}
    n = len(fichas)
    orden = {}   # línea -> lista ordenada de fichas (mejor primero), solo las presentes

    l1 = {x["ficha"]: (float(x["p_ficha"]), -float(x["puntaje"])) for x in leer(EX / "e5_resultados" / "fichas_grupos.csv")}
    orden["embudo"] = sorted(l1, key=l1.get)
    v3 = leer(RAIZ / "resultados_v3" / "fichas.csv")
    l2 = {x["ficha"]: (float(x["p"]), -float(x["S"])) for x in v3 if float(x["S"]) > 0}
    orden["v3"] = sorted(l2, key=l2.get)
    l3 = {x["ficha"]: float(x["p_rojas"]) for x in leer(EX / "e6b_resultados" / "ranking.csv")}
    orden["alineamiento"] = sorted(l3, key=l3.get)
    l4 = {x["ficha"]: int(x["puesto"]) for x in leer(EX / "e3b_resultados" / "ranking.csv")}
    orden["vecinos"] = sorted(l4, key=l4.get)
    l5 = {x["quipu_id"] + "#1": float(x["score"]) for x in leer(EX / "x15_entradas" / "invariantes_ranking.csv")}
    l5 = {k: v for k, v in l5.items() if k in proc}
    orden["invariantes"] = sorted(l5, key=lambda k: -l5[k])

    lineas = list(orden)
    idx = {f: i for i, f in enumerate(fichas)}
    # percentil (0 = mejor, 1 = fuera) y señal
    pct = np.ones((len(lineas), n))
    for li, ln in enumerate(lineas):
        for r, f in enumerate(orden[ln]):
            if f in idx:
                pct[li, idx[f]] = r / n
    senal = pct < TOP / n
    k = senal.sum(0)
    media = pct.mean(0)
    rank = sorted(range(n), key=lambda i: (-k[i], media[i]))

    # calibración: cada línea se baraja por separado (conserva cuántas fichas tiene cada línea)
    rng = np.random.default_rng([20261128, 15])
    kmax_obs, n3_obs = int(k.max()), int((k >= 3).sum())
    ge_kmax = ge_n3 = 0
    n3_nulo = []
    for _ in range(N_PERM):
        kk = np.zeros(n, int)
        for li in range(len(lineas)):
            kk += rng.permutation(senal[li])
        ge_kmax += kk.max() >= kmax_obs
        c3 = int((kk >= 3).sum())
        n3_nulo.append(c3)
        ge_n3 += c3 >= n3_obs

    filas = []
    for pos, i in enumerate(rank[:25], 1):
        filas.append(dict(puesto=pos, ficha=fichas[i], procedencia=proc[fichas[i]], k=int(k[i]),
                          percentil_medio=round(float(media[i]), 3),
                          **{f"{ln}_puesto": (orden[ln].index(fichas[i]) + 1 if fichas[i] in orden[ln] else "")
                             for ln in lineas}))
    with open(SAL / "consenso.csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(filas[0]))
        w.writeheader()
        w.writerows(filas)
    res = dict(lineas={ln: len(orden[ln]) for ln in lineas}, top_por_linea=TOP,
               distribucion_k={int(v): int((k == v).sum()) for v in range(len(lineas) + 1)},
               k_max=kmax_obs, p_k_max=(1 + ge_kmax) / (N_PERM + 1),
               fichas_k_ge_3=n3_obs, esperado_k_ge_3=round(float(np.mean(n3_nulo)), 2),
               p_k_ge_3=(1 + ge_n3) / (N_PERM + 1),
               top5=filas[:5], sexto=filas[5])
    (SAL / "resumen.json").write_text(json.dumps(res, indent=2, ensure_ascii=False), encoding="utf-8")
    print(json.dumps(res, indent=2, ensure_ascii=False))
    for x in filas[:15]:
        print(x)


if __name__ == "__main__":
    main()
