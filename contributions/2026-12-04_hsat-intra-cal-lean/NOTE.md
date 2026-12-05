# In-orbit Intra-calibration of a Hyperspectral Satellite Constellation: Constructive Lean 4 Universal Constellation Pairwise-Link Parity proving `2 <= s` hyperspectral satellites form `s * (s - 1)` directed intra-calibration pairs that are always even (`(s * (s - 1)) % 2 = 0`) with `2 ≤ s * (s - 1)`.

- **Original Paper:** Aria Alinejad, Cameron L. Penne, Dennis D. Langer et al., [arXiv:2611.37313](https://arxiv.org/abs/2611.37313)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`12f721d4c73dbaac`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_hsat_intra_cal.py`](src/verify_hsat_intra_cal.py), [`lean/HsatIntraCal.lean`](lean/HsatIntraCal.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Aria Alinejad, Cameron L. Penne, Dennis D. Langer et al. ([arXiv:2611.37313](https://arxiv.org/abs/2611.37313), *In-orbit Intra-calibration of a Hyperspectral Satellite Constellation*) study In-orbit Intra-calibration of a Hyperspectral Satellite Constellation.

## Our Verified Contribution

1. **Universal Constellation Pairwise-Link Parity proving `2 <= s` hyperspectral satellites form `s * (s - 1)` directed intra-calibration pairs that are always even (`(s * (s - 1)) % 2 = 0`) with `2 ≤ s * (s - 1)`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Hyperspectral Satellite-Constellation Pairwise Cross-Calibration Parity) (Python `0/0/0`, `12f721d4c73dbaac`):** exact-Q/integer verification.
