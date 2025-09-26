"""
Laser–beam interaction toy:
Isobar survival S(Δ) = exp( - passes * OD0 * profile(Δ) )

- 'profile' is normalized area=1 (Voigt/Lorentz/Gauss).
- OD0 is the peak optical depth per pass (toy).
- 'passes' approximates multiple interaction segments or multi-pass cell.
"""

from __future__ import annotations
import numpy as np
from .line_shapes import voigt, lorentzian, gaussian

def _profile(x, profile: str, sigma: float, gamma: float):
    profile = profile.lower()
    if profile in ("voigt", "v"):
        return voigt(x, sigma=sigma, gamma=gamma)
    if profile in ("lorentz", "lorentzian", "l"):
        return lorentzian(x, gamma=gamma)
    if profile in ("gauss", "gaussian", "g"):
        return gaussian(x, sigma=sigma)
    raise ValueError(f"Unknown profile: {profile}")

def suppression_curve(delta_Hz: np.ndarray,
                      profile: str = "voigt",
                      sigma: float = 60e6,
                      gamma: float = 80e6,
                      OD0: float = 1.5,
                      passes: int = 1):
    delta_Hz = np.asarray(delta_Hz, dtype=float)
    p = _profile(delta_Hz, profile=profile, sigma=sigma, gamma=gamma)
    S = np.exp(- passes * OD0 * p)  # survival probability
    return S

