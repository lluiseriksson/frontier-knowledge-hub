# Skip Now, Correct Later: Hindsight Integration for Step-Skipping Diffusion Caching: Constructive Lean 4 Universal sampling-speedup conservation proving skipping `1 <= sSkip` cached diffusion evaluations out of `S = sEval + sSkip` steps strictly reduces network function evaluations (`sEval < S`)

- **Original Paper:** Yazan Masoud, Anand Jayarajan, Gennady Pekhimenko, [arXiv:2612.02624](https://arxiv.org/abs/2612.02624)
- **Date (UTC):** 2026-12-04T04:51:42Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`66a52ff11efd5fc0`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_skip_correct_df.py`](src/verify_skip_correct_df.py), [`lean/SkipCorrectDf.lean`](lean/SkipCorrectDf.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yazan Masoud, Anand Jayarajan, Gennady Pekhimenko ([arXiv:2612.02624](https://arxiv.org/abs/2612.02624), *Skip Now, Correct Later: Hindsight Integration for Step-Skipping Diffusion Caching*) study Skip Now, Correct Later: Hindsight Integration for Step-Skipping Diffusion Caching.

## Our Verified Contribution

1. **Universal sampling-speedup conservation proving skipping `1 <= sSkip` cached diffusion evaluations out of `S = sEval + sSkip` steps strictly reduces network function evaluations (`sEval < S`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Hindsight Step-Skipping Diffusion-Caching NFE Savings Conservation) (Python `0/0/0`, `66a52ff11efd5fc0`):** exact-Q/integer verification.
