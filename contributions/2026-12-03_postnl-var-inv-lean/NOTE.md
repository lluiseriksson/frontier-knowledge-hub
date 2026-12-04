# Globally Certifiable Fixed-Dynamics Inverse-Map Estimation For Post-Nonlinear VAR Models: Constructive Lean 4 Universal inverse-map certification criterion proving the signed state-reconstruction error `yInv - yTrue` on `Int` vanishes IFF the estimated post-nonlinear inverse recovers the exact latent VAR trajectory (`yInv = yTrue`)

- **Original Paper:** Luis M. Lopez-Ramos, Antonio G. Marques, Baltasar Beferull-Lozano, [arXiv:2612.02187](https://arxiv.org/abs/2612.02187)
- **Date (UTC):** 2026-12-04T07:16:55Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`9c19a70ff35d57e0`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_postnl_var_inv.py`](src/verify_postnl_var_inv.py), [`lean/PostnlVarInv.lean`](lean/PostnlVarInv.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Luis M. Lopez-Ramos, Antonio G. Marques, Baltasar Beferull-Lozano ([arXiv:2612.02187](https://arxiv.org/abs/2612.02187), *Globally Certifiable Fixed-Dynamics Inverse-Map Estimation For Post-Nonlinear VAR Models*) study Globally Certifiable Fixed-Dynamics Inverse-Map Estimation For Post-Nonlinear VAR Models.

## Our Verified Contribution

1. **Universal inverse-map certification criterion proving the signed state-reconstruction error `yInv - yTrue` on `Int` vanishes IFF the estimated post-nonlinear inverse recovers the exact latent VAR trajectory (`yInv = yTrue`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Post-Nonlinear VAR Fixed-Dynamics Inverse-Map Zero-Residual Equivalence) (Python `0/0/0`, `9c19a70ff35d57e0`):** exact-Q/integer verification.
