#!/usr/bin/env python3
"""
Figure 6 - Proposed DBP No. 2733 optical-state decoding.

Simulates the three-channel one-hot decoding logic described in
Section 4.2 of the manuscript:

  (a) Nominal sensor responses. OS1, OS2, OS3 are the three stationary
      slotted photoelectric channels; q* is the resulting instantaneous
      decoded state (L, U, C, U, R) over the normalised model
      coordinate theta_n in [0, 1], with activation boundaries at
      theta_n = 0, 0.29, 0.37, 0.63, 0.71, 1.

  (b) Two illustrative departures from the nominal sequence:
      "Overlap"       - OS1 stays asserted into the OS2 window
                         (0.41 <= theta_n < 0.48), producing the
                         invalid multi-high code 110.
      "OS2 suppressed" - the expected OS2 assertion is removed over
                         0.37 <= theta_n < 0.63, producing the
                         all-off code 000 instead of 010.

Channel labels use OS1/OS2/OS3 (not S1/S2/S3) and the decoded-state
row is q* (instantaneous), not q-hat (time-qualified) - matching the
notation used throughout the manuscript text and Algorithm 1, where
S_valid/S_invalid/S_zone/... denote observation-status codes, not
sensor channels.

Output: figure6_dbp_decoding.png (600 DPI).
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import numpy as np

plt.rcParams["font.family"] = "DejaVu Sans"
plt.rcParams["mathtext.fontset"] = "dejavusans"

FILL = "#DCEEE7"
LINE = "#1B5E4F"
BOX_EDGE = "#C0522D"
GRAY = "#E9E9E9"

# breakpoints along normalised model coordinate theta_n
bp = [0.0, 0.29, 0.37, 0.63, 0.71, 1.0]

fig = plt.figure(figsize=(8.45, 5.03))
gs = fig.add_gridspec(2, 1, height_ratios=[1.35, 1.0], hspace=0.38)

# ---------------- Panel (a) ----------------
axA = fig.add_subplot(gs[0])
axA.set_xlim(0, 1)
axA.set_ylim(0, 5)
axA.axis("off")
axA.text(-0.06, 5.35, "(a)", fontsize=13, fontweight="bold", transform=axA.transData)

row_labels = ["OS1", "OS2", "OS3"]
row_y = [4, 3, 2]
# step signal intervals (high state) per channel
high_intervals = {
    "OS1": [(0.0, 0.29)],
    "OS2": [(0.37, 0.63)],
    "OS3": [(0.71, 1.0)],
}

# shade the two transition (000) zones across the whole panel
for (x0, x1) in [(0.29, 0.37), (0.63, 0.71)]:
    axA.axvspan(x0, x1, ymin=0.0, ymax=1.0, color=GRAY, zorder=0)

h = 0.5  # step height
for label, y in zip(row_labels, row_y):
    axA.text(-0.05, y, label, ha="right", va="center", fontstyle="italic", fontsize=11)
    # baseline (low) across full width
    axA.plot([0, 1], [y - h/2, y - h/2], color=LINE, lw=1.6, zorder=2)
    for (x0, x1) in high_intervals[label]:
        xs = [0, x0, x0, x1, x1, 1]
        ys = [y - h/2, y - h/2, y + h/2, y + h/2, y - h/2, y - h/2]
        axA.plot(xs, ys, color=LINE, lw=1.6, zorder=2)
        axA.fill_between([x0, x1], y - h/2, y + h/2, color=FILL, zorder=1)

# q* row
yq = 0.9
axA.text(-0.05, yq, r"$q^{*}$", ha="right", va="center", fontsize=11)
states = [("L", bp[0], bp[1]), ("U", bp[1], bp[2]), ("C", bp[2], bp[3]),
          ("U", bp[3], bp[4]), ("R", bp[4], bp[5])]
for name, x0, x1 in states:
    color = FILL if name != "U" else "white"
    axA.fill_between([x0, x1], yq - h/2, yq + h/2, color=color, zorder=1, edgecolor=LINE, lw=0.8)
    axA.text((x0 + x1) / 2, yq, name, ha="center", va="center", fontsize=10, color=LINE, fontweight="bold")
axA.plot([0, 1], [yq - h/2 - 0.25, yq - h/2 - 0.25], color="#999999", lw=0.8)

# ---------------- Panel (b) ----------------
axB = fig.add_subplot(gs[1])
axB.set_xlim(0, 1)
axB.set_ylim(0, 2.6)
axB.text(-0.06, 2.75, "(b)", fontsize=13, fontweight="bold", transform=axB.transData)

for (x0, x1) in [(0.29, 0.37), (0.63, 0.71)]:
    axB.axvspan(x0, x1, ymin=0.0, ymax=1.0, color=GRAY, zorder=0)

# Overlap row: L U C [invalid 110 box 0.41-0.48] C U R
y_ov = 1.9
axB.text(-0.05, y_ov, "Overlap", ha="right", va="center", fontsize=10)
ov_states = [("L", 0.0, 0.29), ("U", 0.29, 0.37), ("C", 0.37, 0.41),
             ("U", 0.41, 0.48), ("C", 0.48, 0.63), ("U", 0.63, 0.71), ("R", 0.71, 1.0)]
for name, x0, x1 in ov_states:
    color = FILL if name != "U" else "white"
    axB.fill_between([x0, x1], y_ov - h/2, y_ov + h/2, color=color, zorder=1, edgecolor=LINE, lw=0.8)
    axB.text((x0 + x1) / 2, y_ov, name, ha="center", va="center", fontsize=9, color=LINE, fontweight="bold")
# highlight the invalid 110 window
rect = mpatches.Rectangle((0.41, y_ov - h/2), 0.07, h, fill=False, edgecolor=BOX_EDGE, lw=1.8, zorder=3)
axB.add_patch(rect)
axB.text(0.445, y_ov + h/2 + 0.18, "110", ha="center", va="bottom", fontsize=9.5, color=BOX_EDGE, fontweight="bold")

# OS2-suppressed row: L [long U, 000 label] R
y_sup = 0.7
axB.text(-0.05, y_sup, "OS2 suppressed", ha="right", va="center", fontsize=10)
sup_states = [("L", 0.0, 0.29), ("U", 0.29, 0.71), ("R", 0.71, 1.0)]
for name, x0, x1 in sup_states:
    color = FILL if name != "U" else "white"
    axB.fill_between([x0, x1], y_sup - h/2, y_sup + h/2, color=color, zorder=1, edgecolor=LINE, lw=0.8)
    axB.text((x0 + x1) / 2, y_sup, name, ha="center", va="center", fontsize=9, color=LINE, fontweight="bold")
axB.text(0.5, y_sup + h/2 + 0.18, "000", ha="center", va="bottom", fontsize=9.5, color="#555555", fontweight="bold")

axB.set_ylim(0, 2.6)
axB.set_xlim(0, 1)
axB.set_yticks([])
for spine in ["top", "left", "right"]:
    axB.spines[spine].set_visible(False)
axB.spines["bottom"].set_position(("data", 0.25))
axB.set_xticks(bp)
axB.set_xticklabels(["0", ".25", ".50", ".75", "1"] if False else
                     [f"{v:g}" if v in (0.0, 1.0) else f".{int(round(v*100)):02d}" for v in bp])
axB.set_xlabel(r"Normalised model coordinate, $\theta_n$", fontsize=10.5)
axB.tick_params(axis="x", labelsize=9)

import os
OUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
os.makedirs(OUT_DIR, exist_ok=True)
OUT_PATH = os.path.join(OUT_DIR, "figure6_dbp_decoding.png")
plt.savefig(OUT_PATH, dpi=600, bbox_inches="tight", facecolor="white")
print(f"Figure 6 saved to {OUT_PATH}")
