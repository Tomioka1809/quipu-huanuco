"""Detector de la firma v1 (firma.md §4-§6).

Todo se calcula vectorizado sobre una matriz de valores (P × n) para que el
mismo código sirva para la ficha observada (P = 1) y para las permutaciones del
test nulo (firma.md §7): la búsqueda que se hace en el nulo es exactamente la
misma que en lo observado.
"""

from __future__ import annotations

from dataclasses import dataclass, field

import numpy as np

from .cargar import Ficha

# Umbrales congelados en firma.md
MIN_CUERDAS_MITAD = 4      # F1
MIN_CUERDAS_BLOQUE = 2     # F3
MAX_SALTO_S1 = 3           # F2: S1 entre los 3 grupos siguientes a HB
MAX_D = 0.20               # F4
MAX_E = 0.20               # F5


@dataclass(frozen=True)
class Estructura:
    """Posiciones de un candidato: HA = [a0, a1), HB = [b0, b1), S1, S2 (índices de cuerda)."""

    a0: int
    a1: int
    b0: int
    b1: int
    s1: int
    s2: int
    grupos: tuple[int, int, int, int]  # índices de grupo (HA, HB, S1, S2)


def estructuras(group_sizes: list[int]) -> list[Estructura]:
    """Candidatos posibles según F1 y F2. Solo dependen de los grupos, no de los valores."""
    inicio = np.concatenate([[0], np.cumsum(group_sizes)]).astype(int)
    G = len(group_sizes)
    out = []
    for ha in range(G - 1):
        hb = ha + 1
        if group_sizes[ha] < MIN_CUERDAS_MITAD or group_sizes[hb] < MIN_CUERDAS_MITAD:
            continue
        for s1 in range(hb + 1, min(hb + MAX_SALTO_S1, G - 2) + 1):
            s2 = s1 + 1
            if group_sizes[s1] == 1 and group_sizes[s2] == 1:
                out.append(Estructura(int(inicio[ha]), int(inicio[ha + 1]),
                                      int(inicio[hb]), int(inicio[hb + 1]),
                                      int(inicio[s1]), int(inicio[s2]),
                                      (ha, hb, s1, s2)))
    return out


def _cortes_validos(H: np.ndarray, S: np.ndarray) -> np.ndarray:
    """Matriz (P × K) de cortes válidos (F3): bloque1 > bloque2 > S, bloques ≥ 2 cuerdas.

    La columna j corresponde al corte k = j + MIN_CUERDAS_BLOQUE.
    """
    n = H.shape[1]
    pref = np.cumsum(H, axis=1)
    total = pref[:, -1:]
    ks = np.arange(MIN_CUERDAS_BLOQUE, n - MIN_CUERDAS_BLOQUE + 1)
    b1 = pref[:, ks - 1]
    b2 = total - b1
    with np.errstate(invalid="ignore"):
        return (b1 > b2) & (b2 > S[:, None])


def _rel(x: np.ndarray, y: np.ndarray) -> np.ndarray:
    """|x − y| / max(x, y); 1 (falla) si el máximo es 0."""
    m = np.maximum(x, y)
    with np.errstate(invalid="ignore", divide="ignore"):
        r = np.abs(x - y) / m
    return np.where(m > 0, r, 1.0)


def puntajes(V: np.ndarray, est: Estructura) -> tuple[np.ndarray, dict]:
    """Puntaje numérico de un candidato para cada fila de V (P × n). NaN = vacío.

    Devuelve (puntaje, detalle). puntaje = 1 − (d+e)/2 si pasa F3-F5 y está completo, si no 0.
    """
    HA, HB = V[:, est.a0:est.a1], V[:, est.b0:est.b1]
    S1, S2 = V[:, est.s1], V[:, est.s2]
    completo = ~(np.isnan(HA).any(1) | np.isnan(HB).any(1) | np.isnan(S1) | np.isnan(S2))
    A = HA.sum(1) + S1
    B = HB.sum(1) + S2
    d = _rel(A, B)
    e = _rel(S1, S2)
    cortes_a = _cortes_validos(HA, S1)
    cortes_b = _cortes_validos(HB, S2)
    with np.errstate(invalid="ignore"):
        pasa = completo & cortes_a.any(1) & cortes_b.any(1) & (d <= MAX_D) & (e <= MAX_E)
    puntaje = np.where(pasa, 1 - (d + e) / 2, 0.0)
    return puntaje, dict(A=A, B=B, d=d, e=e, completo=completo, pasa=pasa,
                         cortes_a=cortes_a, cortes_b=cortes_b)


def mejor_puntaje(V: np.ndarray, ests: list[Estructura]) -> np.ndarray:
    """Máximo sobre todos los candidatos, por fila (0 si ninguno pasa)."""
    if not ests:
        return np.zeros(V.shape[0])
    return np.max(np.stack([puntajes(V, e)[0] for e in ests]), axis=0)


# --- Resultado legible para una ficha --------------------------------------------

@dataclass
class Resultado:
    ficha_id: str
    n_candidatos: int
    puntaje: float = 0.0
    estructura: Estructura | None = None
    A: float | None = None
    B: float | None = None
    d: float | None = None
    e: float | None = None
    cortes_a: list[int] = field(default_factory=list)   # k válidos (1-indexado: bloque1 = primeras k)
    cortes_b: list[int] = field(default_factory=list)
    cromatico: float | None = None
    reserva: list[Estructura] = field(default_factory=list)


def _reserva(f: Ficha, est: Estructura) -> bool:
    """CON RESERVA (§6): ≤1 no_knots en HA y en HB, S1 y S2 disponibles, ningún otro estado."""
    st = f.status
    ha, hb = st[est.a0:est.a1], st[est.b0:est.b1]
    if st[est.s1] != "available" or st[est.s2] != "available":
        return False
    if any(s not in ("available", "no_knots") for s in ha + hb):
        return False
    na, nb = ha.count("no_knots"), hb.count("no_knots")
    return (na + nb) > 0 and na <= 1 and nb <= 1


def puntaje_cromatico(colors: list[str | None], est: Estructura) -> float | None:
    """C1 frontera + C2 base común y contraste (§5). None si no hay colores."""
    ca = [c for c in colors[est.a0:est.a1] if c]
    cb = [c for c in colors[est.b0:est.b1] if c]
    if not ca or not cb:
        return None
    ult, prim = colors[est.a1 - 1], colors[est.b0]
    c1 = 1.0 if (ult and prim and ult != prim) else 0.0
    sa, sb = set(ca), set(cb)
    c2 = 1.0 if (sa & sb and sa - sb and sb - sa) else 0.0
    return (c1 + c2) / 2


def evaluar(f: Ficha) -> Resultado:
    ests = estructuras(f.group_sizes)
    r = Resultado(f.ficha_id, len(ests))
    V = f.values[None, :]
    for est in ests:
        p, det = puntajes(V, est)
        if not det["completo"][0] and _reserva(f, est):
            r.reserva.append(est)
        if p[0] > r.puntaje:
            r.puntaje = float(p[0])
            r.estructura = est
            r.A, r.B = float(det["A"][0]), float(det["B"][0])
            r.d, r.e = float(det["d"][0]), float(det["e"][0])
            r.cortes_a = [int(j + MIN_CUERDAS_BLOQUE) for j in np.flatnonzero(det["cortes_a"][0])]
            r.cortes_b = [int(j + MIN_CUERDAS_BLOQUE) for j in np.flatnonzero(det["cortes_b"][0])]
    if r.estructura is not None:
        r.cromatico = puntaje_cromatico(f.colors, r.estructura)
    return r
