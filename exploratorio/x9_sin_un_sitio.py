"""X9: conteo a nivel corpus excluyendo un sitio a la vez. Pre-registro en exploratorio/README.md.

Recalcula los nulos por ficha con las MISMAS semillas que la v2 (nulo de cuerdas, 10 000) y que E5 (nulo de
grupos, mitades no paralelas, 1000). Control: con todas las fichas debe reproducir los p globales publicados.
"""
import csv
import json
import sys
import zlib
from collections import Counter
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from e5_no_paralelas import nulo as nulo_e5  # noqa: E402
from e5_no_paralelas import ETQ, puntajes_np  # noqa: E402

from quipu_huanuco.cargar import cargar_ficha  # noqa: E402
from quipu_huanuco.firma_v2 import estructura, min_p_calibrado, nulo_grilla  # noqa: E402

RAIZ = Path(__file__).resolve().parents[1]
SAL = RAIZ / "exploratorio" / "x9_resultados"
SAL.mkdir(parents=True, exist_ok=True)


def main():
    ev = [x for x in csv.DictReader(open(RAIZ / "resultados_v2" / "fichas.csv")) if x["evaluable"] == "True"]
    sitio = [x["procedencia"] or "(desconocida)" for x in ev]
    O2, N2, O5, N5 = [], [], [], []
    for x in ev:
        f = cargar_ficha(x["quipu_id"], int(x["record_index"]))
        obs, nu, _ = nulo_grilla(f)
        O2.append(obs > 0)
        N2.append(nu > 0)
        est = estructura(f.group_sizes)
        o5 = puntajes_np(f.values[None, :], est)[:, 0] if est else np.zeros(len(ETQ))
        rng = np.random.default_rng([20261128, 5, zlib.crc32(f.ficha_id.encode())])
        n5 = nulo_e5(f, 1000, "grupos", rng)
        O5.append(o5 > 0)
        N5.append(n5 > 0)
    O2, O5 = np.array(O2), np.array(O5)
    N2 = np.array(N2, dtype=bool)  # fichas × 9 × 10000
    N5 = np.array(N5, dtype=bool)
    sitio = np.array(sitio)

    def prueba(mask, O, N):
        X = O[mask].sum(axis=0).astype(float)
        XN = N[mask].sum(axis=0).astype(float)
        p, v = min_p_calibrado(X, XN, positivo=False)
        return dict(fichas=int(mask.sum()), p_global=round(float(p), 4), variante=ETQ[v],
                    X=int(X[v]), esperado=round(float(XN[v].mean()), 2))

    todos = np.ones(len(ev), bool)
    res = dict(control_todas=dict(v2_cuerdas=prueba(todos, O2, N2), e5_grupos=prueba(todos, O5, N5)),
               publicado=dict(v2_cuerdas=json.load(open(RAIZ / "resultados_v2" / "corpus.json"))["p_global_corregido"],
                              e5_grupos=json.load(open(RAIZ / "exploratorio" / "e5_resultados" /
                                                       "resumen_grupos.json"))["p_global"]),
               sin_sitio={})
    for s, n in Counter(sitio).most_common():
        if n < 10:
            continue
        m = sitio != s
        res["sin_sitio"][f"{s} ({n})"] = dict(v2_cuerdas=prueba(m, O2, N2), e5_grupos=prueba(m, O5, N5))
    (SAL / "resumen.json").write_text(json.dumps(res, indent=2, ensure_ascii=False))
    print(json.dumps(res, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
