# Mechanized Verification of q-Pulse Rectifier Voltage Equations in ACL2(r): Certified Results and a Refined Roadmap: Constructive Lean 4 Universal Multi-Pulse Harmonic-Separation Bound proving raising rectifier pulse count `q1 < q2` on mains frequency `f >= 1` strictly shifts the lowest DC ripple harmonic upward `q1 * f < q2 * f` by exact `(q2 - q1) * f`

- **Original Paper:** Pablo Oscar Cayuela (Universidad Tecnológica Nacional, Córdoba, Argentina), [arXiv:2612.05753](https://arxiv.org/abs/2612.05753)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`0b761ace8243a47e`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_qpulse_rect_acl2.py`](src/verify_qpulse_rect_acl2.py), [`lean/QpulseRectAcl2.lean`](lean/QpulseRectAcl2.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Pablo Oscar Cayuela (Universidad Tecnológica Nacional, Córdoba, Argentina) ([arXiv:2612.05753](https://arxiv.org/abs/2612.05753), *Mechanized Verification of q-Pulse Rectifier Voltage Equations in ACL2(r): Certified Results and a Refined Roadmap*) study Mechanized Verification of q-Pulse Rectifier Voltage Equations in ACL2(r): Certified Results and a Refined Roadmap.

## Our Verified Contribution

1. **Universal Multi-Pulse Harmonic-Separation Bound proving raising rectifier pulse count `q1 < q2` on mains frequency `f >= 1` strictly shifts the lowest DC ripple harmonic upward `q1 * f < q2 * f` by exact `(q2 - q1) * f` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (q-Pulse Rectifier Dominant Ripple-Harmonic Frequency Scaling) (Python `0/0/0`, `0b761ace8243a47e`):** exact-Q/integer verification.
