# Trust-Aware Safe Manipulator Control in Robot-To-Human Handovers: Constructive Lean 4 Universal trust-envelope invariance proving that a clamped positive trust update `min Tmax (T + d)` from `T <= Tmax` preserves both upper ceiling `<= Tmax` and monotone non-decrease `T <= min Tmax (T + d)`

- **Original Paper:** Ariana Spalter, Maria Charitidou, John S. Baras, Laura M. Hiatt, [arXiv:2612.02811](https://arxiv.org/abs/2612.02811)
- **Date (UTC):** 2026-12-04T02:34:57Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`b45e71843c4832c1`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_trust_r2h_handover.py`](src/verify_trust_r2h_handover.py), [`lean/TrustR2hHandover.lean`](lean/TrustR2hHandover.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ariana Spalter, Maria Charitidou, John S. Baras, Laura M. Hiatt ([arXiv:2612.02811](https://arxiv.org/abs/2612.02811), *Trust-Aware Safe Manipulator Control in Robot-To-Human Handovers*) study Trust-Aware Safe Manipulator Control in Robot-To-Human Handovers.

## Our Verified Contribution

1. **Universal trust-envelope invariance proving that a clamped positive trust update `min Tmax (T + d)` from `T <= Tmax` preserves both upper ceiling `<= Tmax` and monotone non-decrease `T <= min Tmax (T + d)` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Robot-to-Human Handover Bounded Trust-State Invariance Theorem) (Python `0/0/0`, `b45e71843c4832c1`):** exact-Q/integer verification.
