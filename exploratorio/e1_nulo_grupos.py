"""E1: nulo por permutación de grupos enteros (exploratorio, posterior a la v2).

Hipótesis: el exceso de fichas que pasan la v2 se debe a que el ORDEN de los grupos (mitades contiguas
seguidas de totales) es especial, no solo a que los quipus tienen grupos con contenido parecido.
Qué la refutaría: si al barajar grupos enteros (cada grupo conserva sus cuerdas y su orden interno)
el número esperado de fichas que pasan se acerca al observado, el exceso es genérico (paralelismo
entre grupos) y no específico del arreglo tipo Huánuco.

Uso: uv run python exploratorio/e1_nulo_grupos.py [--n-perm 1000]
"""

import argparse
import csv
import json
import zlib
from pathlib import Path

import numpy as np

from quipu_huanuco.cargar import cargar_ficha
from quipu_huanuco.firma_v2 import VARIANTES, estructura, min_p_calibrado, p_variantes, puntajes_grilla

RAIZ = Path(__file__).resolve().parents[1]
SALIDA = RAIZ / "exploratorio" / "e1_resultados_corregido"
ETQ = [f"{n}@{t:.2f}" for n, t in VARIANTES]


def nulo_grupos(f, n_perm, rng):
    sizes = np.array(f.group_sizes)
    ini = np.concatenate([[0], np.cumsum(sizes)])
    bloques = [np.arange(ini[g], ini[g + 1]) for g in range(len(sizes))]
    out = np.zeros((len(VARIANTES), n_perm))
    cache = {}
    for j in range(n_perm):
        orden = rng.permutation(len(sizes))
        idx = np.concatenate([bloques[g] for g in orden])
        gs = tuple(int(sizes[g]) for g in orden)
        if gs not in cache:
            cache[gs] = estructura(list(gs))
        est = cache[gs]
        if est:
            out[:, j] = puntajes_grilla(f.values[idx][None, :], est)[:, 0]
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--n-perm", type=int, default=1000)
    N = ap.parse_args().n_perm
    SALIDA.mkdir(parents=True, exist_ok=True)
    filas = list(csv.DictReader(open(RAIZ / "resultados_v2" / "fichas.csv")))
    ev = [x for x in filas if x["evaluable"] == "True"]
    X_obs = np.zeros(len(VARIANTES))
    X_nulo = np.zeros((len(VARIANTES), N))
    salida = []
    for x in ev:
        f = cargar_ficha(x["quipu_id"], int(x["record_index"]))
        # CORRECCIÓN 2026-11-28: antes se leía el observado redondeado desde el CSV (4 decimales), lo que
        # subestimaba los p por ficha cuando una permutación reproducía el mismo candidato. Ahora es exacto.
        est0 = estructura(f.group_sizes)
        obs = puntajes_grilla(f.values[None, :], est0)[:, 0] if est0 else np.zeros(len(VARIANTES))
        rng = np.random.default_rng([20261128, 1, zlib.crc32(f.ficha_id.encode())])
        nulo = nulo_grupos(f, N, rng)
        X_obs += obs > 0
        X_nulo += nulo > 0
        if (obs > 0).any():
            p, v = min_p_calibrado(obs, nulo)
            salida.append(dict(ficha=f.ficha_id, p_ficha_grupos=p, variante=ETQ[v],
                               p_ficha_cuerdas=float(x["p_ficha"])))
    p_glob, v_glob = min_p_calibrado(X_obs, X_nulo, positivo=False)
    pv = p_variantes(X_obs, X_nulo, positivo=False)
    res = dict(n_perm=N, nulo="permutación de grupos enteros",
               por_variante={e: dict(X=int(X_obs[v]), esperado=round(float(X_nulo[v].mean()), 2),
                                     p=round(float(pv[v]), 4)) for v, e in enumerate(ETQ)},
               p_global=p_glob, variante_global=ETQ[v_glob])
    with open(SALIDA / "fichas.csv", "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(salida[0]))
        w.writeheader()
        w.writerows(sorted(salida, key=lambda r: r["p_ficha_grupos"]))
    np.save(SALIDA / "X_nulo.npy", X_nulo.astype(np.int32))
    (SALIDA / "resumen.json").write_text(json.dumps(res, indent=2, ensure_ascii=False))
    print(json.dumps(res, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
