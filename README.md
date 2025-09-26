# hamster-mini-sim

Minimal *AMS* toy simulator used for method illustration & proposal figures.  
Generates simple demo figures for **laser isobar suppression, ion chamber ΔE–E maps, and negative-ion source yield.**

---

## Features

1. **Laser isobar suppression** `S(Δ)` with Voigt/Lorentz/Gauss line shapes (ILIMS/ILTIS-style).  
   - Single-pass & multi-pass curves.
2. **Ionisation chamber ΔE–E map** (two-section gas; toy Bethe–Bloch).
3. **Negative-ion source yield** (Saha–Langmuir toy) vs electron affinity.
4. **Multi-pass intensity scan overlay**.

---

## Install

You need **Python 3.10+** with `pip`.  

```bash
git clone https://github.com/warren19932021/hamster-mini-sim.git
cd hamster-mini-sim
pip install -e .
```

---

## How to Run

```bash
# 1) Single-pass laser isobar suppression S(Δ)
python -m scripts.make_plot_laser_suppression --out figs/laser_suppression_S_delta.png

# 1b) Multi-pass overlay (1, 3, 5 passes compared)
python -m scripts.make_plot_laser_suppression --passes 1 3 5   --out figs/laser_multi_pass_scan.png

# 2) Ionisation chamber ΔE–E separation map
python -m scripts.make_plot_dee_map --out figs/ion_chamber_dE_E_map.png

# 3) Negative-ion source yield (Saha–Langmuir toy)
python -m scripts.make_plot_source_yield --out figs/source_negative_ion_yield.png
```

---

## Example Output

- `figs/laser_suppression_S_delta.png` → Single-pass suppression curve.  
- `figs/laser_multi_pass_scan.png` → Multi-pass overlay.  
- `figs/ion_chamber_dE_E_map.png` → ΔE–E scatter map.  
- `figs/source_negative_ion_yield.png` → Source yield vs electron affinity.

---

## Notes

- The models are **illustrative only** (toy physics, not exact experimental data).  
- You can change default parameters in `hamstersim/config.py`.  
- All scripts support `--help` for extra options.
