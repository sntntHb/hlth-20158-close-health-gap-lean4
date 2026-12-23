# HLTH-20158: Lean 4 Mathematical Model Formalization for HLTH-20158: hlth-20158-close-health-gap-lean4

[![Verify Lean 4](https://github.com/sntntHb/hlth-20158-close-health-gap-lean4/actions/workflows/verify-lean4.yml/badge.svg)](https://github.com/sntntHb/hlth-20158-close-health-gap-lean4/actions/workflows/verify-lean4.yml)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25467701.svg)](https://doi.org/10.5281/zenodo.25467701)

Machine-checked, standalone **Lean 4** (`leanprover/lean4:v4.36.0`, zero external dependencies, `Init`-only) resolution of the core structural and equity-allocation questions in **HLTH-20158** (Michael S. Spencer, Karina L. Walters, and John D. Clapp, *"Policy Recommendations for Meeting the Grand Challenge to Close the Health Gap"*, Grand Challenges for Social Work Initiative Policy Brief, 2016/2017, `doi:10.7936/k7p84bfp`).

## Main Formalized Theorems (`CloseHealthGapResolution.lean`)

All theorems are proved over an arbitrary linearly ordered field `K`, with zero `sorry`, zero `admit`, zero custom `axiom`, and zero `native_decide`.

| # | Lean 4 Theorem | Mathematical Statement & Health-Equity Meaning |
|---|---|---|
| **1** | `downstream_elimination_leaves_structural_floor`, `downstream_only_widens_relative_gap`, `upstream_reduction_shrinks_both_gaps` | For hazards $h_i = s_i + c_i$ ($s_D > s_A > 0,\; c_D \ge c_A > 0$), eliminating clinical-care risk ($c_i \to 0$) still leaves structural floor $s_D - s_A > 0$ and strictly widens the relative risk ratio whenever $s_D c_A > s_A c_D$; proportional upstream structural reduction shrinks both absolute and relative gaps. |
| **2** | `oaxaca_blinder_exact_identity`, `resource_equalization_structural_residual` | Proves the exact three-fold Oaxaca–Blinder decomposition of $Y_A - Y_D$, and proves that equalizing material resources alone ($x_D \to x_A$) leaves a strictly positive residual health gap $(\beta_A - \beta_D)x_A + (\alpha_A - \alpha_D) > 0$ under persistent structural return disparities. |
| **3** | `harmonic_welfare_transfer_gain`, `leaky_transfer_exact_threshold` | For Atkinson ($\varepsilon = 2$) harmonic health welfare $H(h_1, h_2) = \frac{2 h_1 h_2}{h_1 + h_2}$, proves exact Pigou–Dalton transfer gain $\frac{2\delta(h_1 - h_2 - \delta)}{h_1 + h_2} > 0$, and the exact leaky-transfer numerator identity $\delta(\theta h_1^2 - h_2^2) - \theta\delta^2(h_1+h_2)$, establishing the exact efficiency–equity threshold. |
| **4** | `proportionate_universalism_sos_optimum`, `targeted_strictly_beats_equal_per_capita` | Proves via exact SOS identity that under diminishing-returns prevention $\frac{w_1^2}{b_1} + \frac{w_2^2}{b_2}$ ($w_2 > w_1 > 0,\; b_1 + b_2 = B$), proportionate universalism ($b_2^*/b_1^* = w_2/w_1 > 1$) uniquely minimizes burden and strictly beats equal per-capita funding by $\frac{(w_2 - w_1)^2}{B} > 0$. |

## Verification

```bash
lean --version   # leanprover/lean4:v4.36.0
lean CloseHealthGapResolution.lean
python3 verify_all.py
```

## Files
- `CloseHealthGapResolution.lean`: Standalone zero-import Lean 4.36.0 formalization (`HLTH20158` namespace).
- `verify_all.py`: Independent randomized and exact-rational verification suite.

## Citation

- **Version DOI (v1.0.1):** [10.5281/zenodo.25467701](https://doi.org/10.5281/zenodo.25467701)
- **Concept DOI (all versions):** [10.5281/zenodo.25467700](https://doi.org/10.5281/zenodo.25467700)
- **Zenodo Record:** https://zenodo.org/records/25467701

## Scope & Limitations

This repository provides a standalone Lean 4 (`v4.36.0`, `Init`-only) formalization of a theoretical mathematical model inspired by the cited literature. The machine-checked proofs establish properties of the formal mathematical model itself and **do not claim to resolve the underlying empirical, clinical, epidemiological, or public-health policy open problems** discussed in the referenced work.
