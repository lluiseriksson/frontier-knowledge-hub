# Beyond a Single Score: No-reference Multi-dimensional Geometric Quality Assessment of Denoised Point Clouds: Constructive Lean 4 Universal multi-axis quality dominance proving outperforming a baseline on smoothness, fidelity, and structural-detail scores (`b1 < a1`, `b2 < a2`, `b3 < a3`) guarantees aggregate score gain of at least `3` (`b1 + b2 + b3 + 3 <= a1 + a2 + a3`)

- **Original Paper:** Yanke Li, Haoran Xu, Weiqing Li, Zhiyong Su, [arXiv:2612.01291](https://arxiv.org/abs/2612.01291)
- **Date (UTC):** 2026-12-04T09:45:26Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`2d9667540282725f`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_pc_denoise_geom_qa.py`](src/verify_pc_denoise_geom_qa.py), [`lean/PcDenoiseGeomQa.lean`](lean/PcDenoiseGeomQa.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yanke Li, Haoran Xu, Weiqing Li, Zhiyong Su ([arXiv:2612.01291](https://arxiv.org/abs/2612.01291), *Beyond a Single Score: No-reference Multi-dimensional Geometric Quality Assessment of Denoised Point Clouds*) study Beyond a Single Score: No-reference Multi-dimensional Geometric Quality Assessment of Denoised Point Clouds.

## Our Verified Contribution

1. **Universal multi-axis quality dominance proving outperforming a baseline on smoothness, fidelity, and structural-detail scores (`b1 < a1`, `b2 < a2`, `b3 < a3`) guarantees aggregate score gain of at least `3` (`b1 + b2 + b3 + 3 <= a1 + a2 + a3`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Denoised Point-Cloud Multi-Dimensional Quality Strict Pareto Dominance) (Python `0/0/0`, `2d9667540282725f`):** exact-Q/integer verification.
