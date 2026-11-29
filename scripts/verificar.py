"""X6: verificación de reproducibilidad. Recalcula en memoria los números clave y los compara con lo guardado.

No escribe en resultados/ ni en resultados_v2/. Uso: uv run python scripts/verificar.py [--rapido]
--rapido omite el checksum de los datos y el nulo de la v2 (solo verifica los observados).
"""
import argparse
import csv
import hashlib
import json
import subprocess
import sys
import zlib
from pathlib import Path

import numpy as np

RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ / "exploratorio"))
from e5_no_paralelas import nulo as nulo_e5  # noqa: E402
from e5_no_paralelas import puntajes_np  # noqa: E402

from quipu_huanuco.cargar import cargar_ficha, listar_fichas  # noqa: E402
from quipu_huanuco.firma import evaluar  # noqa: E402
from quipu_huanuco.firma_v2 import VARIANTES, estructura, min_p_calibrado, nulo_grilla  # noqa: E402

ETQ = [f"{n}@{t:.2f}" for n, t in VARIANTES]
MIN_GRUPOS, MIN_CUERDAS = 4, 10
filas = []


def chequeo(nombre, esperado, obtenido, ok=None):
    ok = (esperado == obtenido) if ok is None else ok
    filas.append((nombre, esperado, obtenido, "OK" if ok else "FALLA"))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--rapido", action="store_true")
    a = ap.parse_args()

    # 0. tests
    import shutil
    cmd = ["uv", "run", "pytest", "-q"] if shutil.which("uv") else [sys.executable, "-m", "pytest", "-q"]
    t = subprocess.run(cmd, cwd=RAIZ, capture_output=True, text=True)
    chequeo("pytest", "0 fallos", t.stdout.strip().splitlines()[-1], ok=t.returncode == 0)

    # 1. datos
    if not a.rapido:
        malos = 0
        for linea in open(RAIZ / "datos" / "corpus" / "SHA256SUMS"):
            h, ruta = linea.split(maxsplit=1)
            p = RAIZ / "datos" / "corpus" / ruta.strip()
            malos += hashlib.sha256(p.read_bytes()).hexdigest() != h
        chequeo("SHA256 del corpus", 0, malos)

    # 2. v1 y v2 observados (y nulo v2 si no es rápido)
    ev = []
    for q, r in listar_fichas():
        f = cargar_ficha(q, r)
        if len(f.group_sizes) >= MIN_GRUPOS and f.n >= MIN_CUERDAS:
            ev.append(f)
    v1 = json.load(open(RAIZ / "resultados" / "corpus.json"))
    chequeo("fichas evaluables", v1["fichas_evaluables"], len(ev))
    chequeo("v1: fichas que pasan", v1["fichas_que_pasan"], sum(evaluar(f).puntaje > 0 for f in ev))

    v2 = json.load(open(RAIZ / "resultados_v2" / "corpus.json"))
    X, XN = np.zeros(len(ETQ)), np.zeros((len(ETQ), 10_000))
    for f in ev:
        if a.rapido:
            from quipu_huanuco.firma_v2 import puntajes_grilla
            est = estructura(f.group_sizes)
            if est:
                X += puntajes_grilla(f.values[None, :], est)[:, 0] > 0
        else:
            obs, nu, _ = nulo_grilla(f)
            X += obs > 0
            XN += nu > 0
    for v, e in enumerate(ETQ):
        chequeo(f"v2 {e}: X", v2["por_variante"][e]["X"], int(X[v]))
        if not a.rapido:
            chequeo(f"v2 {e}: esperado", v2["por_variante"][e]["esperado"], round(float(XN[v].mean()), 2))
    if not a.rapido:
        p, _ = min_p_calibrado(X, XN, positivo=False)
        chequeo("v2 p global", round(v2["p_global_corregido"], 6), round(float(p), 6))

    # 3. embudo: p con nulo de grupos (E5) de los 6 primeros de E4b
    lista = list(csv.DictReader(open(RAIZ / "exploratorio" / "e4b_resultados" / "lista.csv")))
    lista.sort(key=lambda r: float(r["p_ficha_grupos"]))
    for r in lista[:6]:
        q, ri = r["ficha"].split("#")
        f = cargar_ficha(q, int(ri))
        est = estructura(f.group_sizes)
        obs = puntajes_np(f.values[None, :], est)[:, 0]
        nu = nulo_e5(f, 1000, "grupos", np.random.default_rng([20261128, 5, zlib.crc32(f.ficha_id.encode())]))
        p, _ = min_p_calibrado(obs, nu)
        chequeo(f"embudo {r['ficha']} p", round(float(r["p_ficha_grupos"]), 6), round(float(p), 6))

    # 4. firma v3 y detector integrado (X23)
    from quipu_huanuco.cargar import modelo_murra, modelo_rojas
    from quipu_huanuco.firma_v3 import nulo_grupos, p_valor, puntaje
    sys.path.insert(0, str(RAIZ / "exploratorio"))
    from x23_integrado import p_integrado

    r, m = modelo_rojas(), modelo_murra()
    chequeo("v3 control Rojas (forma)", 1.0, round(float(puntaje(r.values, r.group_sizes, W=[1.0])[0]), 4))
    chequeo("v3 control Murra (forma)", 0.9591, round(float(puntaje(m.values, m.group_sizes, W=[1.0])[0]), 4))
    v3 = json.load(open(RAIZ / "resultados_v3" / "resumen.json", encoding="utf-8"))
    con = sum(puntaje(f.values, f.group_sizes, W=[1.0])[0] > 0 for f in ev)
    chequeo("v3 fichas con candidato", v3["con_candidato"], int(con))
    for x in v3["v3_forma"]["top5"]:
        q, ri = x["ficha"].split("#")
        f = cargar_ficha(q, int(ri))
        obs = puntaje(f.values, f.group_sizes)
        pv = p_valor(obs, nulo_grupos(f, 1000))[3]                 # índice 3 = W 1.0 (forma pura)
        chequeo(f"v3-forma {x['ficha']} p", round(x["p"], 6), round(float(pv), 6))
    ruta23 = RAIZ / "exploratorio" / "x23_resultados" / "corpus.csv"
    if ruta23.exists():
        top23 = list(csv.DictReader(open(ruta23, encoding="utf-8")))[:5]
        for x in top23:
            q, ri = x["ficha"].split("#")
            f = cargar_ficha(q, int(ri))
            pv, _, _ = p_integrado(f, 1000, np.random.default_rng([20261128, 23, zlib.crc32(f.ficha_id.encode())]))
            chequeo(f"integrado {x['ficha']} p", round(float(x["p"]), 6), round(float(pv), 6))

    # 5. respuesta oficial: sin nudos = 0 (X29); mismos p con la misma semilla
    import quipu_huanuco.cargar as cg
    ruta29 = RAIZ / "exploratorio" / "x29_resultados" / "corpus.csv"
    if ruta29.exists():
        cg.usar_sin_nudos_cero()
        try:
            for x in list(csv.DictReader(open(ruta29, encoding="utf-8")))[:5]:
                q, ri = x["ficha"].split("#")
                f = cg.cargar_ficha(q, int(ri))
                pv, _, _ = p_integrado(f, 1000, np.random.default_rng([20261128, 23, zlib.crc32(f.ficha_id.encode())]))
                chequeo(f"oficial (sin nudos = 0) {x['ficha']} p", round(float(x["p"]), 6), round(float(pv), 6))
        finally:
            cg.usar_sin_nudos_cero(False)

    ancho = max(len(f[0]) for f in filas)
    for n, e, o, s in filas:
        print(f"{n:<{ancho}}  esperado={e!s:<12} obtenido={o!s:<12} {s}")
    fallas = sum(f[3] == "FALLA" for f in filas)
    print(f"\n{len(filas) - fallas}/{len(filas)} OK")
    sys.exit(1 if fallas else 0)


if __name__ == "__main__":
    main()
