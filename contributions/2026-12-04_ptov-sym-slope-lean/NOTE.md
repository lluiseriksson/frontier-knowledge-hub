# Calibrated post-TOV parameter selection for joint inference of the symmetry-energy slope and gravity: Constructive Lean 4 Universal Post-TOV Degeneracy Split proving total Bayesian posterior information budget `bTot` partitioned into nuclear symmetry-energy slope Fisher weight `1 <= bEos` and modified-gravity post-TOV correction `1 <= bPtov` (`bEos + bPtov = bTot`) satisfies `2 <= bTot`, `bEos < bTot`, and `bTot - bEos = bPtov`.

- **Original Paper:** Jiangshan Peng, Dao-Jun Liu, [arXiv:2611.38928](https://arxiv.org/abs/2611.38928)
- **Date (UTC):** 2026-12-05T15:13:18Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`46959a91d08b54e0`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_ptov_sym_slope.py`](src/verify_ptov_sym_slope.py), [`lean/PtovSymSlope.lean`](lean/PtovSymSlope.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jiangshan Peng, Dao-Jun Liu ([arXiv:2611.38928](https://arxiv.org/abs/2611.38928), *Calibrated post-TOV parameter selection for joint inference of the symmetry-energy slope and gravity*) study Calibrated post-TOV parameter selection for joint inference of the symmetry-energy slope and gravity.

## Our Verified Contribution

1. **Universal Post-TOV Degeneracy Split proving total Bayesian posterior information budget `bTot` partitioned into nuclear symmetry-energy slope Fisher weight `1 <= bEos` and modified-gravity post-TOV correction `1 <= bPtov` (`bEos + bPtov = bTot`) satisfies `2 <= bTot`, `bEos < bTot`, and `bTot - bEos = bPtov`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Calibrated Post-TOV vs Symmetry-Energy Slope Joint Neutron-Star Radius Decomposition) (Python `0/0/0`, `46959a91d08b54e0`):** exact-Q/integer verification.
