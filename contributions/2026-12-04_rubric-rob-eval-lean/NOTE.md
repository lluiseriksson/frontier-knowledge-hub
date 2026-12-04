# RubricRobustness: Evaluating the Sensitivity of Rubrics-Based Benchmarks to Simple Perturbations: Constructive Lean 4 Universal Rubric-Perturbation Conservation proving rubric judgments `nTot` partitioned into perturbation-invariant `nStab` and judgment-flipped `nFlip` (`nStab + nFlip = nTot`) satisfy `nStab < nTot` whenever `1 <= nFlip` and `nTot - nStab = nFlip`

- **Original Paper:** Manasi Sharma, Brad Kenstler, Bing Liu, [arXiv:2612.05184](https://arxiv.org/abs/2612.05184)
- **Date (UTC):** 2026-12-04T19:00:27Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`7355f518074bcc3b`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_rubric_rob_eval.py`](src/verify_rubric_rob_eval.py), [`lean/RubricRobEval.lean`](lean/RubricRobEval.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Manasi Sharma, Brad Kenstler, Bing Liu ([arXiv:2612.05184](https://arxiv.org/abs/2612.05184), *RubricRobustness: Evaluating the Sensitivity of Rubrics-Based Benchmarks to Simple Perturbations*) study RubricRobustness: Evaluating the Sensitivity of Rubrics-Based Benchmarks to Simple Perturbations.

## Our Verified Contribution

1. **Universal Rubric-Perturbation Conservation proving rubric judgments `nTot` partitioned into perturbation-invariant `nStab` and judgment-flipped `nFlip` (`nStab + nFlip = nTot`) satisfy `nStab < nTot` whenever `1 <= nFlip` and `nTot - nStab = nFlip` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (RubricRobustness Benchmark Perturbation Stability-vs-Flip Accounting) (Python `0/0/0`, `7355f518074bcc3b`):** exact-Q/integer verification.
