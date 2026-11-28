"""A3, A4 y A5 (rama prueba-ab). Pre-registro en exploratorio/README.md.

uso: python a345_potencia_umbrales.py a3|a4|a5
"""
import csv
import json
import sys
import zlib
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np

import e5_no_paralelas as e5
import quipu_huanuco.firma_v2 as fv2
from quipu_huanuco.cargar import Ficha, cargar_ficha, modelo_rojas
from quipu_huanuco.firma_v3 import nulo_grupos as nulo_v3
from quipu_huanuco.firma_v3 import p_valor, puntaje as puntaje_v3

RAIZ = Path(__file__).resolve().parents[1]
SAL = RAIZ / "exploratorio" / "a345_resultados"
SAL.mkdir(parents=True, exist_ok=True)
TOP5 = ["QU0485#1", "QU0392#1", "QU0431#1", "QU0501#1", "QU0231#1"]
CAT = [(0, 2), (2, 6), (6, 12), (12, 21)]     # categorías 1-2, 3-6, 7-12, 13-21 (índices 0-based)
TOT = (24, 25)                                 # cuerdas 25 y 26


def huespedes():
    ev = [x for x in csv.DictReader(open(RAIZ / "resultados_v2" / "fichas.csv")) if x["evaluable"] == "True"]
    rng = np.random.default_rng(20261128)                      # mismos 60 que X13
    return [(ev[i]["quipu_id"], int(ev[i]["record_index"])) for i in rng.choice(len(ev), 60, replace=False)]


def p_embudo(f, sem, n=500):
    est = fv2.estructura(f.group_sizes)
    if not est:
        return 1.0
    obs = e5.puntajes_np(f.values[None, :], est)[:, 0]
    if not (obs > 0).any():
        return 1.0
    nu = e5.nulo(f, n, "grupos", np.random.default_rng(sem))
    return float(fv2.min_p_calibrado(obs, nu)[0])


def p_v3(f, sem, n=500):
    obs = puntaje_v3(f.values, f.group_sizes, W=[1.0])
    if obs[0] <= 0:
        return 1.0
    return float(p_valor(obs, nulo_v3(f, n, W=[1.0], rng=np.random.default_rng(sem)))[0])


def insertar(h, vals, colors, sizes, rng):
    G = len(h.group_sizes)
    g = int(rng.integers(0, G + 1))
    c = int(np.sum(h.group_sizes[:g]))
    return Ficha(h.ficha_id + "+H", np.concatenate([h.values[:c], vals, h.values[c:]]),
                 h.status[:c] + ["available"] * len(vals) + h.status[c:],
                 h.colors[:c] + list(colors) + h.colors[c:],
                 list(h.group_sizes[:g]) + list(sizes) + list(h.group_sizes[g:]))


def bloque_variado(mod, sigma, rng):
    """A3: proporciones distintas a Huánuco, respetando cat1 > cat2 > total en cada mitad."""
    base = mod.values.copy()
    while True:
        m = rng.uniform(0.6, 1.4, 4)
        mt = rng.uniform(0.6, 1.4)
        s = [base[a:b].sum() * m[i] for i, (a, b) in enumerate(CAT)]
        t = base[TOT[0]] * mt
        if s[0] > s[1] > t and s[2] > s[3] > t:
            break
    v = base.copy()
    for i, (a, b) in enumerate(CAT):
        v[a:b] *= m[i]
    v[list(TOT)] *= mt
    k = float(np.exp(rng.uniform(np.log(0.05), np.log(2.0))))
    eps = rng.uniform(-sigma, sigma, len(v)) if sigma > 0 else np.zeros(len(v))
    return np.maximum(0, np.rint(v * k * (1 + eps)))


def tarea_a3(qr):
    h = cargar_ficha(*qr)
    c = zlib.crc32(h.ficha_id.encode())
    mod = modelo_rojas()
    filas = [dict(huesped=h.ficha_id, sigma=None, p_embudo=p_embudo(h, [20261128, 103, c, 0]),
                  p_v3=p_v3(h, [20261128, 103, c, 1]))]
    for si, sigma in enumerate([0.0, 0.10, 0.20]):
        r = np.random.default_rng([20261128, 103, c, 2, si])
        vals = bloque_variado(mod, sigma, r)
        f = insertar(h, vals, mod.colors, mod.group_sizes, r)
        filas.append(dict(huesped=h.ficha_id, sigma=sigma, p_embudo=p_embudo(f, [20261128, 103, c, 3, si]),
                          p_v3=p_v3(f, [20261128, 103, c, 4, si])))
    return filas


def tarea_a5(qr):
    h = cargar_ficha(*qr)
    c = zlib.crc32(h.ficha_id.encode())
    mod = modelo_rojas()
    filas = []
    for nombre, sizes in (("22-26 juntas [6,15,5]", [6, 15, 5]), ("mitades partidas [2,4,6,9,3,1,1]",
                                                                   [2, 4, 6, 9, 3, 1, 1])):
        for si, sigma in enumerate([0.0, 0.10, 0.20]):
            r = np.random.default_rng([20261128, 105, c, si, len(sizes)])
            k = float(np.exp(r.uniform(np.log(0.05), np.log(2.0))))
            eps = r.uniform(-sigma, sigma, mod.n) if sigma > 0 else np.zeros(mod.n)
            vals = np.maximum(0, np.rint(mod.values * k * (1 + eps)))
            f = insertar(h, vals, mod.colors, sizes, r)
            filas.append(dict(huesped=h.ficha_id, agrupacion=nombre, sigma=sigma,
                              p_embudo=p_embudo(f, [20261128, 105, c, 1, si, len(sizes)])))
    return filas


def _config(sim, min_mitad):
    fv2.MIN_MITAD = min_mitad

    def no_paralelo(HA, HB):
        m = min(HA.shape[1], HB.shape[1])
        a, b = HA[:, :m], HB[:, :m]
        den = (a + b).sum(1)
        with np.errstate(invalid="ignore", divide="ignore"):
            s = np.where(den > 0, 1 - np.abs(a - b).sum(1) / den, 1.0)
        if HA.shape[1] != HB.shape[1]:
            return np.ones(HA.shape[0], bool)
        return ~(s >= sim)
    e5.no_paralelo = no_paralelo


def tarea_a4(args):
    (q, r), sim, mm = args
    _config(sim, mm)
    f = cargar_ficha(q, r)
    return f.ficha_id, p_embudo(f, [20261128, 104, zlib.crc32(f.ficha_id.encode()), int(sim * 10), mm], 1000)


def tasa(filas, col, sel):
    g = [f for f in filas if sel(f)]
    return round(sum(f[col] <= 0.05 for f in g) / len(g), 3) if g else None


def main():
    modo = sys.argv[1]
    if modo == "a3":
        with ProcessPoolExecutor(8) as ex:
            filas = [x for fs in ex.map(tarea_a3, huespedes()) for x in fs]
        res = dict(falsos_positivos=dict(embudo=tasa(filas, "p_embudo", lambda f: f["sigma"] is None),
                                         v3=tasa(filas, "p_v3", lambda f: f["sigma"] is None)),
                   recuperacion={f"{s:.2f}": dict(embudo=tasa(filas, "p_embudo", lambda f, s=s: f["sigma"] == s),
                                                  v3=tasa(filas, "p_v3", lambda f, s=s: f["sigma"] == s))
                                 for s in (0.0, 0.10, 0.20)})
        r10 = res["recuperacion"]["0.10"]
        res["lectura_preregistrada"] = ("v3 mejor para el género" if r10["v3"] - r10["embudo"] >= 0.10
                                        else "embudo igual o más general")
    elif modo == "a5":
        with ProcessPoolExecutor(8) as ex:
            filas = [x for fs in ex.map(tarea_a5, huespedes()) for x in fs]
        res = {a: {f"{s:.2f}": tasa(filas, "p_embudo", lambda f, a=a, s=s: f["agrupacion"] == a and f["sigma"] == s)
                   for s in (0.0, 0.10, 0.20)} for a in sorted({f["agrupacion"] for f in filas})}
    else:
        ev = [x for x in csv.DictReader(open(RAIZ / "resultados_v2" / "fichas.csv")) if x["evaluable"] == "True"]
        res, filas = {}, []
        for sim, mm in ((0.8, 4), (0.7, 4), (0.9, 4), (0.8, 5)):  # min 3 = min 4 por F3 (bloques >= 2)
            with ProcessPoolExecutor(8) as ex:
                ps = list(ex.map(tarea_a4, [((x["quipu_id"], int(x["record_index"])), sim, mm) for x in ev]))
            orden = sorted([p for p in ps if p[1] <= 1.0], key=lambda t: (t[1], t[0]))
            top = [fid for fid, p in orden[:5]]
            res[f"sim{sim}_min{mm}"] = dict(top5=top, solapamiento_con_oficial=len(set(top) & set(TOP5)),
                                            p_le_005=sum(p <= 0.05 for _, p in ps),
                                            p_top5=[round(p, 4) for _, p in orden[:5]])
            filas += [dict(config=f"sim{sim}_min{mm}", ficha=fid, p=p) for fid, p in ps if p < 1]
    with open(SAL / f"{modo}.csv", "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(filas[0]))
        w.writeheader()
        w.writerows(filas)
    (SAL / f"{modo}.json").write_text(json.dumps(res, indent=2, ensure_ascii=False))
    print(json.dumps(res, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
