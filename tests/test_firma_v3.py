"""Controles de la firma v3 (firma_v3.md §5)."""

import numpy as np

from quipu_huanuco.cargar import Ficha, modelo_murra, modelo_rojas
from quipu_huanuco.firma_v3 import no_paralelo, puntaje


def test_rojas_perfecto():
    r = modelo_rojas()
    s, d = puntaje(r.values, r.group_sizes, detalle=True)
    assert s[0] >= 0.95
    assert d.sumas == (800, 700, 800, 580, 500, 500)
    assert d.pos["S1"] == 25 and d.pos["S2"] == 26


def test_rojas_22_26_juntos():
    r = modelo_rojas(grupos=[6, 15, 5])
    assert puntaje(r.values, r.group_sizes)[0] >= 0.95


def test_murra():
    m = modelo_murra()
    assert puntaje(m.values, m.group_sizes)[0] >= 0.80


def test_mitades_copiadas_excluidas():
    v = np.array([60, 40, 10, 10, 60, 40, 10, 10, 1, 5, 5, 1, 1], float)
    f = Ficha("copia", v, ["available"] * len(v), [None] * len(v), [4, 4, 2, 1, 1, 1])
    assert not no_paralelo(v[:4], v[4:8])
    assert puntaje(f.values, f.group_sizes)[0] == 0


def test_vacio_no_es_cero():
    r = modelo_rojas()
    v = r.values.copy()
    v[3] = np.nan
    assert puntaje(v, r.group_sizes)[0] < 0.95
