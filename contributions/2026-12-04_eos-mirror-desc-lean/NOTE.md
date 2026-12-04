# The Edge of Stability Modifies Non-Euclidean Mirror Descent Geometries: Constructive Lean 4 Universal EoS Stability-Zone Persistence proving that when mirror-descent step `etaNum / etaDen` and Bregman sharpness `L` satisfy `etaNum * L <= 2 * etaDen`, any smaller step `etaNum' <= etaNum` and curvature `L' <= L` remain inside the stability zone `etaNum' * L' <= 2 * etaDen`

- **Original Paper:** Salah R. Chikhi, [arXiv:2612.04880](https://arxiv.org/abs/2612.04880)
- **Date (UTC):** 2026-12-04T18:59:30Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`f10cbf69cd5c7682`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_eos_mirror_desc.py`](src/verify_eos_mirror_desc.py), [`lean/EosMirrorDesc.lean`](lean/EosMirrorDesc.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Salah R. Chikhi ([arXiv:2612.04880](https://arxiv.org/abs/2612.04880), *The Edge of Stability Modifies Non-Euclidean Mirror Descent Geometries*) study The Edge of Stability Modifies Non-Euclidean Mirror Descent Geometries.

## Our Verified Contribution

1. **Universal EoS Stability-Zone Persistence proving that when mirror-descent step `etaNum / etaDen` and Bregman sharpness `L` satisfy `etaNum * L <= 2 * etaDen`, any smaller step `etaNum' <= etaNum` and curvature `L' <= L` remain inside the stability zone `etaNum' * L' <= 2 * etaDen` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Edge-of-Stability Mirror-Descent Sharpness-Step-Size Stability Threshold) (Python `0/0/0`, `f10cbf69cd5c7682`):** exact-Q/integer verification.
