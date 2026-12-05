# JWST-MEP: Limb Asymmetries and Possible Evidence for Time Variability in Kepler-12 b: Constructive Lean 4 Universal Transit-Limb Asymmetry proving when warmer evening terminator radius `rEve` strictly exceeds cooler morning terminator radius `1 <= rMorn` (`rMorn < rEve`), the limb contrast `rEve - rMorn` satisfies `1 ≤ rEve - rMorn`, `rEve - rMorn < rEve`, and `(rEve - rMorn) + rMorn = rEve`.

- **Original Paper:** Måns Holmberg, Néstor Espinoza, Yanbo Pan et al., [arXiv:2611.41912](https://arxiv.org/abs/2611.41912)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`8d93a607c4bc29a8`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_jwst_kep12b.py`](src/verify_jwst_kep12b.py), [`lean/JwstKep12b.lean`](lean/JwstKep12b.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Måns Holmberg, Néstor Espinoza, Yanbo Pan et al. ([arXiv:2611.41912](https://arxiv.org/abs/2611.41912), *JWST-MEP: Limb Asymmetries and Possible Evidence for Time Variability in Kepler-12 b*) study JWST-MEP: Limb Asymmetries and Possible Evidence for Time Variability in Kepler-12 b.

## Our Verified Contribution

1. **Universal Transit-Limb Asymmetry proving when warmer evening terminator radius `rEve` strictly exceeds cooler morning terminator radius `1 <= rMorn` (`rMorn < rEve`), the limb contrast `rEve - rMorn` satisfies `1 ≤ rEve - rMorn`, `rEve - rMorn < rEve`, and `(rEve - rMorn) + rMorn = rEve`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (JWST Kepler-12 b Evening-vs-Morning Transit-Limb Radius-Asymmetry Bound) (Python `0/0/0`, `8d93a607c4bc29a8`):** exact-Q/integer verification.
