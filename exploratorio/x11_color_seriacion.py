"""X11: color, seriación frente a bandas (Hyland 2016). Pre-registro en exploratorio/README.md.

banda: corrida >= 2 cuerdas consecutivas del mismo color dentro de un grupo.
seriación: el patrón de colores de un grupo (>= 2 cuerdas) se repite, en el mismo orden, en otro grupo.
Índices: frac_banda (cuerdas en bandas / cuerdas con color), frac_seriado (grupos >= 2 con patrón repetido).
"""
import csv
import json
from collections import Counter
from pathlib import Path

import numpy as np

from quipu_huanuco.cargar import cargar_ficha, modelo_rojas

RAIZ = Path(__file__).resolve().parents[1]
SAL = RAIZ / "exploratorio" / "x11_resultados"
SAL.mkdir(parents=True, exist_ok=True)


def indices(f, grupos=None):
    gs = grupos or f.group_sizes
    ini = np.concatenate([[0], np.cumsum(gs)])
    en_banda, con_color, patrones = 0, 0, []
    for g in range(len(gs)):
        cols = f.colors[ini[g]:ini[g + 1]]
        con_color += sum(c is not None for c in cols)
        i = 0
        while i < len(cols):
            j = i
            while j + 1 < len(cols) and cols[j + 1] is not None and cols[j + 1] == cols[i]:
                j += 1
            if cols[i] is not None and j > i:
                en_banda += j - i + 1
            i = j + 1
        if len(cols) >= 2 and all(c is not None for c in cols):
            patrones.append(tuple(cols))
    cnt = Counter(patrones)
    seriados = sum(c for c in cnt.values() if c >= 2)
    return dict(frac_banda=round(en_banda / con_color, 3) if con_color else None,
                frac_seriado=round(seriados / len(patrones), 3) if patrones else None,
                grupos_ge2=len(patrones), colores=dict(Counter(c for c in f.colors if c)))


def main():
    mod = modelo_rojas()
    res = dict(modelo_rojas_grupos_fisicos=indices(mod),
               modelo_rojas_bloques_1_6_7_12_13_21=indices(mod, [6, 6, 9] + mod.group_sizes[2:]))
    top5 = ["QU0485#1", "QU0392#1", "QU0431#1", "QU0501#1", "QU0231#1"]
    corpus = []
    for x in csv.DictReader(open(RAIZ / "resultados_v2" / "fichas.csv")):
        if x["evaluable"] != "True":
            continue
        f = cargar_ficha(x["quipu_id"], int(x["record_index"]))
        d = indices(f)
        d.pop("colores")
        corpus.append(dict(ficha=x["ficha"], pasa=x["pasa_alguna"] == "True", **d))
    def resumen(sel):
        g = [c for c in corpus if sel(c) and c["frac_banda"] is not None]
        s = [c["frac_seriado"] for c in g if c["frac_seriado"] is not None]
        return dict(n=len(g), frac_banda_media=round(float(np.mean([c["frac_banda"] for c in g])), 3),
                    frac_seriado_media=round(float(np.mean(s)), 3) if s else None)
    res["corpus_evaluables"] = resumen(lambda c: True)
    res["pasan_v2"] = resumen(lambda c: c["pasa"])
    res["top5_embudo"] = {c["ficha"]: {k: c[k] for k in ("frac_banda", "frac_seriado", "grupos_ge2")}
                          for c in corpus if c["ficha"] in top5}
    (SAL / "resumen.json").write_text(json.dumps(res, indent=2, ensure_ascii=False))
    print(json.dumps(res, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
