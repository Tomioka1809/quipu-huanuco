"""Aplica la firma v1 congelada a todo el corpus y guarda los resultados en resultados/.

Uso: uv run python scripts/correr_corpus.py [--n-perm 10000]

Guarda primero en disco y después imprime (estadísticos suficientes para recalcular
cualquier métrica sin volver a correr las permutaciones).
"""

from __future__ import annotations

import argparse
import csv
import json
import sqlite3
import subprocess
import time
from pathlib import Path

import numpy as np

from quipu_huanuco.cargar import CORPUS, RAIZ, cargar_ficha, listar_fichas
from quipu_huanuco.firma import evaluar
from quipu_huanuco.nulo import (N_PERM, SEMILLA, benjamini_hochberg, p_cromatico, p_numerico,
                                prueba_corpus, tasa_nula)

MIN_GRUPOS, MIN_CUERDAS = 4, 10       # firma.md §10
SALIDA = RAIZ / "resultados"


def metadatos() -> dict[str, tuple[str, str]]:
    with sqlite3.connect(CORPUS) as con:
        return {q: (m or "", p or "") for q, m, p in
                con.execute("SELECT quipu_id, museum, provenance FROM quipu")}


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--n-perm", type=int, default=N_PERM)
    args = ap.parse_args()
    SALIDA.mkdir(exist_ok=True)
    meta = metadatos()
    commit = subprocess.run(["git", "rev-parse", "HEAD"], capture_output=True, text=True,
                            cwd=RAIZ).stdout.strip()
    filas, nulos = [], {}
    t0 = time.time()
    for quipu_id, rec in listar_fichas():
        f = cargar_ficha(quipu_id, rec)
        fila = dict(ficha=f.ficha_id, quipu_id=quipu_id, record_index=rec, n_cuerdas=f.n,
                    n_grupos=len(f.group_sizes), n_con_valor=int(f.available.sum()),
                    museo=meta[quipu_id][0], procedencia=meta[quipu_id][1])
        motivo = []
        if len(f.group_sizes) < MIN_GRUPOS:
            motivo.append(f"<{MIN_GRUPOS} grupos")
        if f.n < MIN_CUERDAS:
            motivo.append(f"<{MIN_CUERDAS} cuerdas")
        fila["evaluable"] = not motivo
        fila["motivo_no_evaluable"] = "; ".join(motivo)
        if fila["evaluable"]:
            r = evaluar(f)
            n = p_numerico(f, n_perm=args.n_perm)
            fila.update(n_candidatos=r.n_candidatos, pasa=r.puntaje > 0, puntaje=r.puntaje,
                        A=r.A, B=r.B, d=r.d, e=r.e,
                        cortes_a=" ".join(map(str, r.cortes_a)),
                        cortes_b=" ".join(map(str, r.cortes_b)),
                        grupos=" ".join(map(str, r.estructura.grupos)) if r.estructura else "",
                        p=n.p, pi=tasa_nula(n), n_nulo_pasa=int(np.sum(n.nulos > 0)),
                        cromatico=r.cromatico, n_reserva=len(r.reserva))
            if r.estructura is not None:
                fila["p_color"] = p_cromatico(f, r.estructura, n_perm=args.n_perm)[1]
            if n.n_candidatos:
                nulos[f.ficha_id] = n.nulos.astype(np.float32)
        filas.append(fila)

    ev = [x for x in filas if x["evaluable"]]
    q = benjamini_hochberg(np.array([x["p"] for x in ev]))
    for x, qi in zip(ev, q):
        x["q"] = float(qi)
    pc = prueba_corpus(np.array([x["pasa"] for x in ev]), np.array([x["pi"] for x in ev]))

    # 1) persistir
    campos = list(dict.fromkeys(k for x in filas for k in x))
    with open(SALIDA / "fichas.csv", "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=campos)
        w.writeheader()
        w.writerows(filas)
    np.savez_compressed(SALIDA / "nulos.npz", **nulos)
    resumen = dict(commit=commit, firma="v1", n_perm=args.n_perm, semilla=SEMILLA,
                   fichas_total=len(filas), fichas_evaluables=len(ev),
                   fichas_que_pasan=pc.observado, esperado_nulo=pc.esperado,
                   razon=pc.observado / pc.esperado if pc.esperado else None,
                   p_corpus=pc.p, segundos=round(time.time() - t0, 1))
    (SALIDA / "corpus.json").write_text(json.dumps(resumen, indent=2, ensure_ascii=False))

    # 2) imprimir
    print(json.dumps(resumen, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
