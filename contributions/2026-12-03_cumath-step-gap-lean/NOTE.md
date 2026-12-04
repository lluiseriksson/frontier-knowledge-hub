# CUMath: A Benchmark for Evaluating LLM Step-by-Step Reasoning in Undergraduate Mathematics: Constructive Lean 4 Universal answer-vs-step inflation bound proving any non-zero count of flawed-reasoning correct-answer solutions (`0 < nFlawed`) strictly inflates final-answer score above step-verified soundness

- **Original Paper:** Quyen Tran, Hieu Tran, Sutthirut Charoenphon, Brian T. Howard, [arXiv:2612.02761](https://arxiv.org/abs/2612.02761)
- **Date (UTC):** 2026-12-04T02:34:33Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`24b56d254deeb1b8`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_cumath_step_gap.py`](src/verify_cumath_step_gap.py), [`lean/CumathStepGap.lean`](lean/CumathStepGap.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Quyen Tran, Hieu Tran, Sutthirut Charoenphon, Brian T. Howard ([arXiv:2612.02761](https://arxiv.org/abs/2612.02761), *CUMath: A Benchmark for Evaluating LLM Step-by-Step Reasoning in Undergraduate Mathematics*) study CUMath: A Benchmark for Evaluating LLM Step-by-Step Reasoning in Undergraduate Mathematics.

## Our Verified Contribution

1. **Universal answer-vs-step inflation bound proving any non-zero count of flawed-reasoning correct-answer solutions (`0 < nFlawed`) strictly inflates final-answer score above step-verified soundness (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (CUMath Undergraduate Math Step-Soundness vs Final-Answer Inflation Gap) (Python `0/0/0`, `24b56d254deeb1b8`):** exact-Q/integer verification.
