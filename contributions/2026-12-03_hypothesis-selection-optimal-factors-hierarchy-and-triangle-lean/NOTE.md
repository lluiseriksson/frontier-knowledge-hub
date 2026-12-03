# A Good Way to Find Good Hypotheses: Constructive Lean 4 Optimal Approximation-Factor Hierarchy (2 <= 3 - 2/n < 3), Improper Factor-2 & Proper Scheffe Factor-3 Engines

- **Original Paper:** Anders Aamand, Maryam Aliakbarpour, Justin Y. Chen, Sandeep Silwal, Ria Stevens & Liang-Yu Zou, [arXiv:2612.03066](https://arxiv.org/abs/2612.03066)
- **Date (UTC):** 2026-12-03T04:38:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`28d3e8597245b7fb`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Files:** [`src/verify_hypothesis_selection_factors.py`](src/verify_hypothesis_selection_factors.py), [`lean/HypothesisSelectionFactors.lean`](lean/HypothesisSelectionFactors.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Anders Aamand, Maryam Aliakbarpour, Justin Y. Chen, Sandeep Silwal, Ria Stevens, and Liang-Yu Zou ([arXiv:2612.03066](https://arxiv.org/abs/2612.03066), *A good way to find good hypotheses*) present near-linear-time `O(n eps^{-2} log(n/delta))` multiplicative-weights algorithms achieving all three optimal TV hypothesis-selection approximation factors: `3` (proper), `3 - 2/n` (mixture), and `2` (improper).

## Our Verified Contribution

1. **Optimal Factor Hierarchy `2 <= 3 - 2/n < 3`, Improper Factor-2 & Proper Factor-3 Triangle Engines (Lean 4 `3/3`, `0 Classical.choice`):** Proves constructively: (a) exact cleared hierarchy `2*n <= 3*n - 2 < 3*n` for ALL `n >= 2`, exact equality `3 - 2/n = 2 <-> n = 2`, and strict separation `2 < 3 - 2/n < 3` for ALL `n >= 3`; (b) constructive improper factor-2 engine: `d(p, h*) <= OPT` and `d(q, h*) <= d(p, h*) + eps` force `d(p, q) <= 2*OPT + eps`; and (c) constructive proper Scheffe factor-3 engine: `d(p, h*) <= OPT` and `d(q, h*) <= 2*OPT + eps` force `d(p, q) <= 3*OPT + eps`.
2. **315-Case Rational TV Metric, Factor Hierarchy & Exact `3*OPT` vs `2*OPT` Witness Audit (Python `0/0/0`):** Audits `99` factor-hierarchy steps (`n = 2..100`), `216` exact rational TV triangle inequalities, and an explicit 4-point canonical witness achieving `TV(p, h_2) = 3*OPT` vs mixture `TV(p, q_mix) = 2*OPT`.
