# Hierarchical Calibration for Bayesian Inference of Stellar Metallicities and Unresolved Binarity across Heterogeneous Photometric Surveys: Constructive Lean 4 Universal unresolved-binary flux bound proving any positive secondary companion (`1 <= fComp`) strictly increases observed combined photometric flux above the single-star baseline (`fPrim < fPrim + fComp`), and equals at most twice primary flux for equal-mass twins (`fComp <= fPrim -> fPrim + fComp <= 2 * fPrim`)

- **Original Paper:** Deokkeun An, [arXiv:2612.01029](https://arxiv.org/abs/2612.01029)
- **Date (UTC):** 2026-12-04T07:17:18Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`fdddea006318e219`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_stellar_metal_bin.py`](src/verify_stellar_metal_bin.py), [`lean/StellarMetalBin.lean`](lean/StellarMetalBin.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Deokkeun An ([arXiv:2612.01029](https://arxiv.org/abs/2612.01029), *Hierarchical Calibration for Bayesian Inference of Stellar Metallicities and Unresolved Binarity across Heterogeneous Photometric Surveys*) study Hierarchical Calibration for Bayesian Inference of Stellar Metallicities and Unresolved Binarity across Heterogeneous Photometric Surveys.

## Our Verified Contribution

1. **Universal unresolved-binary flux bound proving any positive secondary companion (`1 <= fComp`) strictly increases observed combined photometric flux above the single-star baseline (`fPrim < fPrim + fComp`), and equals at most twice primary flux for equal-mass twins (`fComp <= fPrim -> fPrim + fComp <= 2 * fPrim`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Unresolved-Binary Stellar-Flux Excess & Photometric Brightening Law) (Python `0/0/0`, `fdddea006318e219`):** exact-Q/integer verification.
