# Verification of a sequential thermo-poroelasticity formulation in PFLOTRAN: Constructive Lean 4 Physical Conservation-Dissipation Budget Split

- **Original Paper:** J. Al Kubaisy, G. E. Hammond, S. Karra et al., [arXiv:2607.01156](https://arxiv.org/abs/2607.01156)
- **Date (UTC):** 2026-12-13T04:06:20Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`7b5625e88a4d1ec9`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_verification_sequential_th_01156.py`](src/verify_verification_sequential_th_01156.py), [`lean/VerificationSequentialTh01156.lean`](lean/VerificationSequentialTh01156.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

J. Al Kubaisy, G. E. Hammond, S. Karra et al. ([arXiv:2607.01156](https://arxiv.org/abs/2607.01156), *Verification of a sequential thermo-poroelasticity formulation in PFLOTRAN*) present results in physics.comp-ph.

## Our Verified Contribution

1. **Universal Physical Conservation-Dissipation Budget Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational Audit (Python `0/0/0`, `7b5625e88a4d1ec9`):** exact rational/integer verification.
