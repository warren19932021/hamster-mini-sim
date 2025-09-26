from __future__ import annotations
import argparse
import numpy as np
import matplotlib.pyplot as plt

from hamstersim.detector.ion_chamber import sample_dee_points
from hamstersim.config import GAS_Z, GAS_RHO, GAS_LENGTH1, GAS_LENGTH2, ION_ENERGY

def main():
    ap = argparse.ArgumentParser(description="Make ΔE–E toy map.")
    ap.add_argument("--n", type=int, default=600)
    ap.add_argument("--species-a", default="10Be")
    ap.add_argument("--species-b", default="10B")
    ap.add_argument("--energy", type=float, default=ION_ENERGY, help="total ion energy [eV]")
    ap.add_argument("--z-gas", type=int, default=GAS_Z)
    ap.add_argument("--rho-gas", type=float, default=GAS_RHO)
    ap.add_argument("--L1", type=float, default=GAS_LENGTH1)
    ap.add_argument("--L2", type=float, default=GAS_LENGTH2)
    ap.add_argument("--out", type=str, default="figs/ion_chamber_dE_E_map.png")
    args = ap.parse_args()

    # map species to (Z, A)
    def ZA(name):
        if name.lower()=="10be": return 4, 10
        if name.lower()=="10b":  return 5, 10
        if name.lower()=="26al": return 13, 26
        if name.lower()=="36cl": return 17, 36
        return 6, 12  # default C

    Z = []
    A = []
    names = [args.species_a, args.species_b]
    for n in names:
        z,a = ZA(n)
        Z.append(z); A.append(a)

    out = sample_dee_points(n=args.n, species=names, Z=Z, A=A,
                            E0_MeV=args.energy*1e-6,
                            Z_gas=args.z_gas, rho_g=args.rho_gas,
                            L1_cm=args.L1, L2_cm=args.L2)

    fig, ax = plt.subplots(figsize=(8,6))
    for k,(dE1_keV, dE2_keV) in out.items():
        ax.scatter(dE1_keV, dE2_keV, s=16, alpha=0.6, label=k)
    ax.set_xlabel("ΔE in first gas section [keV]")
    ax.set_ylabel("Residual E in back section [keV]")
    ax.set_title("Toy ΔE–E separation (ionisation chamber)")
    ax.legend()
    fig.tight_layout()
    fig.savefig(args.out, dpi=160)
    print(f"Saved: {args.out}")

if __name__ == "__main__":
    main()

