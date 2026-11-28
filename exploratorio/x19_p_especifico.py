"""X19: p de parecido específico (Δ = forma real − mejor forma falsa) con nulo de grupos. Pre-registro: README, Ronda 5.

Uso: python exploratorio/x19_p_especifico.py   (corpus + inyección con los huéspedes de X13/X14)
"""
import csv
import json
import sys
import zlib
from concurrent.futures import ProcessPoolExecutor
from itertools import permutations
from math import comb
from pathlib import Path

import numpy as np

RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ / "exploratorio"))
from x13_inyeccion import inyectar  # noqa: E402

from quipu_huanuco.cargar import cargar_ficha, modelo_murra, modelo_rojas  # noqa: E402
from quipu_huanuco.firma_v2 import estructura  # noqa: E402
from quipu_huanuco.firma_v3 import OBJETIVO, forma_multi  # noqa: E402

SAL = RAIZ / "exploratorio" / "x19_resultados"
OBJS = np.array(sorted(set(permutations(OBJETIVO.tolist()))))
REAL = int(np.where((OBJS == OBJETIVO).all(1))[0][0])
FALSOS = np.array([i for i in range(len(OBJS)) if i != REAL])
N_PERM = 500
SIGMAS = [0.0, 0.10, 0.20, 0.30]


def delta(values, sizes, est=None):
    m = forma_multi(values, sizes, OBJS, est)
    if m[REAL] <= 0:
        return None
    return float(m[REAL] - m[FALSOS].max())


def p_esp(f, rng):
    d = delta(f.values, f.group_sizes)
    if d is None:
        return None, 1.0
    sizes = np.array(f.group_sizes)
    ini = np.concatenate([[0], np.cumsum(sizes)])
    bloques = [np.arange(ini[g], ini[g + 1]) for g in range(len(sizes))]
    cache, ge = {}, 0
    for _ in range(N_PERM):
        orden = rng.permutation(len(sizes))
        gs = tuple(int(sizes[g]) for g in orden)
        if gs not in cache:
            cache[gs] = estructura(list(gs))
        if not cache[gs]:
            continue
        idx = np.concatenate([bloques[g] for g in orden])
        dn = delta(f.values[idx], gs, cache[gs])
        ge += dn is not None and dn >= d - 1e-12
    return d, (1 + ge) / (N_PERM + 1)


def corpus_una(ficha):
    q, r = ficha.split("#")
    f = cargar_ficha(q, int(r))
    d, p = p_esp(f, np.random.default_rng([20261128, 19, zlib.crc32(f.ficha_id.encode())]))
    return dict(ficha=ficha, delta=d, p_esp=p)


def huesped(args):
    q, r = args
    h = cargar_ficha(q, r)
    sem = zlib.crc32(h.ficha_id.encode())
    out = [dict(huesped=h.ficha_id, lectura="ninguna", sigma=None,
                p=p_esp(h, np.random.default_rng([20261128, 19, sem, 0]))[1])]
    for lectura, mod in (("rojas", modelo_rojas()), ("murra", modelo_murra())):
        for si, s in enumerate(SIGMAS):
            f, _ = inyectar(h, mod, s, np.random.default_rng([20261128, 13, sem, 2, si, lectura == "murra"]))
            out.append(dict(huesped=h.ficha_id, lectura=lectura, sigma=s,
                            p=p_esp(f, np.random.default_rng([20261128, 19, sem, 3, si, lectura == "murra"]))[1]))
    return out


def bh(p):
    p = np.asarray(p, float)
    o = np.argsort(p)
    q = np.minimum.accumulate((p[o] * len(p) / np.arange(1, len(p) + 1))[::-1])[::-1]
    out = np.empty_like(q)
    out[o] = np.minimum(q, 1)
    return out


def main():
    SAL.mkdir(exist_ok=True)
    v3 = {x["ficha"]: x for x in csv.DictReader(open(RAIZ / "resultados_v3" / "fichas.csv", encoding="utf-8"))}
    con = [k for k, x in v3.items() if float(x["S"]) > 0]
    ev = [x for x in csv.DictReader(open(RAIZ / "resultados_v2" / "fichas.csv")) if x["evaluable"] == "True"]
    hues = [ev[i] for i in np.random.default_rng(20261128).choice(len(ev), 60, replace=False)]
    with ProcessPoolExecutor(14) as ex:
        filas = list(ex.map(corpus_una, con))
        iny = [y for b in ex.map(huesped, [(x["quipu_id"], int(x["record_index"])) for x in hues]) for y in b]
    q = bh([x["p_esp"] for x in filas])
    for x, qq in zip(filas, q):
        x["q_esp"] = float(qq)
        x["p_v3"] = float(v3[x["ficha"]]["p_w1.0"])
        x["forma"] = float(v3[x["ficha"]]["S_w1.0"])
        x["procedencia"] = v3[x["ficha"]]["procedencia"]
    filas.sort(key=lambda x: (x["p_esp"], -(x["delta"] or -9)))
    n, k = len(filas), sum(x["p_esp"] <= 0.05 for x in filas)
    p_bin = sum(comb(n, i) * 0.05 ** i * 0.95 ** (n - i) for i in range(k, n + 1))

    def tasa(sel):
        g = [x for x in iny if sel(x)]
        return round(sum(x["p"] <= 0.05 for x in g) / len(g), 3)

    x14 = json.load(open(RAIZ / "exploratorio" / "x14_resultados_w1" / "resumen.json"))
    rec = {f"{l}@{s:.2f}": dict(x19=tasa(lambda x, l=l, s=s: x["lectura"] == l and x["sigma"] == s),
                                v3_forma=x14["recuperacion"][f"{l}@{s:.2f}"]["v3"])
           for l in ("rojas", "murra") for s in SIGMAS}
    fp = tasa(lambda x: x["lectura"] == "ninguna")
    cumple = fp <= 0.05 and all(v["x19"] >= v["v3_forma"] - 0.05 for v in rec.values())
    res = dict(fichas=n, p_esp_le_005=k, esperado=round(0.05 * n, 1), p_binomial=p_bin,
               q_min=min(x["q_esp"] for x in filas),
               ambos_le_005=[x for x in filas if x["p_esp"] <= 0.05 and x["p_v3"] <= 0.05],
               top10=filas[:10], falsos_positivos=dict(x19=fp, v3_forma=x14["falsos_positivos"]["v3"]),
               recuperacion=rec, reemplaza_a_v3_forma=cumple)
    with open(SAL / "fichas.csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(filas[0]))
        w.writeheader()
        w.writerows(filas)
    with open(SAL / "inyecciones.csv", "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(iny[0]))
        w.writeheader()
        w.writerows(iny)
    (SAL / "resumen.json").write_text(json.dumps(res, indent=2, ensure_ascii=False), encoding="utf-8")
    print(json.dumps(res, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
