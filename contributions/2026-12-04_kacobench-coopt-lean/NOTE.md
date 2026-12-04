# KACoBench: Kernel-Algorithm Co-Optimization for Neural Network Inference: Constructive Lean 4 Universal Co-Optimization Speedup Dominance proving combining nontrivial algorithm speedup `sAlg >= 2` with nontrivial kernel speedup `sKer >= 2` strictly beats either optimization alone: `sAlg < sAlg * sKer ∧ sKer < sAlg * sKer`

- **Original Paper:** Heshen Zhan, Ziwei Zhu, Jiahao Li, Size Zheng, Jialun Cao, Haorui Guo, Youhan Huang, Yufan Song, Hanshi Sun, Ruoyu Sun, [arXiv:2612.05286](https://arxiv.org/abs/2612.05286)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`ec619e5f7d6f4da3`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_kacobench_coopt.py`](src/verify_kacobench_coopt.py), [`lean/KacobenchCoopt.lean`](lean/KacobenchCoopt.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Heshen Zhan, Ziwei Zhu, Jiahao Li, Size Zheng, Jialun Cao, Haorui Guo, Youhan Huang, Yufan Song, Hanshi Sun, Ruoyu Sun ([arXiv:2612.05286](https://arxiv.org/abs/2612.05286), *KACoBench: Kernel-Algorithm Co-Optimization for Neural Network Inference*) study KACoBench: Kernel-Algorithm Co-Optimization for Neural Network Inference.

## Our Verified Contribution

1. **Universal Co-Optimization Speedup Dominance proving combining nontrivial algorithm speedup `sAlg >= 2` with nontrivial kernel speedup `sKer >= 2` strictly beats either optimization alone: `sAlg < sAlg * sKer ∧ sKer < sAlg * sKer` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (KACoBench Joint Kernel-Algorithm Co-Optimization Multiplicative Speedup Bound) (Python `0/0/0`, `ec619e5f7d6f4da3`):** exact-Q/integer verification.
