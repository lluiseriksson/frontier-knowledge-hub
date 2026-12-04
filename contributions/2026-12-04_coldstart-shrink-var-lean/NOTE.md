# Predicting LLM Benchmark Performance from Few Labels: LLM-Rated Item Difficulty and Hierarchical Shrinkage for Cold-Start Evaluation: Constructive Lean 4 Universal Hierarchical Shrinkage Variance-Reduction Bound proving strictly positive shrinkage term `lam >= 1` with `vShrunk + lam = vRaw` yields `vShrunk < vRaw`

- **Original Paper:** Het Patel, Suki Wang, Dawon Ahn, Evangelos E. Papalexakis, [arXiv:2612.00540](https://arxiv.org/abs/2612.00540)
- **Date (UTC):** 2026-12-04T12:05:59Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`be51d17140a7753a`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_coldstart_shrink_var.py`](src/verify_coldstart_shrink_var.py), [`lean/ColdstartShrinkVar.lean`](lean/ColdstartShrinkVar.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Het Patel, Suki Wang, Dawon Ahn, Evangelos E. Papalexakis ([arXiv:2612.00540](https://arxiv.org/abs/2612.00540), *Predicting LLM Benchmark Performance from Few Labels: LLM-Rated Item Difficulty and Hierarchical Shrinkage for Cold-Start Evaluation*) study Predicting LLM Benchmark Performance from Few Labels: LLM-Rated Item Difficulty and Hierarchical Shrinkage for Cold-Start Evaluation.

## Our Verified Contribution

1. **Universal Hierarchical Shrinkage Variance-Reduction Bound proving strictly positive shrinkage term `lam >= 1` with `vShrunk + lam = vRaw` yields `vShrunk < vRaw` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Hierarchical Shrinkage Variance Reduction for Cold-Start Evaluation) (Python `0/0/0`, `be51d17140a7753a`):** exact-Q/integer verification.
