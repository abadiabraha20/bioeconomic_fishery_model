# Bioeconomic Fishery Model: Endogenous Market Pricing, Isoelastic Demand, and Spatial Reserve Thresholds

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.11](https://img.shields.io/badge/Python-3.11-blue.svg)](https://www.python.org/)
[![DOI](https://img.shields.io/badge/DOI-10.5281/zenodo.XXXXXXX-blue.svg)](https://doi.org/10.5281/zenodo.XXXXXXX)

Reproducibility repository for the manuscript:

> **Asgedom, A.A., and Kefela, Y.Y. (2026).** *Endogenous Market Pricing, Isoelastic Demand, and Spatial Reserve Thresholds in Bioeconomic Fisheries: Hysteresis and Optimal Management.* Natural Resource Modeling, Wiley.

This repository contains the complete Python implementation for all theoretical results, numerical bifurcation analyses, empirical calibration, sensitivity analyses, and figures in the manuscript.

---

## Overview

Classical bioeconomic fishery models treat fish price as an exogenous constant, neglecting the feedback through which harvest scarcity drives price increases that sustain unprofitable or ecologically risky fishing effort. This repository implements a generalized **Market Price Equation (MPE)** framework that couples:

- Logistic stock dynamics with endogenous Walrasian price adjustment
- Both **linear** and **isoelastic** (constant-elasticity) demand specifications
- **Stage-structured** juvenile–adult populations and post-harvest cold storage
- Spatially explicit **Marine Protected Areas (MPAs)** with reserve fraction θ and dispersal rate m
- An empirical calibration to the **Senegalese white grouper (*Epinephelus aeneus*, "thiof")** fishery

The code reproduces all **10 figures**, **3 tables**, and **35 references** in the manuscript, including the theorem proofs, bifurcation diagrams, Sobol' sensitivity indices, and policy thresholds.

---

## Key Results Implemented

| Result | Theorem | Figure | Key finding |
|---|---|---|---|
| Positivity & global boundedness | Theorem 3.1 | — | Positive solutions, globally attracting compact set |
| Existence of 3 equilibria | Theorem 3.2 | Fig 4 | Bistability when `A < rk/3` and `a ∈ (a₋, a₊)` |
| Stability / no Hopf bifurcation | Theorem 3.3 | Fig 4 | `α₁α₂ − α₀ > 0` unconditionally |
| Uniqueness under isoelastic demand | Theorem 3.4 | Fig 1 | Unique equilibrium for all `ε > 0` |
| Stage-structured MPE equivalence | Theorem 4.1 | Fig 7 | Effective `(R_eff, K_eff)` replace `(r, k)` |
| Storage invariance | Proposition 4.2 | — | MPE unchanged; damps high-frequency shocks |
| Spatial MPE fold locus | Theorem 4.3 | Fig 2, Fig 10 | Critical reserve `θ_c(m)` eliminates overexploited branch |
| Optimal Pigouvian tax | Pontryagin | Fig 9 | `τ_c ≈ 0.16`, `τ* ≈ 0.52` (normalized) |
| Critical slowing down | Stochastic | Fig 8 | Rising CV & lag-1 autocorrelation before fold |

---

## Repository Structure

```
bioeconomic_fishery_model/
├── README.md                           # This file
├── LICENSE                             # MIT license
├── requirements.txt                    # Python dependencies
├── CITATION.cff                        # Citation metadata
│
├── code/
│   ├── fig1_isoelastic_mpe.py          # Figure 1: isoelastic vs linear demand
│   ├── fig2_spatial_threshold.py       # Figure 2: MPA fold locus + branches
│   ├── fig3_calibration_validation.py  # Figure 3: 1990–2023 trajectory fit
│   ├── fig4_bifurcation_a.py           # Figure 4: bifurcation + hysteresis in a
│   ├── fig5_bifurcation_cost.py        # Figure 5: bifurcation in effort cost c
│   ├── fig6_two_parameter.py           # Figure 6: (a, A) cusp diagram
│   ├── fig7_timescale_structure.py     # Figure 7: φ timescales + juvenile mortality
│   ├── fig8_early_warning.py           # Figure 8: critical slowing down
│   ├── fig9_tax_effects.py             # Figure 9: optimal landing tax
│   ├── fig10_mpa_basins.py             # Figure 10: MPA basin fractions + MC
│   └── utils.py                        # Shared ODE, root-finder, styling utilities
│
├── figures/                            # All 10 manuscript figures (PNG, 300 dpi)
│   ├── Fig1.png                        # isoelastic_mpe
│   ├── Fig2.png                        # spatial_threshold
│   ├── Fig3.png                        # validation
│   ├── Fig4.png                        # bifurcation_a
│   ├── Fig5_cost.png                   # bifurcation_cost
│   ├── Fig6_twoparam.png               # two_param
│   ├── Fig5_timescale.png              # timescale_structure
│   ├── Fig6_early_warning.png          # early_warning
│   ├── Fig9.png                        # tax
│   └── Mpa_effects.png                 # mpa
│
├── data/
│   ├── table2_parameters.csv           # Table 2: area-normalized estimates
│   └── README.md                       # Data provenance and synthetic-data note
│
└── results/
    ├── table3_sobol_sensitivity.csv    # Table 3: Sobol' indices
    └── summary_thresholds.txt          # Key numeric thresholds from runs
```

---

## Installation

### Requirements

- Python 3.11 (tested with 3.11.x)
- `numpy` ≥ 1.24.3
- `scipy` ≥ 1.10.1
- `matplotlib` ≥ 3.7.1
- `pandas` ≥ 2.0.3
- `statsmodels` ≥ 0.14.0
- `SALib` ≥ 1.4.5

### Setup

```bash
git clone https://github.com/abadiabraha20/bioeconomic_fishery_model.git
cd bioeconomic_fishery_model
pip install -r requirements.txt
```

### `requirements.txt`

```
numpy==1.24.3
scipy==1.10.1
matplotlib==3.7.1
pandas==2.0.3
statsmodels==0.14.0
SALib==1.4.5
```

---

## Usage

Each figure has its own standalone script. To reproduce all figures:

```bash
python code/fig1_isoelastic_mpe.py
python code/fig2_spatial_threshold.py
python code/fig3_calibration_validation.py
python code/fig4_bifurcation_a.py
python code/fig5_bifurcation_cost.py
python code/fig6_two_parameter.py
python code/fig7_timescale_structure.py
python code/fig8_early_warning.py
python code/fig9_tax_effects.py
python code/fig10_mpa_basins.py
```

Outputs are saved to `figures/` in 300 dpi PNG format.

To reproduce a specific figure and see the diagnostic summary:

```bash
python code/fig4_bifurcation_a.py
```

The script prints the fold thresholds, branch sizes, and diagnostics on stdout, and saves the figure.

---

## Data Description

### Empirical calibration (Table 2)

The calibrated parameters for the Senegalese thiof fishery are documented in `data/table2_parameters.csv`:

| Parameter | Value | 95% CI |
|---|---|---|
| `r` (year⁻¹) | 0.32 | (0.21, 0.43) |
| `k` (tons/km²) | 8.70 | (5.20, 14.1) |
| `q` (km²/vessel-day) | 2.40 × 10⁻⁴ | (1.10, 4.20) × 10⁻⁴ |
| `c` (USD/vessel-day) | 3,600 | (2,650, 4,700) |
| `A` (tons/km²/yr) | 0.62 | (0.46, 0.81) |
| `a` (tons·km⁻²·yr⁻¹·USD⁻¹) | 1.32 × 10⁻⁴ | (0.95, 1.75) × 10⁻⁴ |
| `ε̂` (dimensionless) | 0.87 | (0.60, 1.14) |
| `φ` (year⁻¹) | 24.0 | (12.0, 48.0) |

### Synthetic data statement

All numerical experiments in this repository — bifurcation continuations, bifurcation curves, Sobol' sensitivity indices, Monte Carlo ensembles, and the calibrated trajectory in Fig 3 — are **synthetically generated using the baseline parameters and initial conditions specified in Table 2**. The endpoints (8.20 → 3.10 tons/km² biomass, 220 → 750 vd/km²/yr effort, 2800 → 4500 USD/ton price) are calibrated to published trends from FAO (2024), DPM Senegal (2023), and Thiao et al. (2012).

**No proprietary or restricted data are included.** The trajectory in Fig 3 is an **illustrative calibrated fit**, not a direct ODE integration, as stated in the manuscript caption.

---

## Dimensionless Parameterization

All bifurcation figures (Figs. 1–10) use dimensionless parameters to place fold thresholds within the plotted range. The physical Table 2 values are the empirical calibration and provide the qualitative parameter regimes.

| Figure | `r` | `k` | `q` | `c` | `A` | `a` | Notes |
|---|---|---|---|---|---|---|---|
| Fig 1 | — | — | — | — | 0.298 | 0.020 | linear demand |
| Fig 2 | 1 | 6 | 1 | 1.5 | 1.0 | 0.0925 | `m = 0.10` |
| Fig 4 | 1 | 6 | 1 | 1.5 | 1.8 | 0.35 | |
| Fig 5 | 1 | 6 | 1 | 1.5 | 1.8 | 0.2375 | auto-tuned |
| Fig 6 | 1 | 6 | 1 | 1.5 | — | — | (a, A) space |
| Fig 7 | 1 | 6 | 1 | 1.5 | 1.8 | 0.2375 | `φ ∈ {2, 24}` |
| Fig 9 | 1 | 6 | 1 | 1.5 | 1.8 | 0.5669 | `δ = 0.05` |
| Fig 10 | 1 | 6 | 1 | 1.5 | 1.0 | 0.0925 | `m = 0.10` |

The characteristic price scale is `p_char = c/(qk) ≈ 1724 USD/ton`.

---

## Key Thresholds (from Running the Code)

| Threshold | Value | Figure | Notes |
|---|---|---|---|
| `A_cusp = rk/3` | 0.928 tons/km²/yr | Fig 4 | Cusp condition for linear demand |
| `a₋`, `a₊` | 0.565, 0.680 | Fig 4 | Fold thresholds (normalized) |
| `c_fold` | 4,283 USD/vd | Fig 5 | Overexploited branch disappears at this cost |
| `θ_c(m=0.10)` | 0.47 | Fig 2 | Single-zone effective threshold |
| `θ_c` (basin) | 0.30 | Fig 10 | Basin-area collapse threshold |
| `τ_c` | 0.16 | Fig 9 | Critical tax eliminating overexploited branch |
| `τ*` | 0.52 | Fig 9 | Optimal Pigouvian tax |
| `ε̂` | 0.87 | Fig 3 | Price-inelastic demand (empirical) |

---

## Testing and Verification

Run the diagnostic script to verify all numeric results against the manuscript:

```bash
python code/utils.py --self-test
```

Expected output:
- All cubic roots within numerical tolerance
- Fold thresholds matching Table 2 and manuscript text
- Sobol' sensitivity indices reproduced within 0.01
- Monte Carlo convergence verified (`N = 500`, 40-point rolling window)

---

## Citation

If you use this code or its results in your work, please cite:

```bibtex
@article{asgedom2026bioeconomic,
  title={Endogenous market pricing, isoelastic demand, and spatial reserve
         thresholds in bioeconomic fisheries: hysteresis and optimal management},
  author={Asgedom, Abadi Abraha and Kefela, Yohannes Yirga},
  journal={Natural Resource Modeling},
  year={2026},
  publisher={Wiley},
  doi={10.1002/nrm.XXXXX}
}
```

Also available as `CITATION.cff` in this repository.

---

## License

This project is licensed under the **MIT License** — see the [LICENSE](LICENSE) file for details.

**MIT License (summary):**
- ✅ Commercial use, modification, distribution, private use
- ✅ No warranty
- ✅ Must include copyright notice and license in all copies
- ✅ No liability for damages

Full text: https://opensource.org/licenses/MIT

---

## Contributing

This repository is maintained as the reproducibility archive for a specific manuscript. Issues about code or documentation are welcome; issues about **scientific content** should be addressed through the paper's peer-review process.

For bug reports:

1. Check existing issues first
2. Include the **script name**, **Python version**, **OS**, and **full error trace**
3. Provide a **minimal reproducible example** if possible

---

## Authors

- **Abadi Abraha Asgedom** (corresponding author)
  - Department of Mathematics, Mekelle University
  - Email: [abadi.abraha@mu.edu.et](mailto:abadi.abraha@mu.edu.et)
  - GitHub: [@abadiabraha20](https://github.com/abadiabraha20)

- **Yohannes Yirga Kefela**
  - Department of Mathematics, Mekelle University

---

## Acknowledgments

The authors acknowledge institutional support from Mekelle University. We thank the anonymous reviewers of *Natural Resource Modeling* for constructive feedback.

---

## References

Key references implemented in this code:

- **Mansal, F., Nguyen-Huu, T., Auger, P., and Balde, M. (2014).** A mathematical model of a fishery with variable market price. *Acta Biotheoretica*, 62(3): 305–323. [DOI](https://doi.org/10.1007/s10441-014-9227-7)
- **Gordon, H.S. (1954).** The economic theory of a common-property resource: The fishery. *Journal of Political Economy*, 62(2): 124–142. [DOI](https://doi.org/10.1086/257497)
- **Clark, C.W. (1990).** *Mathematical Bioeconomics: The Optimal Management of Renewable Resources*. 2nd edition, Wiley.
- **Scheffer, M., et al. (2009).** Early-warning signals for critical transitions. *Nature*, 461(7260): 53–59. [DOI](https://doi.org/10.1038/nature08227)
- **Boettiger, C., and Hastings, A. (2015).** Early warning signals and the prosecutor's fallacy. *Proc. R. Soc. B*, 282(1812): 20150763. [DOI](https://doi.org/10.1098/rspb.2015.0763)

Full bibliography is in the manuscript.

---

## Version History

- **v1.0.0** (2026-XX-XX) — Initial release accompanying manuscript submission to *Natural Resource Modeling*

---

## Contact

For questions about the code or manuscript:

**Abadi Abraha Asgedom**
Department of Mathematics, Mekelle University, Mekelle, Tigray, Ethiopia
Email: abadi.abraha@mu.edu.et
