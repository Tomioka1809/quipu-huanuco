"""Controles de la firma v2 (firma_v2.md §6). Deben pasar antes del tag firma-v2."""

import numpy as np
import pytest

from quipu_huanuco.cargar import Ficha, modelo_murra, modelo_rojas
from quipu_huanuco.firma import evaluar
from quipu_huanuco.firma_v2 import (TOLS, estructura, min_p_calibrado, nulo_grilla,
                                    puntajes_grilla, vi)


def obs(f):
    return puntajes_grilla(f.values[None, :], estructura(f.group_sizes))[:, 0]


def test_rojas_pasa_los_tres_niveles_con_t_010():
    o = obs(modelo_rojas())
    for n in ("N1", "N2", "N3"):
        assert o[vi(n, 0.10)] > 0, n
    assert o[vi("N1", 0.10)] == pytest.approx(0.97, abs=1e-3)
    assert o[vi("N3", 0.10)] == pytest.approx(1 - 120 / 1500, abs=1e-3)


def test_n1_coincide_con_v1():
    for f in (modelo_rojas(), modelo_murra()):
        assert obs(f)[vi("N1", 0.20)] == pytest.approx(evaluar(f).puntaje)


def test_rojas_agrupacion_alternativa_falla_n1_y_pasa_n2():
    o = obs(modelo_rojas(grupos=[6, 15, 5]))
    assert all(o[vi("N1", t)] == 0 for t in TOLS)
    assert o[vi("N2", 0.10)] == pytest.approx(0.97, abs=1e-3)


def test_murra_controles():
    o = obs(modelo_murra())
    assert o[vi("N1", 0.10)] == 0 and o[vi("N2", 0.10)] == 0
    assert o[vi("N1", 0.20)] > 0 and o[vi("N2", 0.20)] > 0
    assert o[vi("N3", 0.20)] == 0 and o[vi("N3", 0.30)] > 0


@pytest.mark.parametrize("f", [modelo_rojas(), modelo_rojas(grupos=[6, 15, 5]), modelo_murra()],
                         ids=["rojas", "rojas_22-26", "murra"])
def test_p_ficha_corregido_por_la_grilla(f):
    o, nulo, nc = nulo_grilla(f)
    p, v = min_p_calibrado(o, nulo)
    print(f"\n{f.ficha_id} {f.group_sizes}: p_ficha={p:.4f} variante={v} candidatos={nc}")
    assert p <= 0.05


def _corpus(n_fichas, n_reales):
    base = modelo_rojas()
    rng = np.random.default_rng(11)
    O, X = [], None
    for i in range(n_fichas):
        idx = np.arange(base.n) if i < n_reales else rng.permutation(base.n)
        f = Ficha(f"s{i}", base.values[idx], [base.status[j] for j in idx],
                  [base.colors[j] for j in idx], base.group_sizes)
        o, nulo, _ = nulo_grilla(f, n_perm=2000)
        O.append(o > 0)
        X = (nulo > 0).astype(int) if X is None else X + (nulo > 0)
    return min_p_calibrado(np.sum(O, axis=0).astype(float), X.astype(float), positivo=False)


def test_corpus_nulo_grilla():
    p, v = _corpus(40, 0)
    print(f"\ncorpus nulo grilla: p_global={p:.3f} (variante {v})")
    assert p > 0.05


def test_corpus_senal_grilla():
    p, v = _corpus(40, 5)
    print(f"\ncorpus señal grilla: p_global={p:.4f} (variante {v})")
    assert p <= 0.05


def test_detalle_rojas_n1():
    from quipu_huanuco.firma_v2 import detalle
    d = detalle(modelo_rojas(), vi("N1", 0.10))
    assert d["HA"] == "1-6" and d["HB"] == "7-21" and (d["S1"], d["S2"]) == (25, 26)
    assert d["cortes_a"] == [2, 3] and d["cortes_b"] == [5, 6]
