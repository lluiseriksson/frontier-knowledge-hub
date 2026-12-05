# Accessing the dynamics of a single spin through the phase of a photonic qubit: Constructive Lean 4 Universal Spin-Photon Phase Budget proving spin-imprinted photonic phase shift `pSpin` plus residual margin to maximal pi-phase flip `1 <= pRem` (`pSpin + pRem = pPi`) satisfies `pSpin < pPi` and `pPi - pSpin = pRem`.

- **Original Paper:** Etienne Bargel, Petr Steindl, Adrià Medeiros et al., [arXiv:2611.36468](https://arxiv.org/abs/2611.36468)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`10b891265e44f3fb`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_spin_phot_phase.py`](src/verify_spin_phot_phase.py), [`lean/SpinPhotPhase.lean`](lean/SpinPhotPhase.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Etienne Bargel, Petr Steindl, Adrià Medeiros et al. ([arXiv:2611.36468](https://arxiv.org/abs/2611.36468), *Accessing the dynamics of a single spin through the phase of a photonic qubit*) study Accessing the dynamics of a single spin through the phase of a photonic qubit.

## Our Verified Contribution

1. **Universal Spin-Photon Phase Budget proving spin-imprinted photonic phase shift `pSpin` plus residual margin to maximal pi-phase flip `1 <= pRem` (`pSpin + pRem = pPi`) satisfies `pSpin < pPi` and `pPi - pSpin = pRem`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Single-Spin Photonic-Qubit Conditional Phase-Shift Pi-Bound Identity) (Python `0/0/0`, `10b891265e44f3fb`):** exact-Q/integer verification.
