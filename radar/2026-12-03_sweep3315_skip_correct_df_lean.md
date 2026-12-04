# Sweep #3315 — Skip Now, Correct Later: Hindsight Integration for Step-Skipping Diffusion Caching: Constructive Lean 4 Universal sampling-speedup conservation proving skipping `1 <= sSkip` cached diffusion evaluations out of `S = sEval + sSkip` steps strictly reduces network function evaluations (`sEval < S`) (`arXiv:2612.02624`)

- **Date (UTC):** 2026-12-04T04:51:42Z
- **Original author(s):** Yazan Masoud, Anand Jayarajan, Gennady Pekhimenko ([arXiv:2612.02624](https://arxiv.org/abs/2612.02624))
- **Contribution:** `contributions/2026-12-03_skip-correct-df-lean` (#3224)
- **Verification:** Python `0/0/0` (`66a52ff11efd5fc0`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal sampling-speedup conservation proving skipping `1 <= sSkip` cached diffusion evaluations out of `S = sEval + sSkip` steps strictly reduces network function evaluations (`sEval < S`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Hindsight Step-Skipping Diffusion-Caching NFE Savings Conservation) (`0/0/0`):** exact arithmetic audit (`66a52ff11efd5fc0`).
