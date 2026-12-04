# Average-Case Shellsort: Pass-Comparison Tradeoffs and Deterministic Construction: Constructive Lean 4 Universal Pass-Comparison Tradeoff Bound proving that when `p` Shellsort increment passes each incur at least `cMin` average comparisons and total comparisons `C = p * cPer` satisfy `cMin <= cPer`, then `p * cMin <= C` and increasing pass count `p <= p'` preserves `p * cMin <= p' * cPer`

- **Original Paper:** Wei Pang, [arXiv:2612.04763](https://arxiv.org/abs/2612.04763)
- **Date (UTC):** 2026-12-04T18:59:07Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`9debe934aa283e9b`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_shellsort_pass.py`](src/verify_shellsort_pass.py), [`lean/ShellsortPass.lean`](lean/ShellsortPass.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Wei Pang ([arXiv:2612.04763](https://arxiv.org/abs/2612.04763), *Average-Case Shellsort: Pass-Comparison Tradeoffs and Deterministic Construction*) study Average-Case Shellsort: Pass-Comparison Tradeoffs and Deterministic Construction.

## Our Verified Contribution

1. **Universal Pass-Comparison Tradeoff Bound proving that when `p` Shellsort increment passes each incur at least `cMin` average comparisons and total comparisons `C = p * cPer` satisfy `cMin <= cPer`, then `p * cMin <= C` and increasing pass count `p <= p'` preserves `p * cMin <= p' * cPer` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Average-Case Shellsort Pass-Comparison Budget Monotonicity) (Python `0/0/0`, `9debe934aa283e9b`):** exact-Q/integer verification.
