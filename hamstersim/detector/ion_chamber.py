"""
Two-section ionisation chamber:
- First section length L1 records ΔE.
- Second section length L2 records residual energy (Eres) deposited (toy).

We sample an initial energy spread and simple angular straggling to smear points.
"""

from __future__ import annotations
import numpy as np
from .bethe_bloch import dedx_mev_per_cm
from ..config import rng

def sample_dee_points(n:int = 600,
                      species=("10Be", "10B"),
                      Z=(4, 5), A=(10, 10),
                      E0_MeV = 10.0,
                      Z_gas=2, rho_g=1.6e-3,
                      L1_cm=4.0, L2_cm=6.0,
                      energy_sigma_keV=30.0,
                      angle_sigma_mrad=5.0):
    out = {}
    for name, z, a in zip(species, Z, A):
        Einit = rng.normal(E0_MeV, energy_sigma_keV*1e-3, size=n) # MeV
        # Toy angle increases path length slightly
        theta = rng.normal(0.0, angle_sigma_mrad*1e-3, size=n)  # rad
        path1 = L1_cm / np.cos(np.clip(theta, -0.2, 0.2))
        path2 = L2_cm / np.cos(np.clip(theta, -0.2, 0.2))
        dEdx1 = dedx_mev_per_cm(Einit, z, a, Z_gas, rho_g)
        dE1 = np.clip(dEdx1*path1, 0.0, Einit*0.95)
        # residual energy entering back section
        Ein = np.clip(Einit - dE1, 0.01, None)
        dEdx2 = dedx_mev_per_cm(Ein, z, a, Z_gas, rho_g)
        dE2 = np.clip(dEdx2*path2, 0.0, Ein)
        # record ΔE (front) vs Eres(deposited in back)
        out[name] = (dE1*1e3, dE2*1e3)  # keV
    return out

