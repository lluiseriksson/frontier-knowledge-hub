# Elastic energy and torsional oscillations in strongly magnetized neutron star crusts with superheavy nuclei: Constructive Lean 4 Universal Crustal Torsional Ladder proving for multipole `2 <= ell`, stepping `ell -> ell + 1` strictly elevates squared torsional shear frequency `(ell - 1) * (ell + 2) < ell * (ell + 3)` by exact step `2 * ell + 2`.

- **Original Paper:** Bin Hong, ZhongZhou Ren, [arXiv:2612.05690](https://arxiv.org/abs/2612.05690)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`5833b6ad6e7fc794`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_ns_crust_tors.py`](src/verify_ns_crust_tors.py), [`lean/NsCrustTors.lean`](lean/NsCrustTors.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Bin Hong, ZhongZhou Ren ([arXiv:2612.05690](https://arxiv.org/abs/2612.05690), *Elastic energy and torsional oscillations in strongly magnetized neutron star crusts with superheavy nuclei*) study Elastic energy and torsional oscillations in strongly magnetized neutron star crusts with superheavy nuclei.

## Our Verified Contribution

1. **Universal Crustal Torsional Ladder proving for multipole `2 <= ell`, stepping `ell -> ell + 1` strictly elevates squared torsional shear frequency `(ell - 1) * (ell + 2) < ell * (ell + 3)` by exact step `2 * ell + 2`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Neutron-Star Crust Torsional Shear-Mode Multipole Eigenvalue Ordering) (Python `0/0/0`, `5833b6ad6e7fc794`):** exact-Q/integer verification.
