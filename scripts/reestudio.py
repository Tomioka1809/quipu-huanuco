"""Candidatos a reestudio (firma.md §6): fichas CON RESERVA de la v1.

Para cada candidato con 1 cuerda no_knots en una mitad, busca el intervalo de valores enteros x (0-5000)
que, puestos en esa cuerda, harían pasar F1-F5. No afirma que esa cuerda tenga ese valor: indica qué
habría que verificar en el objeto (p. ej., nudos perdidos o mal registrados).
"""
import csv
from pathlib import Path

import numpy as np

from quipu_huanuco.cargar import Ficha, cargar_ficha
from quipu_huanuco.firma import estructuras, puntajes, _reserva

RAIZ = Path(__file__).resolve().parents[1]
filas = list(csv.DictReader(open(RAIZ / "resultados" / "fichas.csv")))
out = []
for x in filas:
    if x.get("n_reserva") in (None, "", "0"):
        continue
    f = cargar_ficha(x["quipu_id"], int(x["record_index"]))
    for est in estructuras(f.group_sizes):
        if not _reserva(f, est):
            continue
        rango = list(range(est.a0, est.a1)) + list(range(est.b0, est.b1))
        faltan = [i for i in rango if f.status[i] == "no_knots"]
        for i in faltan:
            xs = np.arange(0, 5001)
            V = np.tile(f.values, (len(xs), 1))
            V[:, i] = xs
            for j in faltan:
                if j != i:
                    V[:, j] = np.nan
            p, det = puntajes(V, est)
            ok = xs[p > 0]
            out.append(dict(ficha=f.ficha_id, procedencia=x["procedencia"], museo=x["museo"],
                            mitad_A=f"{est.a0 + 1}-{est.a1}", mitad_B=f"{est.b0 + 1}-{est.b1}",
                            S1=est.s1 + 1, S2=est.s2 + 1, cuerda_sin_nudos=i + 1,
                            otras_sin_nudos=len(faltan) - 1,
                            intervalo=(f"{ok.min()}-{ok.max()}" if len(ok) else "ninguno"),
                            n_valores=len(ok),
                            mejor_puntaje=round(float(p.max()), 3)))
with open(RAIZ / "resultados" / "reestudio.csv", "w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=list(out[0]) if out else ["ficha"])
    w.writeheader()
    w.writerows(out)
for o in out:
    print(o)
