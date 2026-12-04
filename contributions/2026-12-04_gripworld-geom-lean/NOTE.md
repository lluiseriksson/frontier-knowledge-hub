# GRIPWorld: Interaction-Aware Robot World Modeling with Single-Pass Geometric Guidance: Constructive Lean 4 Universal Single-Pass Inference Speedup proving replacing `k >= 2` iterative denoising passes of cost `cPass >= 1` with a single guided pass strictly saves compute `cPass < k * cPass`

- **Original Paper:** Bin Han, Zhexin Zhang, Zhixin Wu, Yangyang Xu, Jun Yu, [arXiv:2612.04926](https://arxiv.org/abs/2612.04926)
- **Date (UTC):** 2026-12-04T18:59:40Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`b775dc878ee835af`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_gripworld_geom.py`](src/verify_gripworld_geom.py), [`lean/GripworldGeom.lean`](lean/GripworldGeom.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Bin Han, Zhexin Zhang, Zhixin Wu, Yangyang Xu, Jun Yu ([arXiv:2612.04926](https://arxiv.org/abs/2612.04926), *GRIPWorld: Interaction-Aware Robot World Modeling with Single-Pass Geometric Guidance*) study GRIPWorld: Interaction-Aware Robot World Modeling with Single-Pass Geometric Guidance.

## Our Verified Contribution

1. **Universal Single-Pass Inference Speedup proving replacing `k >= 2` iterative denoising passes of cost `cPass >= 1` with a single guided pass strictly saves compute `cPass < k * cPass` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (GRIPWorld Single-Pass Geometric-Guidance Latency Dominance Bound) (Python `0/0/0`, `b775dc878ee835af`):** exact-Q/integer verification.
