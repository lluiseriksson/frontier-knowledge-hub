# FoundationFlow: Simple, Direct, and Zero-Shot Scene Flow Estimation: Constructive Lean 4 Universal rigid/pointwise scene-flow cycle identity proving forward displacement `p1 - p0` reconstructs target position `p0 + (p1 - p0) = p1` and cancels backward displacement `(p1 - p0) + (p0 - p1) = 0` on `Int`

- **Original Paper:** Tianwei Shen, Aleksandr Efitorov, Zixi Liu, Daniel Zou, Soha Pouya, Stan Birchfield, [arXiv:2612.02196](https://arxiv.org/abs/2612.02196)
- **Date (UTC):** 2026-12-04T09:44:23Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`0f85325ca262366a`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_foundationflow_3d.py`](src/verify_foundationflow_3d.py), [`lean/Foundationflow3d.lean`](lean/Foundationflow3d.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Tianwei Shen, Aleksandr Efitorov, Zixi Liu, Daniel Zou, Soha Pouya, Stan Birchfield ([arXiv:2612.02196](https://arxiv.org/abs/2612.02196), *FoundationFlow: Simple, Direct, and Zero-Shot Scene Flow Estimation*) study FoundationFlow: Simple, Direct, and Zero-Shot Scene Flow Estimation.

## Our Verified Contribution

1. **Universal rigid/pointwise scene-flow cycle identity proving forward displacement `p1 - p0` reconstructs target position `p0 + (p1 - p0) = p1` and cancels backward displacement `(p1 - p0) + (p0 - p1) = 0` on `Int` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (FoundationFlow 3D Scene-Flow Forward-Backward Cycle-Consistency Identity) (Python `0/0/0`, `0f85325ca262366a`):** exact-Q/integer verification.
