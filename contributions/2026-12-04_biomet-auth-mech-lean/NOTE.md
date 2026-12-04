# Biometric Authentication Mechanisms: Constructive Lean 4 Universal Biometric Error-Rate Sandwich proving that for false-accept rate `far` and false-reject rate `frr`, doubled half-total error `far + frr` satisfies `2 * min far frr <= far + frr ∧ far + frr <= 2 * max far frr`

- **Original Paper:** Dor Malka, Ittay Eyal, [arXiv:2612.05365](https://arxiv.org/abs/2612.05365)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`0e9e5a0f9d11f704`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_biomet_auth_mech.py`](src/verify_biomet_auth_mech.py), [`lean/BiometAuthMech.lean`](lean/BiometAuthMech.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Dor Malka, Ittay Eyal ([arXiv:2612.05365](https://arxiv.org/abs/2612.05365), *Biometric Authentication Mechanisms*) study Biometric Authentication Mechanisms.

## Our Verified Contribution

1. **Universal Biometric Error-Rate Sandwich proving that for false-accept rate `far` and false-reject rate `frr`, doubled half-total error `far + frr` satisfies `2 * min far frr <= far + frr ∧ far + frr <= 2 * max far frr` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Biometric Authentication FAR-FRR Half-Total-Error-Rate Sandwich Bound) (Python `0/0/0`, `0e9e5a0f9d11f704`):** exact-Q/integer verification.
