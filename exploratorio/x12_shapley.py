"""X12: valores de Shapley exactos de los criterios de la regla para cada candidato. Pre-registro en README.

Jugadores: D (d <= d_obs), T (e <= e_obs), O (mA > S1 y mB > S2), P (mitades no paralelas).
v(S) = -log10 p_S con nulo de grupos (2000 permutaciones). Variante N2 con la tolerancia de cada ficha.
"""
import csv
import json
import zlib
from itertools import combinations
from math import factorial, log10
from pathlib import Path

import numpy as np

from e5_no_paralelas import no_paralelo
from quipu_huanuco.cargar import cargar_ficha
from quipu_huanuco.firma_v2 import _mitad, _rel, estructura

RAIZ = Path(__file__).resolve().parents[1]
SAL = RAIZ / "exploratorio" / "x12_resultados"
SAL.mkdir(parents=True, exist_ok=True)
JUG = ["D", "T", "O", "P"]
NOMBRE = {"D": "sumas parecidas", "T": "totales parecidos", "O": "orden decreciente", "P": "mitades distintas"}
FICHAS = ["QU0485#1", "QU0392#1", "QU0431#1", "QU0501#1", "QU0231#1", "QU0089#1", "QU0244#1"]
N = 2000
EPS = 1e-9


def coaliciones_cumplidas(v, est, d_obs, e_obs):
    """Para un vector de valores: conjunto de máscaras (bits D,T,O,P) cumplidas por algún candidato completo."""
    V = v[None, :]
    hechas = set()
    for par, tots in est:
        HA, HB = V[:, par.a0:par.a1], V[:, par.b0:par.b1]
        cA, sA, mA, _ = _mitad(HA)
        cB, sB, mB, _ = _mitad(HB)
        if not (cA[0] and cB[0]):
            continue
        P = bool(no_paralelo(HA, HB)[0])
        for tot in tots:
            S1, S2 = v[tot.s1], v[tot.s2]
            if np.isnan(S1) or np.isnan(S2):
                continue
            d = float(_rel(sA + S1, sB + S2)[0])
            e = float(_rel(np.array(S1), np.array(S2)))
            bits = ((d <= d_obs + EPS) << 0) | ((e <= e_obs + EPS) << 1) | \
                   (bool(mA[0] > S1 and mB[0] > S2) << 2) | (P << 3)
            hechas.add(bits)
    return hechas


def main():
    lista = {r["ficha"]: r for r in csv.DictReader(open(RAIZ / "exploratorio" / "e4b_resultados" / "lista.csv"))}
    res, filas = {}, []
    for fid in FICHAS:
        r = lista[fid]
        q, ri = fid.split("#")
        f = cargar_ficha(q, int(ri))
        d_obs, e_obs = float(r["det_d"]), float(r["det_e"])
        sizes = np.array(f.group_sizes)
        ini = np.concatenate([[0], np.cumsum(sizes)])
        bloques = [np.arange(ini[g], ini[g + 1]) for g in range(len(sizes))]
        rng = np.random.default_rng([20261128, 12, zlib.crc32(fid.encode())])
        obs = coaliciones_cumplidas(f.values, estructura(list(sizes)), d_obs, e_obs)
        assert 15 in obs, f"{fid}: el observado debe cumplir los 4 criterios"
        cuenta = np.zeros(16)  # cuenta[S] = #perm que cumplen la coalición S
        cache = {}
        for _ in range(N):
            orden = rng.permutation(len(sizes))
            gs = tuple(int(sizes[g]) for g in orden)
            if gs not in cache:
                cache[gs] = estructura(list(gs))
            hechas = coaliciones_cumplidas(f.values[np.concatenate([bloques[g] for g in orden])], cache[gs],
                                           d_obs, e_obs)
            for S in range(16):
                if any((h & S) == S for h in hechas):
                    cuenta[S] += 1
        v = -np.log10((1 + cuenta) / (N + 1))
        phi = {}
        for i, j in enumerate(JUG):
            otros = [k for k in range(4) if k != i]
            tot = 0.0
            for m in range(4):
                for c in combinations(otros, m):
                    S = sum(1 << k for k in c)
                    w = factorial(m) * factorial(4 - m - 1) / factorial(4)
                    tot += w * (v[S | (1 << i)] - v[S])
            phi[j] = round(float(tot), 3)
        res[fid] = dict(procedencia=r["procedencia"], variante=r["variante_min"], d_obs=round(d_obs, 3),
                        e_obs=round(e_obs, 3), p_base=round(float(10 ** -v[0]), 4),
                        p_todos=round(float(10 ** -v[15]), 4), evidencia_total=round(float(v[15] - v[0]), 3),
                        p_embudo=round(float(r["p_ficha_grupos"]), 4), shapley=phi,
                        criterio_principal=NOMBRE[max(phi, key=phi.get)],
                        p_solo={NOMBRE[j]: round(float(10 ** -v[1 << i]), 4) for i, j in enumerate(JUG)})
        filas.append(dict(ficha=fid, **{NOMBRE[j]: phi[j] for j in JUG}, total=res[fid]["evidencia_total"],
                          p_todos=res[fid]["p_todos"], principal=res[fid]["criterio_principal"]))
    top5 = FICHAS[:5]
    res["_media_top5"] = {NOMBRE[j]: round(float(np.mean([res[f]["shapley"][j] for f in top5])), 3) for j in JUG}
    (SAL / "resumen.json").write_text(json.dumps(res, indent=2, ensure_ascii=False))
    with open(SAL / "shapley.csv", "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(filas[0]))
        w.writeheader()
        w.writerows(filas)
    print(json.dumps(res, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
