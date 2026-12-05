# Models of the declining ionizing emissivity near the end of reionization: Constructive Lean 4 Universal Emissivity-Decline Gap proving late-reionization emissivity `1 <= eLate` strictly below peak z~7 emissivity `ePeak` (`eLate < ePeak`) exhibits decline `1 ≤ ePeak - eLate`, `ePeak - eLate < ePeak`, and `(ePeak - eLate) + eLate = ePeak`.

- **Original Paper:** Anson D'Aloisio, Nayan A. Camalon, L. Y. Aaron Yung et al., [arXiv:2611.38158](https://arxiv.org/abs/2611.38158)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`a5046f3476ed44fc`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_eor_decl_em.py`](src/verify_eor_decl_em.py), [`lean/EorDeclEm.lean`](lean/EorDeclEm.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Anson D'Aloisio, Nayan A. Camalon, L. Y. Aaron Yung et al. ([arXiv:2611.38158](https://arxiv.org/abs/2611.38158), *Models of the declining ionizing emissivity near the end of reionization*) study Models of the declining ionizing emissivity near the end of reionization.

## Our Verified Contribution

1. **Universal Emissivity-Decline Gap proving late-reionization emissivity `1 <= eLate` strictly below peak z~7 emissivity `ePeak` (`eLate < ePeak`) exhibits decline `1 ≤ ePeak - eLate`, `ePeak - eLate < ePeak`, and `(ePeak - eLate) + eLate = ePeak`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (End-of-Reionization Declining Ionizing-Emissivity Reduction Bound) (Python `0/0/0`, `a5046f3476ed44fc`):** exact-Q/integer verification.
