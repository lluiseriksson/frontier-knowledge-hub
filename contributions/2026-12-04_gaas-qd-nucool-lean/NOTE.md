# Cooling of the nuclear spin system in GaAs/AlGaAs semiconductor quantum dots by low-field optical pumping and adiabatic demagnetization: Constructive Lean 4 Universal Isentropic Demagnetization Cooling Bound proving ramping magnetic field down `bFin < bInit` at constant `B/T` (i.e., `bInit * tFin = bFin * tInit`) with `1 <= tInit` strictly cools the nuclear spin bath `bFin * tInit < bInit * tInit` by exact drop `(bInit - bFin) * tInit`.

- **Original Paper:** V. M. Litvyak, P. S. Bazhin, K. V. Kavokin, M. Morassi, A. Lemaitre, M. Vladimirova, [arXiv:2612.05884](https://arxiv.org/abs/2612.05884)
- **Date (UTC):** 2026-12-05T06:45:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`2090616957617637`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_gaas_qd_nucool.py`](src/verify_gaas_qd_nucool.py), [`lean/GaasQdNucool.lean`](lean/GaasQdNucool.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

V. M. Litvyak, P. S. Bazhin, K. V. Kavokin, M. Morassi, A. Lemaitre, M. Vladimirova ([arXiv:2612.05884](https://arxiv.org/abs/2612.05884), *Cooling of the nuclear spin system in GaAs/AlGaAs semiconductor quantum dots by low-field optical pumping and adiabatic demagnetization*) study Cooling of the nuclear spin system in GaAs/AlGaAs semiconductor quantum dots by low-field optical pumping and adiabatic demagnetization.

## Our Verified Contribution

1. **Universal Isentropic Demagnetization Cooling Bound proving ramping magnetic field down `bFin < bInit` at constant `B/T` (i.e., `bInit * tFin = bFin * tInit`) with `1 <= tInit` strictly cools the nuclear spin bath `bFin * tInit < bInit * tInit` by exact drop `(bInit - bFin) * tInit`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (GaAs Quantum-Dot Nuclear Spin Adiabatic Demagnetization Cooling Law) (Python `0/0/0`, `2090616957617637`):** exact-Q/integer verification.
