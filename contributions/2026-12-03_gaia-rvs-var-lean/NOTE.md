# Gaia Data Release 4: Statistical parameters for radial velocity, line broadening, and RVS magnitude time series: Constructive Lean 4 Universal 3-epoch RV dispersion theorem (`S = (v1 - m)² + (v2 - m)² + (v3 - m)²`)

- **Original Paper:** A. Lobel, K. Benson, L. Guy, G. M. Seabroke, M. Smith, P. Sartoretti, [arXiv:2612.02866](https://arxiv.org/abs/2612.02866)
- **Date (UTC):** 2026-12-03T22:41:06Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`0201f0a6ea84eddf`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_gaia_rvs_var.py`](src/verify_gaia_rvs_var.py), [`lean/GaiaRvsVar.lean`](lean/GaiaRvsVar.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

A. Lobel, K. Benson, L. Guy, G. M. Seabroke, M. Smith, P. Sartoretti ([arXiv:2612.02866](https://arxiv.org/abs/2612.02866), *Gaia Data Release 4: Statistical parameters for radial velocity, line broadening, and RVS magnitude time series*) study Gaia Data Release 4: Statistical parameters for radial velocity, line broadening, and RVS magnitude time series.

## Our Verified Contribution

1. **Universal 3-epoch RV dispersion theorem (`S = (v1 - m)² + (v2 - m)² + (v3 - m)²`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Gaia DR4 RVS Time-Series Statistics: 3-Epoch RV Variance Equivalence) (Python `0/0/0`, `0201f0a6ea84eddf`):** exact-Q/integer verification.
