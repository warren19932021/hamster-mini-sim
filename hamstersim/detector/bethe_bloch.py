"""
Very simplified Bethe–Bloch stopping (order-of-magnitude toy).
Returns dE/dx in MeV/cm for ion with charge Z1 moving in a gas
with effective Z and density rho (g/cm^3). Assumes fixed beta from energy.
"""

from __future__ import annotations
import numpy as np

# Constants (scaled for a toy gas; NOT precise)
K = 0.307075  # MeV cm^2 / mol
I_eV = 85.0   # mean excitation, eV (toy)

def beta_gamma_from_energy(E_MeV, A):
    m_MeV = 931.5 * A
    gamma = 1.0 + E_MeV/m_MeV
    beta2 = 1.0 - 1.0/gamma**2
    beta = np.sqrt(np.clip(beta2, 1e-8, 1.0))
    return beta, gamma

def dedx_mev_per_cm(E_MeV, Z1, A1, Z_gas=2, rho_g_cm3=1.6e-3):
    E_MeV = np.asarray(E_MeV, dtype=float)
    beta, gamma = beta_gamma_from_energy(E_MeV, A1)
    # crude density and Z/A scaling
    z = Z1
    I = I_eV*1e-6  # MeV
    lnarg = (2*0.511*beta**2*gamma**2)/I
    lnarg = np.clip(lnarg, 1.1, None)
    # Toy stopping power (without shell, density effect, etc.)
    dEdx = K * (z**2) * (Z_gas) / (beta**2) * (np.log(lnarg) - beta**2)
    # Scale by density to MeV/cm
    # (K has molar dependence; we absorb gas A into a fudge rho factor)
    return dEdx * rho_g_cm3

