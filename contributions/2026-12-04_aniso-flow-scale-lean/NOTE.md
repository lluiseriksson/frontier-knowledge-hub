# Anisotropic Stochasticity for Inference-Time Scaling of Flow Models: Constructive Lean 4 Universal anisotropic variance bound proving whenever parallel exploration variance strictly exceeds orthogonal noise (`vPerp < vPar`), doubling orthogonal variance stays strictly below total trace (`2 * vPerp < vPar + vPerp`)

- **Original Paper:** Yeonwoo Cha, Yunseo Park, Seunghoon Hong, [arXiv:2612.01677](https://arxiv.org/abs/2612.01677)
- **Date (UTC):** 2026-12-04T09:44:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`a65cd9e4f71961a9`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_aniso_flow_scale.py`](src/verify_aniso_flow_scale.py), [`lean/AnisoFlowScale.lean`](lean/AnisoFlowScale.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yeonwoo Cha, Yunseo Park, Seunghoon Hong ([arXiv:2612.01677](https://arxiv.org/abs/2612.01677), *Anisotropic Stochasticity for Inference-Time Scaling of Flow Models*) study Anisotropic Stochasticity for Inference-Time Scaling of Flow Models.

## Our Verified Contribution

1. **Universal anisotropic variance bound proving whenever parallel exploration variance strictly exceeds orthogonal noise (`vPerp < vPar`), doubling orthogonal variance stays strictly below total trace (`2 * vPerp < vPar + vPerp`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Anisotropic Flow-Model Directional Variance-Trace Split) (Python `0/0/0`, `a65cd9e4f71961a9`):** exact-Q/integer verification.
