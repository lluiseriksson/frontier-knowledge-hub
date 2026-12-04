# PRISM-RF: Cross-Domain RF Fingerprinting With Bounded Phase-Residual Interaction Toward Emitter Attribution in SAGIN: Constructive Lean 4 Universal bounded-residual equivalence proving a cross-domain RF phase residual `r : Int` lies inside symmetric bound `-B <= r <= B` IFF both nonnegativity margins hold (`0 <= r + B /\ 0 <= B - r`)

- **Original Paper:** Zhihan Zeng, Kaihe Wang, Zhongpei Zhang, Tomoaki Ohtsuki, Guan Gui, [arXiv:2612.01621](https://arxiv.org/abs/2612.01621)
- **Date (UTC):** 2026-12-04T07:17:05Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`5bbb18357f254162`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_prism_rf_sagin.py`](src/verify_prism_rf_sagin.py), [`lean/PrismRfSagin.lean`](lean/PrismRfSagin.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Zhihan Zeng, Kaihe Wang, Zhongpei Zhang, Tomoaki Ohtsuki, Guan Gui ([arXiv:2612.01621](https://arxiv.org/abs/2612.01621), *PRISM-RF: Cross-Domain RF Fingerprinting With Bounded Phase-Residual Interaction Toward Emitter Attribution in SAGIN*) study PRISM-RF: Cross-Domain RF Fingerprinting With Bounded Phase-Residual Interaction Toward Emitter Attribution in SAGIN.

## Our Verified Contribution

1. **Universal bounded-residual equivalence proving a cross-domain RF phase residual `r : Int` lies inside symmetric bound `-B <= r <= B` IFF both nonnegativity margins hold (`0 <= r + B /\ 0 <= B - r`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (PRISM-RF Bounded Phase-Residual Symmetric Envelope Equivalence) (Python `0/0/0`, `5bbb18357f254162`):** exact-Q/integer verification.
