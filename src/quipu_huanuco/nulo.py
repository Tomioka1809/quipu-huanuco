"""Test nulo por permutaciones (firma.md §7) y corrección de Benjamini-Hochberg."""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np

from .cargar import Ficha
from .firma import Estructura, estructuras, evaluar, mejor_puntaje, puntaje_cromatico

N_PERM = 10_000
SEMILLA = 20261127
LOTE = 500


@dataclass
class Nulo:
    observado: float
    p: float
    nulos: np.ndarray       # puntaje máximo de cada permutación
    n_candidatos: int


def permutaciones(n: int, P: int, rng: np.random.Generator) -> np.ndarray:
    """P permutaciones independientes de range(n), como matriz (P × n)."""
    return np.argsort(rng.random((P, n)), axis=1)


def p_numerico(f: Ficha, n_perm: int = N_PERM, semilla: int = SEMILLA) -> Nulo:
    """Baraja cuerdas completas (valor + estado viajan juntos; grupos fijos) y repite la búsqueda."""
    rng = np.random.default_rng(semilla)
    ests = estructuras(f.group_sizes)
    obs = evaluar(f).puntaje
    nulos = np.empty(n_perm)
    for i in range(0, n_perm, LOTE):
        P = min(LOTE, n_perm - i)
        idx = permutaciones(f.n, P, rng)
        nulos[i:i + P] = mejor_puntaje(f.values[idx], ests)
    p = (1 + np.sum(nulos >= obs - 1e-12)) / (n_perm + 1) if obs > 0 else 1.0
    return Nulo(obs, float(p), nulos, len(ests))


def p_cromatico(f: Ficha, est: Estructura, n_perm: int = N_PERM,
                semilla: int = SEMILLA) -> tuple[float | None, float | None]:
    """Baraja solo los colores (valores fijos) y recalcula el puntaje cromático del mismo candidato."""
    obs = puntaje_cromatico(f.colors, est)
    if obs is None:
        return None, None
    rng = np.random.default_rng(semilla)
    colores = np.array(f.colors, dtype=object)
    ge = 0
    for _ in range(n_perm):
        c = puntaje_cromatico(list(colores[rng.permutation(f.n)]), est)
        ge += c is not None and c >= obs
    return obs, (1 + ge) / (n_perm + 1)


def tasa_nula(n: Nulo) -> float:
    """πᵢ (§7): fracción conservadora de permutaciones que pasan F1-F5. 0 si no hay candidatos."""
    if n.n_candidatos == 0:
        return 0.0
    return (1 + int(np.sum(n.nulos > 0))) / (len(n.nulos) + 1)


def poisson_binomial_sf(pis: np.ndarray, x: int) -> float:
    """P(X ≥ x) para X = suma de Bernoulli(πᵢ) independientes (programación dinámica exacta)."""
    dist = np.zeros(len(pis) + 1)
    dist[0] = 1.0
    for k, pi in enumerate(pis, start=1):
        dist[1:k + 1] = dist[1:k + 1] * (1 - pi) + dist[0:k] * pi
        dist[0] *= 1 - pi
    return float(dist[x:].sum())


@dataclass
class PruebaCorpus:
    m: int              # fichas evaluables
    observado: int      # X: fichas que pasan
    esperado: float     # E = Σπᵢ
    p: float            # P(X ≥ observado)


def prueba_corpus(pasa: np.ndarray, pis: np.ndarray) -> PruebaCorpus:
    """Test a nivel corpus (§7): ¿pasan más fichas de las que el azar explicaría?"""
    x = int(np.sum(pasa))
    return PruebaCorpus(len(pis), x, float(np.sum(pis)), poisson_binomial_sf(np.asarray(pis), x))


def benjamini_hochberg(p: np.ndarray) -> np.ndarray:
    """Valores q de Benjamini-Hochberg."""
    p = np.asarray(p, dtype=float)
    m = len(p)
    orden = np.argsort(p)
    q = p[orden] * m / np.arange(1, m + 1)
    q = np.minimum.accumulate(q[::-1])[::-1]
    out = np.empty(m)
    out[orden] = np.minimum(q, 1.0)
    return out
