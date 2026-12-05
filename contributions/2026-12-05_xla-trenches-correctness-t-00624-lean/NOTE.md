# XLA from the Trenches: Correctness on TPU Workloads at Scale: Constructive Lean 4 Structural Budget Conservation

- **Original Paper:** Ignacio Cano, Amir Saadat, Rishipal Singh Bhatia et al., [arXiv:2611.00624](https://arxiv.org/abs/2611.00624)
- **Date (UTC):** 2026-12-05T21:49:01Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`1e81f1284a540aaf`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_xla_trenches_correctness_t_00624.py`](src/verify_xla_trenches_correctness_t_00624.py), [`lean/XlaTrenchesCorrectnessT00624.lean`](lean/XlaTrenchesCorrectnessT00624.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ignacio Cano, Amir Saadat, Rishipal Singh Bhatia et al. ([arXiv:2611.00624](https://arxiv.org/abs/2611.00624), *XLA from the Trenches: Correctness on TPU Workloads at Scale*) present results in cs.AI.

## Our Verified Contribution

1. **Universal Structural Budget Conservation (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational Audit (Python `0/0/0`, `1e81f1284a540aaf`):** exact rational/integer verification.
