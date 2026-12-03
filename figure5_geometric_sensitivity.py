#!/usr/bin/env python3
"""
Figure 5 - Geometric sensitivity (a) and central-ray target sweep (b)
for the SPGB-4B ToF displacement-reconstruction model (Section 4.1).

Simulates the manuscript's own closed-form equations over the full
alpha, beta in [0, 90] deg domain:

    kappa(alpha, beta)    = cos(alpha) / cos(alpha - beta)          (Eq. 14)
    W_sweep(alpha,beta,L) = L * | sin(beta) / cos(alpha - beta) |   (Eq. 15)

L = 156 mm, the upper end of the documented 147-156 mm control-rod
travel interval (panel (b) uses this upper bound, as stated in the
figure caption).

The two corner wedges where |alpha - beta| >= 75 deg are shaded out,
exactly as described in the paragraph following the figure: this is a
stated design-screening exclusion (near-grazing ray-plane geometry),
not a plotting artifact, and the 75 deg threshold is explicitly NOT a
manufacturer incidence-angle limit.

Two analytical checkpoints stated in the manuscript text are asserted
at runtime: (alpha=0, beta=0) and (alpha=30, beta=60) both give
|kappa| = 1, with W_sweep = 0 mm and 156 mm respectively.

Output: figure5_geometric_sensitivity.png (600 DPI).
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

plt.rcParams["font.family"] = "DejaVu Sans"

L = 156.0  # mm, upper end of manufacturer envelope, per caption

alpha = np.linspace(0, 90, 400)
beta = np.linspace(0, 90, 400)
A, B = np.meshgrid(alpha, beta)
Ar, Br = np.radians(A), np.radians(B)

with np.errstate(divide="ignore", invalid="ignore"):
    kappa = np.cos(Ar) / np.cos(Ar - Br)
    wsweep = L * np.abs(np.sin(Br) / np.cos(Ar - Br))

kappa_abs = np.abs(kappa)

# Design-screening exclusion, exactly as stated in the manuscript text
# accompanying Figure 5: "The shaded regions in Figure 5 are defined by
# the angular condition |alpha - beta| >= 75 deg, introduced solely as a
# design-screening parameter to exclude near-grazing ray-plane
# configurations from the displayed sensitivity domain."
EXCLUDE_DEG = 75.0
excl_mask = np.abs(A - B) >= EXCLUDE_DEG

kappa_abs_masked = np.ma.masked_where(excl_mask, kappa_abs)
wsweep_masked = np.ma.masked_where(excl_mask, wsweep)
# clip for display range matching the original figure's colorbar extent exactly
# (kappa colorbar 0-2.5 with a "max" extend triangle, sweep 0-300 mm likewise)
KAPPA_VMAX = 2.5
WSWEEP_VMAX = 300.0
kappa_disp = np.clip(kappa_abs_masked, 0, KAPPA_VMAX)
wsweep_disp = np.clip(wsweep_masked, 0, WSWEEP_VMAX)

GRAY = "#E7EAE8"  # sampled from the manuscript's own shaded-region fill

fig, axes = plt.subplots(1, 2, figsize=(9.7, 4.0))

cmap0 = matplotlib.colormaps["cividis"].copy()
cmap0.set_bad(GRAY)
cmap1 = matplotlib.colormaps["cividis"].copy()
cmap1.set_bad(GRAY)

im0 = axes[0].pcolormesh(A, B, kappa_disp, shading="auto", cmap=cmap0, vmin=0, vmax=KAPPA_VMAX)
axes[0].set_title("(a)", loc="left", fontweight="bold", fontsize=13)
axes[0].set_xlabel(r"Normal angle $\alpha$ (°)")
axes[0].set_ylabel(r"Optical-axis angle $\beta$ (°)")
cb0 = fig.colorbar(im0, ax=axes[0], extend="max")
cb0.set_label(r"$|\partial d/\partial x|$")
cb0.set_ticks([0.0, 0.5, 1.0, 1.5, 2.0, 2.5])
# contour lines matching original style
cs0 = axes[0].contour(A, B, kappa_abs_masked, levels=[0.5, 1.0, 1.5], colors="white", linewidths=0.9, alpha=0.85)

im1 = axes[1].pcolormesh(A, B, wsweep_disp, shading="auto", cmap=cmap1, vmin=0, vmax=WSWEEP_VMAX)
axes[1].set_title("(b)", loc="left", fontweight="bold", fontsize=13)
axes[1].set_xlabel(r"Normal angle $\alpha$ (°)")
axes[1].set_ylabel(r"Optical-axis angle $\beta$ (°)")
cb1 = fig.colorbar(im1, ax=axes[1], extend="max")
cb1.set_label(r"$W_{\mathrm{sweep}}$ (mm)")
cb1.set_ticks([0, 75, 150, 225, 300])
cs1 = axes[1].contour(A, B, wsweep_masked, levels=[25, 75, 150, 225], colors="white", linewidths=0.9, alpha=0.85)

# mark the two illustrative points mentioned in the text: (0,0) and (30,60)
for ax in axes:
    ax.set_xlim(0, 90)
    ax.set_ylim(0, 90)
    ax.set_xticks([0, 30, 60, 90])
    ax.set_yticks([0, 30, 60, 90])

plt.tight_layout()

import os
OUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
os.makedirs(OUT_DIR, exist_ok=True)
OUT_PATH = os.path.join(OUT_DIR, "figure5_geometric_sensitivity.png")
plt.savefig(OUT_PATH, dpi=600, bbox_inches="tight", facecolor="white")
print(f"Figure 5 saved to {OUT_PATH}")

# --- analytical checkpoints stated in the manuscript text ---
k1 = np.cos(0) / np.cos(0)
w1 = L * abs(np.sin(0) / np.cos(0))
a30, b60 = np.radians(30), np.radians(60)
k2 = np.cos(a30) / np.cos(a30 - b60)
w2 = L * abs(np.sin(b60) / np.cos(a30 - b60))
assert abs(k1 - 1.0) < 1e-9 and abs(w1 - 0.0) < 1e-9
assert abs(k2 - 1.0) < 1e-9 and abs(w2 - 156.0) < 1e-6
print(f"Checkpoint OK: kappa(0,0)={k1:.3f}, W_sweep(0,0)={w1:.3f} mm")
print(f"Checkpoint OK: kappa(30,60)={k2:.3f}, W_sweep(30,60)={w2:.3f} mm")
