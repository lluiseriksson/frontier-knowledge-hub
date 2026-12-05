# Incorporating Merger Orbit Effects into Bulge Formation in Semi-Analytic Model GAEA: Constructive Lean 4 Universal Bulge-to-Total Mass Partition proving total galaxy stellar mass `mTot = mBlg + mDsk` combining merger-built bulge `mBlg` and surviving stellar disk `1 <= mDsk` satisfies `mBlg < mTot` and `mTot - mBlg = mDsk`.

- **Original Paper:** Lizhi Xie, Lan Wang, Gabriella De Lucia et al., [arXiv:2611.37851](https://arxiv.org/abs/2611.37851)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`89e899f555ffe346`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_gaea_bulge_mrg.py`](src/verify_gaea_bulge_mrg.py), [`lean/GaeaBulgeMrg.lean`](lean/GaeaBulgeMrg.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Lizhi Xie, Lan Wang, Gabriella De Lucia et al. ([arXiv:2611.37851](https://arxiv.org/abs/2611.37851), *Incorporating Merger Orbit Effects into Bulge Formation in Semi-Analytic Model GAEA*) study Incorporating Merger Orbit Effects into Bulge Formation in Semi-Analytic Model GAEA.

## Our Verified Contribution

1. **Universal Bulge-to-Total Mass Partition proving total galaxy stellar mass `mTot = mBlg + mDsk` combining merger-built bulge `mBlg` and surviving stellar disk `1 <= mDsk` satisfies `mBlg < mTot` and `mTot - mBlg = mDsk`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (GAEA Semi-Analytic Galaxy Bulge-Plus-Disk Stellar-Mass Conservation) (Python `0/0/0`, `89e899f555ffe346`):** exact-Q/integer verification.
