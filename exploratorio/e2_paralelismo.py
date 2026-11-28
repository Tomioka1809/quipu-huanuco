"""E2: ¿mitades paralelas (registro repetido) o distintas (como Huánuco)? Exploratorio, posterior a la v2.

Hipótesis: en el modelo, las dos mitades suman parecido pero tienen COMPOSICIÓN distinta
(6 contra 15 cuerdas; perfiles 400, 400, 150… contra 120, 60, 120…). Si los candidatos de la v2 son
casi todos grupos paralelos (mismo largo, perfil casi igual), la v2 está captando "grupos repetidos",
otro tipo de registro, y no el género Huánuco.
Qué la refutaría: que una parte apreciable de los candidatos tenga mitades de largo distinto y perfil distinto.

Métricas (descriptivas, sin umbral pre-registrado):
- razon_largo = max(len HA, len HB) / min(...). Rojas 2.5, Murra 1.63.
- similitud = 1 − Σ|HA_i − HB_i| / Σ(HA_i + HB_i), alineando desde la primera cuerda hasta el largo
  menor. Rojas 0.52.
- clase: "paralelo" si razon_largo = 1 y similitud ≥ 0.8; "distinto" si razon_largo ≥ 1.5 o similitud < 0.5;
  "intermedio" en el resto.
"""

import csv
import json
from pathlib import Path

import numpy as np

from quipu_huanuco.cargar import cargar_ficha, modelo_murra, modelo_rojas

RAIZ = Path(__file__).resolve().parents[1]
SALIDA = RAIZ / "exploratorio" / "e2_resultados"


def metricas(HA, HB):
    m = min(len(HA), len(HB))
    a, b = np.asarray(HA[:m], float), np.asarray(HB[:m], float)
    den = (a + b).sum()
    sim = 1 - np.abs(a - b).sum() / den if den > 0 else 1.0
    razon = max(len(HA), len(HB)) / min(len(HA), len(HB))
    if razon == 1 and sim >= 0.8:
        clase = "paralelo"
    elif razon >= 1.5 or sim < 0.5:
        clase = "distinto"
    else:
        clase = "intermedio"
    return round(float(razon), 3), round(float(sim), 3), clase


def main():
    SALIDA.mkdir(parents=True, exist_ok=True)
    ref = {}
    for f, (a, b) in ((modelo_rojas(), (6, 21)), (modelo_murra(), (8, 21))):
        ref[f.ficha_id] = metricas(f.values[:a], f.values[a:b])
    filas = list(csv.DictReader(open(RAIZ / "resultados_v2" / "top.csv")))
    out = []
    for x in filas:
        f = cargar_ficha(x["quipu_id"], int(x["record_index"]))
        a0, a1 = map(int, x["det_HA"].split("-"))
        b0, b1 = map(int, x["det_HB"].split("-"))
        r, s, c = metricas(f.values[a0 - 1:a1], f.values[b0 - 1:b1])
        out.append(dict(ficha=x["ficha"], procedencia=x["procedencia"], nivel=x["nivel"],
                        variante=x["variante_min"], p_ficha=float(x["p_ficha"]),
                        largo_HA=a1 - a0 + 1, largo_HB=b1 - b0 + 1, razon_largo=r,
                        similitud=s, clase=c))
    with open(SALIDA / "candidatos.csv", "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(out[0]))
        w.writeheader()
        w.writerows(out)
    conteo = {c: sum(o["clase"] == c for o in out) for c in ("paralelo", "intermedio", "distinto")}
    res = dict(referencia_modelo=ref, candidatos=len(out), por_clase=conteo,
               distintos_ordenados_por_p=[o for o in out if o["clase"] == "distinto"][:10])
    (SALIDA / "resumen.json").write_text(json.dumps(res, indent=2, ensure_ascii=False))
    print(json.dumps(res, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
