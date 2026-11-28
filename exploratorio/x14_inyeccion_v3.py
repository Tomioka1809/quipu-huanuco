"""X14: inyección y recuperación de la firma v3 (firma_v3.md §6.1). Mismo diseño y semillas de huéspedes que X13.

Uso: python exploratorio/x14_inyeccion_v3.py [--procesos 14]
"""
import argparse
import csv
import json
import sys
import zlib
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np

RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ / "exploratorio"))
from x13_inyeccion import inyectar  # noqa: E402

from quipu_huanuco.cargar import cargar_ficha, modelo_murra, modelo_rojas  # noqa: E402
from quipu_huanuco.firma_v3 import nulo_grupos, p_valor, puntaje  # noqa: E402

SAL = RAIZ / "exploratorio" / ("x14_resultados" + ("" if "--w=1.0" not in sys.argv else "_w1"))
N_HUESPED, N_PERM = 60, 500
SIGMAS = [0.0, 0.10, 0.20, 0.30]
W = float(next((a.split("=")[1] for a in sys.argv if a.startswith("--w=")), 0.7))


def p_v3(f, sem):
    obs = puntaje(f.values, f.group_sizes, W=[W])
    if obs[0] <= 0:
        return 1.0
    nu = nulo_grupos(f, N_PERM, W=[W], rng=np.random.default_rng(sem))
    return float(p_valor(obs, nu)[0])


def un_huesped(args):
    q, r = args
    h = cargar_ficha(q, r)
    sem = zlib.crc32(h.ficha_id.encode())
    rojas, murra = modelo_rojas(), modelo_murra()
    filas = [dict(huesped=h.ficha_id, lectura="ninguna", sigma=None, k=None, p_v3=p_v3(h, [20261128, 14, sem, 0]))]
    for lectura, mod in (("rojas", rojas), ("murra", murra)):
        for si, sigma in enumerate(SIGMAS):
            rr = np.random.default_rng([20261128, 13, sem, 2, si, lectura == "murra"])   # mismo bloque que X13
            f, k = inyectar(h, mod, sigma, rr)
            filas.append(dict(huesped=h.ficha_id, lectura=lectura, sigma=sigma, k=round(k, 3),
                              p_v3=p_v3(f, [20261128, 14, sem, 3, si, lectura == "murra"])))
    return filas


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--procesos", type=int, default=14)
    ap.add_argument("--w", default="0.7", help="peso de la forma (sensibilidad: --w=1.0)")
    a = ap.parse_args()
    SAL.mkdir(exist_ok=True)
    ev = [x for x in csv.DictReader(open(RAIZ / "resultados_v2" / "fichas.csv")) if x["evaluable"] == "True"]
    rng = np.random.default_rng(20261128)
    hues = [ev[i] for i in rng.choice(len(ev), N_HUESPED, replace=False)]
    with ProcessPoolExecutor(a.procesos) as ex:
        filas = [f for bloque in ex.map(un_huesped, [(x["quipu_id"], int(x["record_index"])) for x in hues])
                 for f in bloque]

    def tasa(sel):
        g = [f for f in filas if sel(f)]
        return round(sum(f["p_v3"] <= 0.05 for f in g) / len(g), 3)

    x13 = json.load(open(RAIZ / "exploratorio" / "x13_resultados" / "resumen.json"))
    res = dict(n_huespedes=N_HUESPED, n_perm=N_PERM,
               falsos_positivos=dict(v3=tasa(lambda f: f["lectura"] == "ninguna"),
                                     embudo=x13["falsos_positivos"]["embudo"]["recuperacion"],
                                     e6=x13["falsos_positivos"]["e6"]["recuperacion"]),
               recuperacion={f"{lec}@{s:.2f}": dict(
                   v3=tasa(lambda f, lec=lec, s=s: f["lectura"] == lec and f["sigma"] == s),
                   embudo=x13["recuperacion"][f"{lec}@{s:.2f}"]["embudo"]["recuperacion"],
                   e6=x13["recuperacion"][f"{lec}@{s:.2f}"]["e6"]["recuperacion"])
                   for lec in ("rojas", "murra") for s in SIGMAS})
    r10 = res["recuperacion"]["rojas@0.10"]["v3"]
    res["veredicto_preregistrado"] = ("informativo" if r10 >= 0.8 else "no concluyente" if r10 < 0.5
                                      else "potencia parcial")
    with open(SAL / "inyecciones.csv", "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(filas[0]))
        w.writeheader()
        w.writerows(filas)
    (SAL / "resumen.json").write_text(json.dumps(res, indent=2, ensure_ascii=False))
    print(json.dumps(res, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
