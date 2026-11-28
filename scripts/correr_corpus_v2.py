"""Aplica la firma v2 (grilla de 9 variantes con búsqueda corregida) al corpus.

Uso: uv run python scripts/correr_corpus_v2.py [--n-perm 10000]
Salida: resultados_v2/ (fichas.csv, top.csv, corpus.json, nulos_que_pasan.npz, X_nulo.npy).
"""

from __future__ import annotations

import argparse
import csv
import json
import sqlite3
import subprocess
import time

import numpy as np

from quipu_huanuco.cargar import CORPUS, RAIZ, cargar_ficha, listar_fichas
from quipu_huanuco.firma_v2 import (N_PERM, SEMILLA, VARIANTES, detalle, min_p_calibrado,
                                    nivel_mas_estricto, nulo_grilla, p_variantes)
from quipu_huanuco.nulo import benjamini_hochberg

MIN_GRUPOS, MIN_CUERDAS = 4, 10
SALIDA = RAIZ / "resultados_v2"
ETQ = [f"{n}@{t:.2f}" for n, t in VARIANTES]


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--n-perm", type=int, default=N_PERM)
    args = ap.parse_args()
    N = args.n_perm
    SALIDA.mkdir(exist_ok=True)
    with sqlite3.connect(CORPUS) as con:
        meta = {q: (m or "", p or "") for q, m, p in
                con.execute("SELECT quipu_id, museum, provenance FROM quipu")}
    commit = subprocess.run(["git", "rev-parse", "HEAD"], capture_output=True, text=True,
                            cwd=RAIZ).stdout.strip()
    t0 = time.time()
    filas, nulos_guardar = [], {}
    X_obs = np.zeros(len(VARIANTES))
    X_nulo = np.zeros((len(VARIANTES), N))
    for quipu_id, rec in listar_fichas():
        f = cargar_ficha(quipu_id, rec)
        fila = dict(ficha=f.ficha_id, quipu_id=quipu_id, record_index=rec, n_cuerdas=f.n,
                    n_grupos=len(f.group_sizes), n_con_valor=int(f.available.sum()),
                    museo=meta[quipu_id][0], procedencia=meta[quipu_id][1])
        motivo = [m for m, c in ((f"<{MIN_GRUPOS} grupos", len(f.group_sizes) < MIN_GRUPOS),
                                 (f"<{MIN_CUERDAS} cuerdas", f.n < MIN_CUERDAS)) if c]
        fila["evaluable"] = not motivo
        fila["motivo_no_evaluable"] = "; ".join(motivo)
        if fila["evaluable"]:
            obs, nulo, nc = nulo_grilla(f, N)
            pv = p_variantes(obs, nulo)
            p_ficha, vmin = min_p_calibrado(obs, nulo)
            X_obs += obs > 0
            X_nulo += nulo > 0
            fila.update(n_candidatos=nc, pasa_alguna=bool((obs > 0).any()),
                        nivel=nivel_mas_estricto(obs) or "", p_ficha=p_ficha,
                        variante_min=ETQ[vmin] if (obs > 0).any() else "")
            for v, e in enumerate(ETQ):
                fila[f"s_{e}"] = round(float(obs[v]), 4)
                fila[f"p_{e}"] = round(float(pv[v]), 5)
                fila[f"pi_{e}"] = round(float((1 + np.sum(nulo[v] > 0)) / (N + 1)), 5)
            if (obs > 0).any():
                nulos_guardar[f.ficha_id] = nulo.astype(np.float32)
                det = detalle(f, vmin)
                if det:
                    fila.update({f"det_{k}": (" ".join(map(str, v)) if isinstance(v, list) else v)
                                 for k, v in det.items()})
        filas.append(fila)

    ev = [x for x in filas if x["evaluable"]]
    for x, q in zip(ev, benjamini_hochberg(np.array([x["p_ficha"] for x in ev]))):
        x["q_ficha"] = round(float(q), 5)
    p_global, v_global = min_p_calibrado(X_obs, X_nulo, positivo=False)
    p_por_variante = p_variantes(X_obs, X_nulo, positivo=False)

    # 1) persistir
    campos = list(dict.fromkeys(k for x in filas for k in x))
    with open(SALIDA / "fichas.csv", "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=campos)
        w.writeheader()
        w.writerows(filas)
    np.savez_compressed(SALIDA / "nulos_que_pasan.npz", **nulos_guardar)
    np.save(SALIDA / "X_nulo.npy", X_nulo.astype(np.int32))
    orden_nivel = {"N1": 0, "N2": 1, "N3": 2}
    top = sorted([x for x in ev if x["pasa_alguna"]],
                 key=lambda x: (x["p_ficha"], orden_nivel[x["nivel"]],
                                -float(x.get("det_puntaje") or 0), -x["n_con_valor"]))
    with open(SALIDA / "top.csv", "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=campos + ["q_ficha"], extrasaction="ignore")
        w.writeheader()
        w.writerows(top)
    resumen = dict(
        commit=commit, firma="v2", n_perm=N, semilla=SEMILLA, fichas_evaluables=len(ev),
        por_variante={e: dict(X=int(X_obs[v]), esperado=round(float(X_nulo[v].mean()), 2),
                              p=round(float(p_por_variante[v]), 5)) for v, e in enumerate(ETQ)},
        p_global_corregido=p_global, variante_global=ETQ[v_global],
        fichas_que_pasan_alguna=len(top),
        top10=[dict(ficha=x["ficha"], nivel=x["nivel"], variante=x["variante_min"],
                    p_ficha=x["p_ficha"], q=x["q_ficha"], puntaje=x.get("det_puntaje"),
                    procedencia=x["procedencia"]) for x in top[:10]],
        segundos=round(time.time() - t0, 1))
    (SALIDA / "corpus.json").write_text(json.dumps(resumen, indent=2, ensure_ascii=False))
    # 2) imprimir
    print(json.dumps(resumen, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
