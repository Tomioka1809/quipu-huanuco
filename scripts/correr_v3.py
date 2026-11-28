"""Corre la firma v3 (integrada) sobre el corpus. Ver firma_v3.md.

Uso: python scripts/correr_v3.py [--n-perm 1000] [--procesos 12]
Salida: resultados_v3/ (fichas.csv, top.csv, resumen.json).
"""
import argparse
import csv
import json
import time
from concurrent.futures import ProcessPoolExecutor
from math import comb
from pathlib import Path

import numpy as np

from quipu_huanuco.cargar import cargar_ficha, modelo_murra, modelo_rojas
from quipu_huanuco.firma_v3 import W_ROBUSTEZ, nulo_grupos, p_valor, puntaje

RAIZ = Path(__file__).resolve().parents[1]
SAL = RAIZ / "resultados_v3"
WS = [f"w{w:.1f}" for w in W_ROBUSTEZ]


def una(args):
    q, r, n_perm = args
    f = cargar_ficha(q, r)
    obs, d = puntaje(f.values, f.group_sizes, detalle=True)
    if d is None:
        return dict(ficha=f.ficha_id, S=0.0, p=1.0, **{f"S_{w}": 0.0 for w in WS}, **{f"p_{w}": 1.0 for w in WS})
    nu = nulo_grupos(f, n_perm)
    p = p_valor(obs, nu)
    fila = dict(ficha=f.ficha_id, S=round(d.S, 5), p=float(p[0]), forma=round(d.forma, 4),
                redondez=round(d.redondez, 3), n_con_valor=int((~np.isnan(f.values)).sum()))
    fila.update({k: int(v) for k, v in zip("ABCD", d.sumas[:4])})
    fila.update(E=int(d.sumas[4]), F=int(d.sumas[5]))
    fila.update({f"pos_{k}": (f"{v[0]}-{v[1]}" if isinstance(v, tuple) else v) for k, v in d.pos.items()})
    fila.update({f"S_{w}": round(float(s), 5) for w, s in zip(WS, obs)})
    fila.update({f"p_{w}": float(x) for w, x in zip(WS, p)})
    return fila


def bh(p):
    p = np.asarray(p, float)
    o = np.argsort(p)
    q = p[o] * len(p) / np.arange(1, len(p) + 1)
    q = np.minimum.accumulate(q[::-1])[::-1]
    out = np.empty_like(q)
    out[o] = np.minimum(q, 1)
    return out


def top5(filas, wcol="S", pcol="p", n=5):
    c = [x for x in filas if x[pcol] <= 0.05 and x[wcol] > 0]
    c.sort(key=lambda x: (-x[wcol], x[pcol], -x.get("n_con_valor", 0)))
    return c[:n + 1]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--n-perm", type=int, default=1000)
    ap.add_argument("--procesos", type=int, default=12)
    a = ap.parse_args()
    SAL.mkdir(exist_ok=True)

    controles = {}
    for nombre, f in (("rojas", modelo_rojas()), ("rojas_22_26", modelo_rojas(grupos=[6, 15, 5])),
                      ("murra", modelo_murra())):
        controles[nombre] = round(float(puntaje(f.values, f.group_sizes)[0]), 4)
    print("controles", controles)

    meta = {x["ficha"]: x for x in csv.DictReader(open(RAIZ / "resultados_v2" / "fichas.csv", encoding="utf-8"))}
    ev = [x for x in meta.values() if x["evaluable"] == "True"]
    t0 = time.time()
    with ProcessPoolExecutor(a.procesos) as ex:
        filas = list(ex.map(una, [(x["quipu_id"], int(x["record_index"]), a.n_perm) for x in ev], chunksize=4))
    print(f"{len(filas)} fichas en {time.time() - t0:.0f} s")
    for x in filas:
        m = meta[x["ficha"]]
        x.update(procedencia=m["procedencia"], museo=m["museo"], n_cuerdas=int(m["n_cuerdas"]))

    con = [x for x in filas if x["S"] > 0]
    q = bh([x["p"] for x in con])
    for x, qq in zip(con, q):
        x["q_bh"] = float(qq)
    for x in filas:
        x.setdefault("q_bh", 1.0)

    sel = top5(filas)
    robust = {}
    base = {x["ficha"] for x in sel[:5]}
    for w in WS[1:]:
        t = top5(filas, f"S_{w}", f"p_{w}")
        robust[w] = dict(top5=[x["ficha"] for x in t[:5]], coinciden=len(base & {x["ficha"] for x in t[:5]}))

    # v3-forma (W = 1.0): variante con mejor potencia en X14; decisión posterior (firma_v3.md, registro)
    forma = []
    for x in top5(filas, "S_w1.0", "p_w1.0"):
        q_, r_ = x["ficha"].split("#")
        f = cargar_ficha(q_, int(r_))
        _, d = puntaje(f.values, f.group_sizes, W=[1.0], detalle=True)
        forma.append(dict(ficha=x["ficha"], procedencia=x["procedencia"], S=x["S_w1.0"], p=x["p_w1.0"],
                          sumas=[int(v) for v in d.sumas], redondez=round(d.redondez, 2),
                          pos={k: (f"{v[0]}-{v[1]}" if isinstance(v, tuple) else v) for k, v in d.pos.items()}))
    n_f, k_f = len(con), sum(x["p_w1.0"] <= 0.05 for x in con)

    # exceso a nivel corpus (binomial unilateral, 5 % esperado)
    n, k = len(con), sum(x["p"] <= 0.05 for x in con)   # solo fichas con algún candidato pueden dar p ≤ 0.05
    p_bin = sum(comb(n, i) * 0.05 ** i * 0.95 ** (n - i) for i in range(k, n + 1))

    # segundo método: top 30 de la v3 frente al top 30 de E6b (alineamiento, nulo de grupos)
    e6b = sorted(csv.DictReader(open(RAIZ / "exploratorio" / "e6b_resultados" / "ranking.csv")),
                 key=lambda x: float(x["p_rojas"]))
    e6b_top = {x["ficha"] for x in e6b[:30]}
    ord_v3 = sorted(con, key=lambda x: (x["p"], -x["S"]))
    v3_top = {x["ficha"] for x in ord_v3[:30]}
    N, K, m_ = len(e6b), 30, 30
    obs_c = len(v3_top & e6b_top)
    p_hyp = sum(comb(K, i) * comb(N - K, m_ - i) for i in range(obs_c, min(K, m_) + 1)) / comb(N, m_)

    campos = list(dict.fromkeys(k for x in filas for k in x))
    filas.sort(key=lambda x: (x["p"], -x["S"]))
    with open(SAL / "fichas.csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=campos)
        w.writeheader()
        w.writerows(filas)
    with open(SAL / "top.csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=campos)
        w.writeheader()
        w.writerows(sel)
    res = dict(controles=controles, n_perm=a.n_perm, fichas_evaluables=len(filas), con_candidato=len(con),
               top5=[{k: x[k] for k in ("ficha", "procedencia", "S", "p", "q_bh", "A", "B", "C", "D", "E", "F")}
                     for x in sel[:5]],
               sexto=sel[5]["ficha"] if len(sel) > 5 else None,
               p_le_005=k, esperado_005=round(0.05 * n, 1), p_binomial_exceso=p_bin,
               q_min=min(x["q_bh"] for x in filas),
               robustez_pesos=robust,
               v3_forma=dict(top5=forma[:5], sexto=forma[5]["ficha"] if len(forma) > 5 else None,
                             p_le_005=k_f, esperado_005=round(0.05 * n_f, 1)),
               segundo_metodo_E6b=dict(top30_comun=obs_c, esperado=round(K * m_ / N, 2), p=p_hyp))
    (SAL / "resumen.json").write_text(json.dumps(res, indent=2, ensure_ascii=False), encoding="utf-8")
    print(json.dumps(res, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
