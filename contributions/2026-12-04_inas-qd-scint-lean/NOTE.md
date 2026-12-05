# InAs Quantum Dot Scintillation Detector for Ultrafast Tracking Applications: Constructive Lean 4 Universal Tracking Dead-Time Savings proving ultrafast QD decay time `tQD < tStd` over `1 <= N` particle hits strictly cuts cumulative dead time `N * tQD < N * tStd` by exact `N * (tStd - tQD)`

- **Original Paper:** Tushar Mahajan, Gyana Biswal, Michael Yakimov, Vadim Tokranov, Michael Hedges, Pavel Murat, Lilian Casias, Sadhvikas Addamane, Serge Oktyabrsky, [arXiv:2612.04566](https://arxiv.org/abs/2612.04566)
- **Date (UTC):** 2026-12-05T06:45:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`e29c89c83ed821e9`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_inas_qd_scint.py`](src/verify_inas_qd_scint.py), [`lean/InasQdScint.lean`](lean/InasQdScint.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Tushar Mahajan, Gyana Biswal, Michael Yakimov, Vadim Tokranov, Michael Hedges, Pavel Murat, Lilian Casias, Sadhvikas Addamane, Serge Oktyabrsky ([arXiv:2612.04566](https://arxiv.org/abs/2612.04566), *InAs Quantum Dot Scintillation Detector for Ultrafast Tracking Applications*) study InAs Quantum Dot Scintillation Detector for Ultrafast Tracking Applications.

## Our Verified Contribution

1. **Universal Tracking Dead-Time Savings proving ultrafast QD decay time `tQD < tStd` over `1 <= N` particle hits strictly cuts cumulative dead time `N * tQD < N * tStd` by exact `N * (tStd - tQD)` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (InAs Quantum-Dot Scintillator Ultrafast Dead-Time Reduction) (Python `0/0/0`, `e29c89c83ed821e9`):** exact-Q/integer verification.
