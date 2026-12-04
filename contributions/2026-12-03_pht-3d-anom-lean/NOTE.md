# A Label-Free Rule for Choosing Between Fixed, Shaped, and Adaptive Pseudo-Anomaly Sampling in 3D Anomaly Detection: Constructive Lean 4 Universal 3-way selector dominance proving choosing the highest-performing sampling regime among fixed (`a`), shaped (`b`), and adaptive (`c`) (`max a (max b c)`) dominates every individual strategy

- **Original Paper:** Ali Balapour, Faraz Hach, [arXiv:2612.02950](https://arxiv.org/abs/2612.02950)
- **Date (UTC):** 2026-12-04T04:51:30Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`cd024bdff6944099`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_pht_3d_anom.py`](src/verify_pht_3d_anom.py), [`lean/Pht3dAnom.lean`](lean/Pht3dAnom.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ali Balapour, Faraz Hach ([arXiv:2612.02950](https://arxiv.org/abs/2612.02950), *A Label-Free Rule for Choosing Between Fixed, Shaped, and Adaptive Pseudo-Anomaly Sampling in 3D Anomaly Detection*) study A Label-Free Rule for Choosing Between Fixed, Shaped, and Adaptive Pseudo-Anomaly Sampling in 3D Anomaly Detection.

## Our Verified Contribution

1. **Universal 3-way selector dominance proving choosing the highest-performing sampling regime among fixed (`a`), shaped (`b`), and adaptive (`c`) (`max a (max b c)`) dominates every individual strategy (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (PHT Tri-Regime Pseudo-Anomaly Sampling Selector Dominance) (Python `0/0/0`, `cd024bdff6944099`):** exact-Q/integer verification.
