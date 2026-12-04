# Wander-VAG: Unified Video-Action-Geometry World Modeling for Causal Panoramic Exploration: Constructive Lean 4 Universal causal-horizon conservation proving splitting a 360-degree rollout `T = tPast + tFut` into observed history and causally predicted future preserves exact remaining steps (`T - tPast = tFut`) with zero future overlap (`tPast <= T`)

- **Original Paper:** Dongli Wu, Yinrui Ren, Jing OU, Hongye Hou, Tongyan Hua, Xiaobao Wei, [arXiv:2612.03099](https://arxiv.org/abs/2612.03099)
- **Date (UTC):** 2026-12-04T04:51:23Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`addc6dc2bb510822`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_wandervag_pano.py`](src/verify_wandervag_pano.py), [`lean/WandervagPano.lean`](lean/WandervagPano.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Dongli Wu, Yinrui Ren, Jing OU, Hongye Hou, Tongyan Hua, Xiaobao Wei ([arXiv:2612.03099](https://arxiv.org/abs/2612.03099), *Wander-VAG: Unified Video-Action-Geometry World Modeling for Causal Panoramic Exploration*) study Wander-VAG: Unified Video-Action-Geometry World Modeling for Causal Panoramic Exploration.

## Our Verified Contribution

1. **Universal causal-horizon conservation proving splitting a 360-degree rollout `T = tPast + tFut` into observed history and causally predicted future preserves exact remaining steps (`T - tPast = tFut`) with zero future overlap (`tPast <= T`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Wander-VAG Causal Panoramic Exploration Horizon Partition Conservation) (Python `0/0/0`, `addc6dc2bb510822`):** exact-Q/integer verification.
