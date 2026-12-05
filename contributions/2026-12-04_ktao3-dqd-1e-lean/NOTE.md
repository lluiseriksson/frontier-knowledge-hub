# KTaO$_3$-based Double Quantum Dots in the single-electron limit: Constructive Lean 4 Universal Double-Dot Charge Conservation proving total DQD charge-stability occupation `nTot` summed across left dot `nL` and right dot `1 <= nR` (`nL + nR = nTot`) satisfies `nL < nTot` and `nTot - nL = nR`.

- **Original Paper:** Sayanwita Biswas, Jiangfeng Yang, Prithwijit Mandal et al., [arXiv:2611.36901](https://arxiv.org/abs/2611.36901)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`00411e07878b3f5d`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_ktao3_dqd_1e.py`](src/verify_ktao3_dqd_1e.py), [`lean/Ktao3Dqd1e.lean`](lean/Ktao3Dqd1e.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Sayanwita Biswas, Jiangfeng Yang, Prithwijit Mandal et al. ([arXiv:2611.36901](https://arxiv.org/abs/2611.36901), *KTaO$_3$-based Double Quantum Dots in the single-electron limit*) study KTaO$_3$-based Double Quantum Dots in the single-electron limit.

## Our Verified Contribution

1. **Universal Double-Dot Charge Conservation proving total DQD charge-stability occupation `nTot` summed across left dot `nL` and right dot `1 <= nR` (`nL + nR = nTot`) satisfies `nL < nTot` and `nTot - nL = nR`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (KTaO3 Oxide Double-Quantum-Dot Left-Right Electron-Occupation Conservation) (Python `0/0/0`, `00411e07878b3f5d`):** exact-Q/integer verification.
