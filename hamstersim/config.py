"""
Global defaults and constants for toy AMS simulations.
All numbers are intentionally simple/illustrative.
"""

from __future__ import annotations
import numpy as np

# Physical constants
e = 1.602176634e-19     # C
me = 9.10938356e-31     # kg
mp = 1.6726219e-27      # kg
c = 2.99792458e8        # m/s
NA = 6.02214076e23

# Laser / ILIMS toy defaults
LASER_GAMMA = 80e6      # Lorentz HWHM [Hz]
LASER_SIGMA = 60e6      # Gauss sigma [Hz]
LASER_OD0   = 1.5       # peak optical depth per pass (toy)
LASER_PASSES = 1

# Ion source toy defaults
WORKFUNC_GOOD = 1.6     # eV (good Cs coverage)
WORKFUNC_POOR = 2.2     # eV (poor coverage)
ELECTRON_TEMP = 0.20    # eV (effective)

# Ion chamber toy defaults
GAS_Z = 2               # effective Z of gas
GAS_RHO = 1.6e-3        # g/cm^3 (toy)
GAS_LENGTH1 = 4.0       # cm (first section for ΔE)
GAS_LENGTH2 = 6.0       # cm (back section for Eres)
ION_ENERGY = 10e6       # eV (kinetic, total per ion)

# Random
RNG_SEED = 1234
rng = np.random.default_rng(RNG_SEED)

