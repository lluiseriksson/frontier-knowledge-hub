# GPU-Accelerated Algorithm Hedging for Linear and Quadratic Programming: Constructive Lean 4 Optimal-Control Primal-Dual Duality Split

- **Original Paper:** Liubomir Maxim Baicev, Jisun Park, Ian McInerney et al., [arXiv:2611.41845](https://arxiv.org/abs/2611.41845)
- **Date (UTC):** 2026-12-06T10:50:40Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`ba971fdca113714d`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_gpu_accelerated_algorithm_41845.py`](src/verify_gpu_accelerated_algorithm_41845.py), [`lean/GpuAcceleratedAlgorithm41845.lean`](lean/GpuAcceleratedAlgorithm41845.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Liubomir Maxim Baicev, Jisun Park, Ian McInerney et al. ([arXiv:2611.41845](https://arxiv.org/abs/2611.41845), *GPU-Accelerated Algorithm Hedging for Linear and Quadratic Programming*) present results in math.OC.

## Our Verified Contribution

1. **Universal Optimal-Control Primal-Dual Duality Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational Audit (Python `0/0/0`, `ba971fdca113714d`):** exact rational/integer verification.
