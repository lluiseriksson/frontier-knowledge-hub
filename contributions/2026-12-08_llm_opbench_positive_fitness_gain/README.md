# Cycle #2142 — LLM-OpBench Clamped Fitness Improvement & Rank Probabilities (`arXiv:2612.11438`)

- **Paper:** Iryna Kovalchyk, Koen Simonides, Thiago Rios, Thomas H.W. Bäck, Anna V. Kononova, Niki van Stein, *LLM-OpBench: Efficient Benchmarking and Selection of LLM Operators for Automated Algorithm Design*, [`arXiv:2612.11438`](https://arxiv.org/abs/2612.11438) (`cs.NE`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_llm_opbench_positive_fitness_gain.py`](./verify_llm_opbench_positive_fitness_gain.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/LlmOpbenchPositiveFitnessGain.lean`](./lean/LlmOpbenchPositiveFitnessGain.lean)

## Verified Core Results
1. **Zero-Clamped Operator Improvement & Quality Mean (`main_titels.tex`):** Exact rational checks on $\Delta f = \max(f_{\mathrm{child}}, 0) - \max(\max_{p \in P} f_p, 0)$ and nonnegative expected improvement $q(b, i) = \frac{1}{N_{b,i}} \sum_k \max(\Delta f_k, 0) \ge 0$.
2. **Geometric Rank Selection Weights (`main_titels.tex`):** Exact rational checks on $w_i = \lambda^{-(r_b(i) - 1)}$ confirming monotone decreasing rank probabilities $\sum_i P(i \mid b) = 1$ with top-rank dominance.
