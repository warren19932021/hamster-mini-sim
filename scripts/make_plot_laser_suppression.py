from __future__ import annotations
import argparse
import numpy as np
import matplotlib.pyplot as plt

from hamstersim.laser.isobar_suppression import suppression_curve
from hamstersim.config import LASER_GAMMA, LASER_SIGMA, LASER_OD0

def main():
    ap = argparse.ArgumentParser(description="Plot S(Δ) laser isobar suppression.")
    ap.add_argument("--profile", default="voigt", choices=["voigt","lorentz","gauss"],
                    help="line shape")
    ap.add_argument("--gamma", type=float, default=LASER_GAMMA, help="Lorentz HWHM [Hz]")
    ap.add_argument("--sigma", type=float, default=LASER_SIGMA, help="Gauss sigma [Hz]")
    ap.add_argument("--OD0", type=float, default=LASER_OD0, help="peak OD per pass")
    ap.add_argument("--passes", type=float, nargs="+", default=[1], help="number of passes (can give multiple for overlay)")
    ap.add_argument("--delta-min", type=float, default=-300e6, help="min detuning [Hz]")
    ap.add_argument("--delta-max", type=float, default=+300e6, help="max detuning [Hz]")
    ap.add_argument("--npts", type=int, default=601)
    ap.add_argument("--out", type=str, default="figs/laser_suppression_S_delta.png")
    args = ap.parse_args()

    x = np.linspace(args["delta-min"] if "delta-min" in args else args.delta_min,
                    args["delta-max"] if "delta-max" in args else args.delta_max,
                    args.npts)
    fig, ax = plt.subplots(figsize=(8,6))
    label_many = len(args.passes) > 1
    for p in args.passes:
        S = suppression_curve(x, profile=args.profile, sigma=args.sigma,
                              gamma=args.gamma, OD0=args.OD0, passes=p)
        lab = f"{int(p)} pass" if p==1 else f"{p} passes"
        ax.plot(x*1e-6, S, label=lab if label_many else None)
    ax.set_xlabel("Laser detuning [MHz]")
    ax.set_ylabel("Isobar survival S")
    ax.set_title("Laser isobar suppression S(Δ)")
    if label_many:
        ax.legend()
    fig.tight_layout()
    fig.savefig(args.out, dpi=160)
    print(f"Saved: {args.out}")

if __name__ == "__main__":
    main()

