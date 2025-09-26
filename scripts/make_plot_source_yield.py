from __future__ import annotations
import argparse
import numpy as np
import matplotlib.pyplot as plt

from hamstersim.source.saha_langmuir import yield_vs_ea
from hamstersim.config import WORKFUNC_GOOD, WORKFUNC_POOR, ELECTRON_TEMP

def main():
    ap = argparse.ArgumentParser(description="Negative-ion yield vs electron affinity.")
    ap.add_argument("--phi-good", type=float, default=WORKFUNC_GOOD, help="work function, good Cs [eV]")
    ap.add_argument("--phi-poor", type=float, default=WORKFUNC_POOR, help="work function, poor Cs [eV]")
    ap.add_argument("--Te", type=float, default=ELECTRON_TEMP, help="effective e- temperature [eV]")
    ap.add_argument("--ea-min", type=float, default=0.0)
    ap.add_argument("--ea-max", type=float, default=4.0)
    ap.add_argument("--npts", type=int, default=400)
    ap.add_argument("--out", type=str, default="figs/source_negative_ion_yield.png")
    args = ap.parse_args()

    ea = np.linspace(args.ea_min, args.ea_max, args.npts)
    y_good = yield_vs_ea(ea, phi_eV=args.phi_good, Te_eV=args.Te, scale=1.0)
    y_poor = yield_vs_ea(ea, phi_eV=args.phi_poor, Te_eV=args.Te, scale=1.0)

    fig, ax = plt.subplots(figsize=(8,6))
    ax.plot(ea, y_good, label=f"Good Cs coverage (phi≈{args.phi_good:.1f} eV)")
    ax.plot(ea, y_poor, label=f"Poor Cs coverage (phi≈{args.phi_poor:.1f} eV)")
    ax.set_xlabel("Electron affinity of species [eV]")
    ax.set_ylabel("Relative negative-ion current [arb.]")
    ax.set_title("Saha–Langmuir style negative-ion yield (toy)")
    ax.legend()
    fig.tight_layout()
    fig.savefig(args.out, dpi=160)
    print(f"Saved: {args.out}")

if __name__ == "__main__":
    main()

