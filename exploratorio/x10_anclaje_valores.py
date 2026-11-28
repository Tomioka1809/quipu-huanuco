"""X10: ¿algún candidato se acerca a los VALORES del modelo? (descriptivo; pre-registro en README).

Distancia relativa de (A, B) a Rojas (2000, 1880) y Murra (2030, 1720), en los dos órdenes posibles, y de
A+B a 3880 / 3938. Usa el mejor candidato de cada ficha que pasa la v2 y de la lista E4b.
"""
import csv
import json
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
SAL = RAIZ / "exploratorio" / "x10_resultados"
SAL.mkdir(parents=True, exist_ok=True)
REF = {"Rojas": (2000.0, 1880.0), "Murra": (2030.0, 1720.0)}


def dist(A, B, ref):
    a, b = ref
    return min(max(abs(A - a) / a, abs(B - b) / b), max(abs(A - b) / b, abs(B - a) / a))


def main():
    filas = []
    for fuente, ruta, ca, cb in [("v2", RAIZ / "resultados_v2" / "fichas.csv", "det_A", "det_B"),
                                 ("E4b", RAIZ / "exploratorio" / "e4b_resultados" / "lista.csv", "det_A", "det_B")]:
        for r in csv.DictReader(open(ruta)):
            if not r.get(ca):
                continue
            A, B = float(r[ca]), float(r[cb])
            d = {k: round(dist(A, B, v), 3) for k, v in REF.items()}
            filas.append(dict(fuente=fuente, ficha=r["ficha"], procedencia=r.get("procedencia", ""), A=A, B=B,
                              d_Rojas=d["Rojas"], d_Murra=d["Murra"],
                              d_total_Rojas=round(abs(A + B - 3880) / 3880, 3),
                              d_total_Murra=round(abs(A + B - 3938) / 3938, 3)))
    filas.sort(key=lambda f: min(f["d_Rojas"], f["d_Murra"]))
    res = dict(n=len(filas),
               a_menos_de_5pct_en_ambas_mitades=[f for f in filas if min(f["d_Rojas"], f["d_Murra"]) <= 0.05],
               a_menos_de_15pct=[f["ficha"] + f" ({f['fuente']})" for f in filas
                                 if min(f["d_Rojas"], f["d_Murra"]) <= 0.15],
               mas_cercanos=filas[:8])
    with open(SAL / "distancias.csv", "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(filas[0]))
        w.writeheader()
        w.writerows(filas)
    (SAL / "resumen.json").write_text(json.dumps(res, indent=2, ensure_ascii=False))
    print(json.dumps(res, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
