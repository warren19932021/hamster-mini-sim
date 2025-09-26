"""
Toy charge-state distribution after stripper (not used in plots; kept for completeness).
"""

from __future__ import annotations
import numpy as np

def charge_state_distribution(qmean: float, qsigma: float, qmin:int, qmax:int):
    q = np.arange(qmin, qmax+1)
    p = np.exp(-0.5*((q - qmean)/qsigma)**2)
    p /= p.sum()
    return q, p

