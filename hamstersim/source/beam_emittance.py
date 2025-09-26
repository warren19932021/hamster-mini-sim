"""
Toy angular/energy spreads for a low-energy beam (not used heavily; left for completeness).
"""
from __future__ import annotations
import numpy as np

def angular_spread(n: int, rms_mrad: float, rng=None):
    rng = np.random.default_rng() if rng is None else rng
    return rng.normal(0.0, rms_mrad*1e-3, size=n)  # radians

