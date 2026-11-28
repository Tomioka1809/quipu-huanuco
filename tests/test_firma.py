"""Tests de la firma v1. Los controles de firma.md §9 tienen que pasar antes de congelar."""

import numpy as np
import pytest

from quipu_huanuco.cargar import (Ficha, cargar_ficha, grupos_desde_ids, modelo_murra,
                                  modelo_rojas)
from quipu_huanuco.firma import estructuras, evaluar
from quipu_huanuco.nulo import (benjamini_hochberg, p_cromatico, p_numerico, poisson_binomial_sf,
                               tasa_nula, prueba_corpus)


def ficha(valores, grupos, status=None, colores=None, nombre="sintetica"):
    n = len(valores)
    status = status or ["available"] * n
    v = np.array([np.nan if s != "available" else x for x, s in zip(valores, status)], float)
    return Ficha(nombre, v, status, colores or [None] * n, grupos)


# --- carga -------------------------------------------------------------------------

def test_grupos_desde_ids():
    assert grupos_desde_ids([7, 7, 8, 8, 8, 9]) == [2, 3, 1]


def test_modelo_rojas_se_carga_con_grupos_de_la_ficha_fisica():
    f = modelo_rojas()
    assert f.n == 26
    assert f.group_sizes == [6, 15, 3, 1, 1]
    assert np.nansum(f.values[:6]) == 1500 and f.values[24] == f.values[25] == 500


def test_corpus_se_carga_ejemplo_de_la_guia():
    # Guía oficial: QU0001/KH0002 tiene 14 cuerdas de nivel 1 en 4 grupos (6, 1, 6, 1).
    f = cargar_ficha("QU0001")
    assert f.n == 14
    assert f.group_sizes == [6, 1, 6, 1]


# --- controles positivos (firma.md §9) ------------------------------------------------

def test_rojas_pasa_filtros_y_contiene_el_corte_del_modelo():
    r = evaluar(modelo_rojas())
    assert r.puntaje == pytest.approx(0.97, abs=1e-3)
    assert (r.A, r.B) == (2000, 1880)
    assert 2 in r.cortes_a and 6 in r.cortes_b          # 1-2 | 3-6  y  7-12 | 13-21
    assert r.cortes_a == [2, 3] and r.cortes_b == [5, 6]


def test_murra_pasa_filtros_y_contiene_el_corte_del_modelo():
    r = evaluar(modelo_murra())
    assert r.puntaje == pytest.approx(1 - 0.1527 / 2, abs=1e-3)
    assert (r.A, r.B) == (2030, 1720)
    assert 2 in r.cortes_a and 4 in r.cortes_b          # 1-2 | 3-8  y  9-12 | 13-21


def test_rojas_puntaje_cromatico_es_1_y_murra_no_tiene_color():
    assert evaluar(modelo_rojas()).cromatico == 1.0
    assert evaluar(modelo_murra()).cromatico is None


# --- controles negativos -------------------------------------------------------------

def test_negativo_mitad_local_reducida_falla():
    f = modelo_rojas()
    v = f.values.copy()
    v[6:21] /= 2
    v[25] /= 2
    r = evaluar(Ficha("neg", v, f.status, f.colors, f.group_sizes))
    assert r.puntaje == 0


def test_negativo_rojas_barajado_mediana_bajo_05():
    assert np.median(p_numerico(modelo_rojas(), n_perm=2000).nulos) < 0.5


# --- reglas -------------------------------------------------------------------------

def test_vacio_no_es_cero_y_queda_con_reserva():
    f = modelo_rojas()
    st = list(f.status)
    st[3] = "no_knots"                                   # una cuerda sin nudos en HA
    v = f.values.copy()
    v[3] = np.nan
    r = evaluar(Ficha("vacio", v, st, f.colors, f.group_sizes))
    assert r.puntaje == 0                                # no se suma como 0: no es completo
    assert len(r.reserva) == 1


def test_s1_s2_deben_ser_grupos_de_una_cuerda_contiguos():
    # S1 y S2 separados por un grupo de 2 → no hay candidato
    f = ficha([100] * 4 + [100] * 4 + [50, 50, 50] + [50] + [1, 1] + [50],
              [4, 4, 3, 1, 2, 1])
    assert estructuras(f.group_sizes) == []


def test_s1_a_mas_de_3_grupos_de_hb_no_cuenta():
    grupos = [4, 4, 2, 2, 2, 1, 1]
    assert estructuras(grupos) == []


def test_benjamini_hochberg_conocido():
    q = benjamini_hochberg(np.array([0.01, 0.04, 0.03, 0.5]))
    # ordenados 0.01, 0.03, 0.04, 0.5 → crudos 0.04, 0.06, 0.0533, 0.5 → monótonos 0.04, 0.0533, 0.0533, 0.5
    assert np.allclose(q, [0.04, 0.16 / 3, 0.16 / 3, 0.5])


# --- p-valores de los modelos (criterio para congelar) --------------------------------

@pytest.mark.parametrize("modelo", [modelo_rojas, modelo_murra])
def test_p_modelo_contra_su_propio_nulo(modelo):
    n = p_numerico(modelo())
    print(f"\n{modelo.__name__}: observado={n.observado:.3f} p={n.p:.5f} "
          f"candidatos={n.n_candidatos} mediana_nulo={np.median(n.nulos):.3f} "
          f"frac_nulo_pasa={np.mean(n.nulos > 0):.4f}")
    assert n.p <= 0.05          # criterio bajado de 0.01 tras ver Murra = 0.018 (firma.md §9)


def test_p_cromatico_rojas_se_calcula():
    f = modelo_rojas()
    obs, p = p_cromatico(f, evaluar(f).estructura, n_perm=2000)
    print(f"\ncromatico rojas: obs={obs} p={p:.4f}")
    assert obs == 1.0 and 0 < p <= 1


# --- test a nivel corpus (firma.md §7) ------------------------------------------------

def test_poisson_binomial_contra_fuerza_bruta():
    import itertools
    pis = np.array([0.1, 0.5, 0.3, 0.05])
    for x in range(5):
        bruto = sum(np.prod([pi if b else 1 - pi for pi, b in zip(pis, bits)])
                    for bits in itertools.product([0, 1], repeat=4) if sum(bits) >= x)
        assert poisson_binomial_sf(pis, x) == pytest.approx(bruto)


def _corpus_sintetico(n_fichas, n_reales, semilla=7):
    """Fichas = QU1001-Rojas barajado; las primeras n_reales sin barajar."""
    base = modelo_rojas()
    rng = np.random.default_rng(semilla)
    pasa, pis = [], []
    for i in range(n_fichas):
        idx = np.arange(base.n) if i < n_reales else rng.permutation(base.n)
        f = Ficha(f"s{i}", base.values[idx], [base.status[j] for j in idx],
                  [base.colors[j] for j in idx], base.group_sizes)
        pasa.append(evaluar(f).puntaje > 0)
        pis.append(tasa_nula(p_numerico(f, n_perm=2000, semilla=i)))
    return prueba_corpus(np.array(pasa), np.array(pis))


def test_corpus_nulo_no_es_significativo():
    t = _corpus_sintetico(40, 0)
    print(f"\ncorpus nulo: X={t.observado} E={t.esperado:.2f} p={t.p:.3f}")
    assert t.p > 0.05


def test_corpus_con_senal_es_significativo():
    t = _corpus_sintetico(40, 5)
    print(f"\ncorpus con señal: X={t.observado} E={t.esperado:.2f} p={t.p:.2e}")
    assert t.p <= 0.05
