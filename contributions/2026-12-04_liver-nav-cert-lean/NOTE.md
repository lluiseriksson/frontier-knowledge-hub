# Observability-Aware Surface-Driven Liver Navigation: Calibrated Per-Target Certificates and Sensing Decisions: Constructive Lean 4 Universal Per-Target Certificate Safety Bound proving that when nominal registration error `eNom` plus calibrated uncertainty radius `rCert` fits within clinical safety margin `mSafe` (`eNom + rCert <= mSafe`), any tightened sensing radius `rCert' <= rCert` preserves `eNom + rCert' <= mSafe`

- **Original Paper:** Bowen Xiang, Haoran Zhang, [arXiv:2612.04794](https://arxiv.org/abs/2612.04794)
- **Date (UTC):** 2026-12-04T18:59:12Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`9b71a289a8221946`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_liver_nav_cert.py`](src/verify_liver_nav_cert.py), [`lean/LiverNavCert.lean`](lean/LiverNavCert.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Bowen Xiang, Haoran Zhang ([arXiv:2612.04794](https://arxiv.org/abs/2612.04794), *Observability-Aware Surface-Driven Liver Navigation: Calibrated Per-Target Certificates and Sensing Decisions*) study Observability-Aware Surface-Driven Liver Navigation: Calibrated Per-Target Certificates and Sensing Decisions.

## Our Verified Contribution

1. **Universal Per-Target Certificate Safety Bound proving that when nominal registration error `eNom` plus calibrated uncertainty radius `rCert` fits within clinical safety margin `mSafe` (`eNom + rCert <= mSafe`), any tightened sensing radius `rCert' <= rCert` preserves `eNom + rCert' <= mSafe` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Observability-Aware Liver Navigation Calibrated Target-Certificate Margin) (Python `0/0/0`, `9b71a289a8221946`):** exact-Q/integer verification.
