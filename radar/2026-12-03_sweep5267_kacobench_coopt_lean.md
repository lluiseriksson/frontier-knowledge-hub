# Sweep #5267 — KACoBench: Kernel-Algorithm Co-Optimization for Neural Network Inference: Constructive Lean 4 Universal Co-Optimization Speedup Dominance proving combining nontrivial algorithm speedup `sAlg >= 2` with nontrivial kernel speedup `sKer >= 2` strictly beats either optimization alone: `sAlg < sAlg * sKer ∧ sKer < sAlg * sKer` (`arXiv:2612.05286`)

- **Date (UTC):** 2026-12-04T22:26:58Z
- **Original author(s):** Heshen Zhan, Ziwei Zhu, Jiahao Li, Size Zheng, Jialun Cao, Haorui Guo, Youhan Huang, Yufan Song, Hanshi Sun, Ruoyu Sun ([arXiv:2612.05286](https://arxiv.org/abs/2612.05286))
- **Contribution:** `contributions/2026-12-04_kacobench-coopt-lean` (#5103)
- **Verification:** Python `0/0/0` (`ec619e5f7d6f4da3`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Co-Optimization Speedup Dominance proving combining nontrivial algorithm speedup `sAlg >= 2` with nontrivial kernel speedup `sKer >= 2` strictly beats either optimization alone: `sAlg < sAlg * sKer ∧ sKer < sAlg * sKer` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (KACoBench Joint Kernel-Algorithm Co-Optimization Multiplicative Speedup Bound) (`0/0/0`):** exact arithmetic audit (`ec619e5f7d6f4da3`).
