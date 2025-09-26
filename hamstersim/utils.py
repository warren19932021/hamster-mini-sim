from __future__ import annotations
import numpy as np

def voigt_pseudo(x, sigma, gamma):
    """Pseudo-Voigt (approx) normalized to area 1."""
    # Mixing parameter eta ~ 1.36603*(g/a) - 0.47719*(g/a)^2 + 0.11116*(g/a)^3
    # where a = sigma*sqrt(2 ln 2), g = gamma
    a = sigma * np.sqrt(2*np.log(2))
    eta = 1.36603*(gamma/a) - 0.47719*(gamma/a)**2 + 0.11116*(gamma/a)**3
    eta = np.clip(eta, 0.0, 1.0)
    L = gamma/np.pi/(x**2 + gamma**2)
    G = 1/(sigma*np.sqrt(2*np.pi)) * np.exp(-0.5*(x/sigma)**2)
    # Normalize mix to area 1
    return eta*L + (1-eta)*G

def normalize_profile(x, y):
    """Normalize y so that trapz(y, x) == 1."""
    area = np.trapz(y, x)
    if area <= 0:
        return y
    return y / area

