import numpy as np

import quipu_huanuco.cargar as cg


def test_sin_nudos_cero_se_lee_como_0():
    filas = [(5, "available", "W", 1), (None, "no_knots", "W", 1), (None, "invalid_contribution", "W", 1)]
    try:
        cg.usar_sin_nudos_cero(False)
        f = cg._ficha_desde_filas("x#1", filas)
        assert np.isnan(f.values[1])
        cg.usar_sin_nudos_cero(True)
        f = cg._ficha_desde_filas("x#1", filas)
        assert f.values[1] == 0 and np.isnan(f.values[2])
    finally:
        cg.usar_sin_nudos_cero(False)
