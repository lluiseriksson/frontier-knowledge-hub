# Quantum Best Arm Identification with Limited Round of Adaptivity: Lower Bounds and Algorithms: Constructive Lean 4 Universal Quadratic Quantum-Query Advantage proving that for any inverse-gap parameter `g >= 2`, quantum query complexity `g` strictly beats classical complexity `g * g`, and per-round queries across `r >= 1` adaptive rounds satisfy `r * g < r * (g * g)`

- **Original Paper:** Haoran Li, Chen Wang, Xuchuang Wang, [arXiv:2612.05168](https://arxiv.org/abs/2612.05168)
- **Date (UTC):** 2026-12-04T19:00:25Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`2c99fd96f017cbd7`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_qbai_lim_adapt.py`](src/verify_qbai_lim_adapt.py), [`lean/QbaiLimAdapt.lean`](lean/QbaiLimAdapt.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Haoran Li, Chen Wang, Xuchuang Wang ([arXiv:2612.05168](https://arxiv.org/abs/2612.05168), *Quantum Best Arm Identification with Limited Round of Adaptivity: Lower Bounds and Algorithms*) study Quantum Best Arm Identification with Limited Round of Adaptivity: Lower Bounds and Algorithms.

## Our Verified Contribution

1. **Universal Quadratic Quantum-Query Advantage proving that for any inverse-gap parameter `g >= 2`, quantum query complexity `g` strictly beats classical complexity `g * g`, and per-round queries across `r >= 1` adaptive rounds satisfy `r * g < r * (g * g)` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Quantum Best-Arm Identification Quadratic-Speedup Dominance Bound) (Python `0/0/0`, `2c99fd96f017cbd7`):** exact-Q/integer verification.
