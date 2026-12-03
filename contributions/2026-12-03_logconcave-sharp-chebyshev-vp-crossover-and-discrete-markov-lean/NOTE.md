# Sharp Chebyshev Inequalities for Log-Concave Densities: Constructive Lean 4 Vysochanskij-Petunin 8/3 Crossover, Universal Discrete Chebyshev & 3-Point Extremal

- **Original Paper:** Bogdan Grechuk & Michael Zabarankin, [arXiv:2612.03524](https://arxiv.org/abs/2612.03524)
- **Date (UTC):** 2026-12-03T04:38:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d7fbbad44fb07040`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Files:** [`src/verify_logconcave_chebyshev_sharp.py`](src/verify_logconcave_chebyshev_sharp.py), [`lean/LogConcaveChebyshevSharp.lean`](lean/LogConcaveChebyshevSharp.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Bogdan Grechuk and Michael Zabarankin ([arXiv:2612.03524](https://arxiv.org/abs/2612.03524), *Sharp Chebyshev inequalities for log-concave densities and distribution functions*) establish the sharp two-sided Chebyshev inequality for log-concave densities and CDFs as well as the full-range unimodal sharp two-sided bound extending Vysochanskij-Petunin (`a >= sqrt(8/3)`) to all positive thresholds.

## Our Verified Contribution

1. **Exact Vysochanskij-Petunin `8/3` Crossover Identity, Universal Discrete Chebyshev & 3-Point Extremal (Lean 4 `3/3`, `0 Classical.choice`):** Proves constructively: (a) exact cleared unimodal crossover `(12*q - 3*p) - 4*q = 8*q - 3*p` between `4/(3*a^2) - 1/3` and `4/(9*a^2)` (matching at `1/6` iff `a^2 = p/q = 8/3`), strict improvement over classical Chebyshev `1/a^2` for ALL `a^2 > 1`, and VP ceiling `<= 1/6`; (b) universal constructive discrete Chebyshev/Markov tail inequality `A * tailWeight A xs <= sumWeightedDev xs` for EVERY finite non-negative weighted distribution; and (c) exact 3-point Chebyshev extremal on `{-a, 0, a}` achieving `Var = 1` and `P(|X| >= a) = 1/a^2`.
2. **103-Case Piecewise Unimodal, Chebyshev Extremal & Log-Concave Uniform Audit (Python `0/0/0`):** Audits `28` piecewise unimodal thresholds (`1..10`, exact `1/6` match at `8/3`), `10` 3-point Chebyshev extremals, and `65` discrete log-concave uniform tail bounds.
