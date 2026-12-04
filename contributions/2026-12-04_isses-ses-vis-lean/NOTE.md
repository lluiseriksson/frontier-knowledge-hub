# ISSES: Real-Time Visualization of Solvent-Excluded Surfaces via Image-Space Construction: Constructive Lean 4 Universal Solvent-Probe Radius Dominance proving inflating atomic van der Waals radius `rVdw` by positive solvent probe `rProbe >= 1` (`rSas = rVdw + rProbe`) strictly enlarges cross-sectional disk area `rVdw * rVdw < rSas * rSas`

- **Original Paper:** Donggang Jia, Martina Rasch, Ivan Viola, [arXiv:2612.05543](https://arxiv.org/abs/2612.05543)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`91742c5829bd1100`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_isses_ses_vis.py`](src/verify_isses_ses_vis.py), [`lean/IssesSesVis.lean`](lean/IssesSesVis.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Donggang Jia, Martina Rasch, Ivan Viola ([arXiv:2612.05543](https://arxiv.org/abs/2612.05543), *ISSES: Real-Time Visualization of Solvent-Excluded Surfaces via Image-Space Construction*) study ISSES: Real-Time Visualization of Solvent-Excluded Surfaces via Image-Space Construction.

## Our Verified Contribution

1. **Universal Solvent-Probe Radius Dominance proving inflating atomic van der Waals radius `rVdw` by positive solvent probe `rProbe >= 1` (`rSas = rVdw + rProbe`) strictly enlarges cross-sectional disk area `rVdw * rVdw < rSas * rSas` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (ISSES Solvent-Excluded Surface Probe-Inflation Radius Monotonicity) (Python `0/0/0`, `91742c5829bd1100`):** exact-Q/integer verification.
