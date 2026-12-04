# Sweep #5125 — RubricRobustness: Evaluating the Sensitivity of Rubrics-Based Benchmarks to Simple Perturbations: Constructive Lean 4 Universal Rubric-Perturbation Conservation proving rubric judgments `nTot` partitioned into perturbation-invariant `nStab` and judgment-flipped `nFlip` (`nStab + nFlip = nTot`) satisfy `nStab < nTot` whenever `1 <= nFlip` and `nTot - nStab = nFlip` (`arXiv:2612.05184`)

- **Date (UTC):** 2026-12-04T19:00:27Z
- **Original author(s):** Manasi Sharma, Brad Kenstler, Bing Liu ([arXiv:2612.05184](https://arxiv.org/abs/2612.05184))
- **Contribution:** `contributions/2026-12-04_rubric-rob-eval-lean` (#4979)
- **Verification:** Python `0/0/0` (`7355f518074bcc3b`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Rubric-Perturbation Conservation proving rubric judgments `nTot` partitioned into perturbation-invariant `nStab` and judgment-flipped `nFlip` (`nStab + nFlip = nTot`) satisfy `nStab < nTot` whenever `1 <= nFlip` and `nTot - nStab = nFlip` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (RubricRobustness Benchmark Perturbation Stability-vs-Flip Accounting) (`0/0/0`):** exact arithmetic audit (`7355f518074bcc3b`).
