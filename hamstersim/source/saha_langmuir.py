"""
Saha–Langmuir-like negative-ion yield (toy model).

We use a logistic surrogate:
  Y ∝ 1 / (1 + exp[(phi - EA)/kT_e])
which captures the steep turn-on when electron affinity EA exceeds
surface work function phi (effective), with Te an effective temperature.
"""

from __future__ import annotations
import numpy as np

def yield_vs_ea(ea_eV: np.ndarray, phi_eV: float, Te_eV: float, scale: float = 1.0):
    ea_eV = np.asarray(ea_eV, dtype=float)
    k = Te_eV
    y = scale / (1.0 + np.exp((phi_eV - ea_eV)/k))
    return y

