# SotSort: a stable quicksort with a tunable buffer: Constructive Lean 4 Approximation-Algorithm Cost Conservation

- **Original Paper:** Lucas Sotomayor, [arXiv:2611.24786](https://arxiv.org/abs/2611.24786)
- **Date (UTC):** 2026-12-06T05:26:43Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`f3b7054777ddeb91`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_sotsort_stable_quicksort_t_24786.py`](src/verify_sotsort_stable_quicksort_t_24786.py), [`lean/SotsortStableQuicksortT24786.lean`](lean/SotsortStableQuicksortT24786.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Lucas Sotomayor ([arXiv:2611.24786](https://arxiv.org/abs/2611.24786), *SotSort: a stable quicksort with a tunable buffer*) present results in cs.DS.

## Our Verified Contribution

1. **Universal Approximation-Algorithm Cost Conservation (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational Audit (Python `0/0/0`, `f3b7054777ddeb91`):** exact rational/integer verification.
