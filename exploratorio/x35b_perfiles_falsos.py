"""X35b (posterior a X35, exploratorio): ¿el exceso de X35 es del perfil local o de cualquier perfil?
Se repite el corpus de X35 con 30 perfiles falsos (el perfil de Rojas y el de Murra con el mismo reordenamiento al azar
de sus seis categorías), 300 permutaciones por ficha."""
import csv
import json
import zlib
from pathlib import Path

import numpy as np

from quipu_huanuco.cargar import cargar_ficha, modelo_murra, modelo_rojas
from x34_x35_familias_local import perfil, p_local

RAIZ = Path(__file__).resolve().parents[1]
SEM = 20261128


def main():
    ev = [x for x in csv.DictReader(open(RAIZ / "resultados_v2" / "fichas.csv")) if x["evaluable"] == "True"]
    con = {x["ficha"] for x in csv.DictReader(open(RAIZ / "exploratorio" / "x34_x35_resultados" / "x35_corpus.csv"))}
    fichas = [cargar_ficha(x["quipu_id"], int(x["record_index"])) for x in ev if x["ficha"] in con]
    T0 = np.array([perfil(modelo_rojas(), "rojas"), perfil(modelo_murra(), "murra")])
    T0 = T0 / T0.sum(1, keepdims=True)
    rng = np.random.default_rng([SEM, 311])
    def corre(T, tag):
        return sum(p_local(f, T, np.random.default_rng([SEM, 311, tag, zlib.crc32(f.ficha_id.encode())]), 300)[0] <= 0.05
                   for f in fichas)
    real = corre(T0, 0)
    falsos = []
    for i in range(30):
        pm = rng.permutation(6)
        while (pm == np.arange(6)).all():
            pm = rng.permutation(6)
        falsos.append(dict(orden=pm.tolist(), p_le_005=corre(T0[:, pm], i + 1)))
        print(i, falsos[-1], flush=True)
    k = [x["p_le_005"] for x in falsos]
    res = dict(fichas=len(fichas), real=real, falsos_media=round(float(np.mean(k)), 1), falsos_min=min(k), falsos_max=max(k),
               puesto_real=int(1 + sum(x >= real for x in k)), de=31, falsos=falsos)
    (RAIZ / "exploratorio" / "x34_x35_resultados" / "x35b_perfiles_falsos.json").write_text(json.dumps(res, indent=2))
    print(json.dumps({k_: v for k_, v in res.items() if k_ != "falsos"}, indent=2))


if __name__ == "__main__":
    main()
