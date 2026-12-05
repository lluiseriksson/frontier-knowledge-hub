# A Survey of Large Language Model Quantization: Representation, Optimization, System, Evaluation, Application and Frontier: Constructive Lean 4 Universal Quantized Footprint Reduction proving quantizing `1 <= P` parameters from `bFP` to `bQ < bFP` bits strictly cuts model memory `P * bQ < P * bFP` by exact savings `P * (bFP - bQ)`

- **Original Paper:** Haotian Gao, Feng Zhang, Changya Li, Guanghua Yu, Yutong Tian, Xiaotong Zhang, Hong Yu, Han Liu, [arXiv:2612.04985](https://arxiv.org/abs/2612.04985)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`919d95b401368c95`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_llm_quant_survey.py`](src/verify_llm_quant_survey.py), [`lean/LlmQuantSurvey.lean`](lean/LlmQuantSurvey.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Haotian Gao, Feng Zhang, Changya Li, Guanghua Yu, Yutong Tian, Xiaotong Zhang, Hong Yu, Han Liu ([arXiv:2612.04985](https://arxiv.org/abs/2612.04985), *A Survey of Large Language Model Quantization: Representation, Optimization, System, Evaluation, Application and Frontier*) study A Survey of Large Language Model Quantization: Representation, Optimization, System, Evaluation, Application and Frontier.

## Our Verified Contribution

1. **Universal Quantized Footprint Reduction proving quantizing `1 <= P` parameters from `bFP` to `bQ < bFP` bits strictly cuts model memory `P * bQ < P * bFP` by exact savings `P * (bFP - bQ)` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (LLM Quantization Bit-Width Memory-Footprint Conservation Law) (Python `0/0/0`, `919d95b401368c95`):** exact-Q/integer verification.
