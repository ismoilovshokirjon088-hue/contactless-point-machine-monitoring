# Contactless Monitoring of Railway Point Machines — Figure Simulation Scripts

This repository contains the Python scripts used to produce Figures 5 and 6
of the manuscript:

> J.F. Kurbanov, Sh.A. Ismoilov, "Contactless Monitoring of Railway Point
> Machines: Bridging Motion Tracking and Position Detection," submitted to
> *Sci* (MDPI).

Both figures are **analytical simulations of the manuscript's own closed-form
equations** — they do not use, and are not derived from, any recorded sensor
data. No physical sensor has been installed on a railway point machine for
this study; the figures illustrate the geometric and logical model developed
in Sections 3–4 of the manuscript, consistent with the paper's framing as an
analytical/design-stage contribution rather than a validated field result.

## Contents

| File | Produces | Equations used |
|---|---|---|
| `figure5_geometric_sensitivity.py` | Fig. 5 — ToF sensitivity `\|∂d/∂x\|` and central-ray sweep `W_sweep` over the (α, β) design-angle domain | Eq. (14), Eq. (15) |
| `figure6_dbp_decoding.py` | Fig. 6 — DBP No. 2733 three-channel one-hot optical-state decoding (nominal, overlap, and suppressed-channel scenarios) | Section 4.2 decoding logic (Table 5 / Algorithm 1) |

Each script is self-contained, asserts the specific numerical checkpoints
quoted in the manuscript text at runtime (e.g. `κ(0°,0°) = κ(30°,60°) = 1`,
with `W_sweep = 0` and `156 mm` respectively), and writes its output PNG to
`./output/`.

## Reproducing the figures

```bash
pip install -r requirements.txt
python figure5_geometric_sensitivity.py
python figure6_dbp_decoding.py
```

Both scripts run in a few seconds on a standard CPU and require no GPU or
external data.

## Notes on scope

These scripts were prepared for this manuscript's submission; they are not
a reconstruction of a previously lost or undocumented artifact. They are
released so that a reviewer or reader can regenerate the figures exactly
and verify the underlying arithmetic against the equations printed in the
paper.

No experimental validation, bench test, or field trial has yet been carried
out on an installed SPGB-4B or DBP No. 2733 unit; see the manuscript's
Limitations and Future Work section for the verification steps identified
as necessary before any operational or safety-related claim.
