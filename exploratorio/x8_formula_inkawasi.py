"""X8: ¿los totales de los candidatos de Incahuasi son la fórmula de Inkawasi (Urton y Chu)?

Pre-registro en exploratorio/README.md (Ronda 2). Fórmula: grupo de >= 3 cuerdas, todas con valor, con
primera = suma(resto), exacto. Número fijo = la segunda cuerda de esos grupos.
"""
import csv
import json
from collections import Counter
from pathlib import Path

import numpy as np

from quipu_huanuco.cargar import cargar_ficha

RAIZ = Path(__file__).resolve().parents[1]
SAL = RAIZ / "exploratorio" / "x8_resultados"
SAL.mkdir(parents=True, exist_ok=True)


def grupos(f):
    ini = np.concatenate([[0], np.cumsum(f.group_sizes)])
    return [(int(ini[g]), int(ini[g + 1])) for g in range(len(f.group_sizes))]


def es_formula(v):
    return len(v) >= 3 and not np.isnan(v).any() and v[0] > 0 and v[0] == v[1:].sum()


def main():
    fichas = list(csv.DictReader(open(RAIZ / "resultados_v2" / "fichas.csv")))
    por_sitio = {}  # sitio -> [n grupos >=3 completos, n con fórmula]
    fijos_inc, fijos_resto = Counter(), Counter()
    formula_por_ficha = {}
    for x in fichas:
        if int(x["n_cuerdas"]) == 0:
            continue
        f = cargar_ficha(x["quipu_id"], int(x["record_index"]))
        sitio = "Incahuasi" if x["procedencia"] == "Incahuasi" else "resto"
        tot, n_f, idx_f = 0, 0, []
        for a, b in grupos(f):
            v = f.values[a:b]
            if len(v) >= 3 and not np.isnan(v).any():
                tot += 1
                if es_formula(v):
                    n_f += 1
                    idx_f.append((a, b))
                    (fijos_inc if sitio == "Incahuasi" else fijos_resto)[float(v[1])] += 1
        s = por_sitio.setdefault(sitio, [0, 0, 0, 0])  # grupos, con fórmula, fichas, fichas con fórmula
        s[0] += tot
        s[1] += n_f
        s[2] += 1
        s[3] += n_f > 0
        formula_por_ficha[x["ficha"]] = idx_f

    F = sorted(v for v, c in fijos_inc.items() if c >= 5)

    # candidatos: lista E4b (50) con sus totales
    cands = []
    for r in csv.DictReader(open(RAIZ / "exploratorio" / "e4b_resultados" / "lista.csv")):
        if not r["det_S1"]:
            continue
        s1, s2 = int(r["det_S1"]) - 1, int(r["det_S2"]) - 1  # det_ es 1-based
        v1, v2 = float(r["det_valS1"]), float(r["det_valS2"])
        q, ri = r["ficha"].split("#")
        f = cargar_ficha(q, int(ri))
        assert f.values[s1] == v1 and f.values[s2] == v2, r["ficha"]
        idx_f = formula_por_ficha.get(r["ficha"], [])
        en_formula = [any(a <= s < b for a, b in idx_f) for s in (s1, s2)]
        a_ = v1 in F and v2 in F
        b_ = len(idx_f) > 0
        cands.append(dict(
            ficha=r["ficha"], procedencia=r["procedencia"], p_grupos=round(float(r["p_ficha_grupos"]), 4),
            S1=v1, S2=v2, totales_en_F=a_, grupos_formula_en_ficha=len(idx_f),
            S1_en_grupo_formula=en_formula[0], S2_en_grupo_formula=en_formula[1],
            posible_formula_inkawasi=a_ and b_))
    cands.sort(key=lambda c: c["p_grupos"])

    res = dict(
        tasa_formula={k: dict(grupos_completos_ge3=v[0], con_formula=v[1],
                              tasa=round(v[1] / v[0], 4) if v[0] else None,
                              fichas=v[2], fichas_con_formula=v[3]) for k, v in por_sitio.items()},
        fijos_incahuasi_top=fijos_inc.most_common(15),
        fijos_resto_top=fijos_resto.most_common(15),
        F=F,
        top5_embudo=[c for c in cands[:6]],
        candidatos_marcados=[c["ficha"] for c in cands if c["posible_formula_inkawasi"]],
    )
    with open(SAL / "candidatos.csv", "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(cands[0]))
        w.writeheader()
        w.writerows(cands)
    (SAL / "resumen.json").write_text(json.dumps(res, indent=2, ensure_ascii=False))
    print(json.dumps(res, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
