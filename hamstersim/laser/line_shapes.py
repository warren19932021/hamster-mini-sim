"""
Line shape utilities: Gaussian, Lorentzian, Voigt (normalized).
Units: x in Hz; sigma (Gauss) in Hz; gamma (Lorentz HWHM) in Hz.
"""

from __future__ import annotations
import numpy as np
from ..utils import voigt_pseudo, normalize_profile

try:
    from scipy.special import wofz  # for Voigt
    _HAVE_SCIPY = True
except Exception:
    _HAVE_SCIPY = False


def gaussian(x, sigma):
    x = np.asarray(x, dtype=float)
    y = 1.0/(sigma*np.sqrt(2*np.pi)) * np.exp(-0.5*(x/sigma)**2)
    return normalize_profile(x, y)


def lorentzian(x, gamma):
    x = np.asarray(x, dtype=float)
    y = gamma/np.pi/(x**2 + gamma**2)
    return normalize_profile(x, y)


def voigt(x, sigma, gamma):
    x = np.asarray(x, dtype=float)
    if _HAVE_SCIPY:
        z = ((x) + 1j*gamma) / (sigma*np.sqrt(2))
        y = np.real(wofz(z)) / (sigma*np.sqrt(2*np.pi))
    else:
        y = voigt_pseudo(x, sigma, gamma)
    return normalize_profile(x, y)

