# Taint Analysis via Heap-Aware Propagation: Constructive Lean 4 Structural Budget Conservation

- **Original Paper:** Yusen Su, Jorge A. Navas, Arie Gurfinkel, [arXiv:2611.20453](https://arxiv.org/abs/2611.20453)
- **Date (UTC):** 2026-12-05T20:30:25Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`8bf5db95f658eefe`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_taint_analysis_heap_aware_20453.py`](src/verify_taint_analysis_heap_aware_20453.py), [`lean/TaintAnalysisHeapAware20453.lean`](lean/TaintAnalysisHeapAware20453.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yusen Su, Jorge A. Navas, Arie Gurfinkel ([arXiv:2611.20453](https://arxiv.org/abs/2611.20453), *Taint Analysis via Heap-Aware Propagation*) present results in cs.LO.

## Our Verified Contribution

1. **Universal Structural Budget Conservation (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational Audit (Python `0/0/0`, `8bf5db95f658eefe`):** exact rational/integer verification.
