"""A1 y A2 (rama prueba-ab): orden firme del embudo (10 000 permutaciones) y estabilidad por semillas."""
import csv
import json
import zlib
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np

from e5_no_paralelas import nulo as nulo_e5
from e5_no_paralelas import puntajes_np
from quipu_huanuco.cargar import cargar_ficha
from quipu_huanuco.firma_v2 import estructura, min_p_calibrado

RAIZ = Path(__file__).resolve().parents[1]
SAL = RAIZ / "exploratorio" / "a12_resultados"
SAL.mkdir(parents=True, exist_ok=True)
TOP5 = ["QU0485#1", "QU0392#1", "QU0431#1", "QU0501#1", "QU0231#1"]


def una(fid):
    q, r = fid.split("#")
    f = cargar_ficha(q, int(r))
    obs = puntajes_np(f.values[None, :], estructura(f.group_sizes))[:, 0]
    c = zlib.crc32(fid.encode())
    nu = nulo_e5(f, 10_000, "grupos", np.random.default_rng([20261128, 101, c]))
    p10k = float(min_p_calibrado(obs, nu)[0])
    ps = []
    for s in range(10):
        nu = nulo_e5(f, 1000, "grupos", np.random.default_rng([20261128, 102, s, c]))
        ps.append(float(min_p_calibrado(obs, nu)[0]))
    return fid, p10k, ps


def main():
    lista = list(csv.DictReader(open(RAIZ / "exploratorio" / "e4b_resultados" / "lista.csv")))
    p_orig = {r["ficha"]: float(r["p_ficha_grupos"]) for r in lista}
    proc = {r["ficha"]: r["procedencia"] for r in lista}
    with ProcessPoolExecutor(8) as ex:
        res = list(ex.map(una, [r["ficha"] for r in lista]))
    filas = []
    for fid, p10k, ps in res:
        filas.append(dict(ficha=fid, procedencia=proc[fid], p_1000_original=round(p_orig[fid], 4),
                          p_10000=round(p10k, 4), ee_mc=round(float(np.sqrt(p10k * (1 - p10k) / 10_000)), 4),
                          p_semillas_media=round(float(np.mean(ps)), 4), ps=ps))
    filas.sort(key=lambda f: (f["p_10000"], f["ficha"]))
    top5_10k = [f["ficha"] for f in filas[:5]]
    # A2: frecuencia en el top 5 por semilla
    freq = {f["ficha"]: 0 for f in filas}
    for s in range(10):
        orden = sorted(filas, key=lambda f: (f["ps"][s], f["ficha"]))
        for f in orden[:5]:
            freq[f["ficha"]] += 1
    for f in filas:
        f["veces_en_top5_de_10"] = freq[f["ficha"]]
        del f["ps"]
    out = dict(top5_oficial=TOP5, top5_10000=top5_10k,
               coinciden=sorted(set(TOP5) & set(top5_10k)), primeros10=filas[:10],
               estabilidad={f["ficha"]: f["veces_en_top5_de_10"] for f in filas if f["veces_en_top5_de_10"] > 0})
    with open(SAL / "orden.csv", "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(filas[0]))
        w.writeheader()
        w.writerows(filas)
    (SAL / "resumen.json").write_text(json.dumps(out, indent=2, ensure_ascii=False))
    print(json.dumps(out, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
