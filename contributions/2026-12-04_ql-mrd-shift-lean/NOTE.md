# Quotient-Linear MRD Codes on Circular-Shift Registers: Constructive Lean 4 Universal MRD Singleton Tradeoff proving any Maximum Rank Distance code meeting the Singleton bound `k + d = n + 1` with `1 <= d` satisfies `k <= n` and strictly raising minimum rank distance `d1 < d2` (`k1 + d1 = n + 1`, `k2 + d2 = n + 1`) strictly reduces rank-dimension `k2 < k1`

- **Original Paper:** Ziyang Chen, Zongpeng Li, Zhe Zhai, Qifu Tyler Sun, [arXiv:2612.05521](https://arxiv.org/abs/2612.05521)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`94cea969825b75bc`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_ql_mrd_shift.py`](src/verify_ql_mrd_shift.py), [`lean/QlMrdShift.lean`](lean/QlMrdShift.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ziyang Chen, Zongpeng Li, Zhe Zhai, Qifu Tyler Sun ([arXiv:2612.05521](https://arxiv.org/abs/2612.05521), *Quotient-Linear MRD Codes on Circular-Shift Registers*) study Quotient-Linear MRD Codes on Circular-Shift Registers.

## Our Verified Contribution

1. **Universal MRD Singleton Tradeoff proving any Maximum Rank Distance code meeting the Singleton bound `k + d = n + 1` with `1 <= d` satisfies `k <= n` and strictly raising minimum rank distance `d1 < d2` (`k1 + d1 = n + 1`, `k2 + d2 = n + 1`) strictly reduces rank-dimension `k2 < k1` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Quotient-Linear MRD Code Rank-Metric Singleton Equality Bound) (Python `0/0/0`, `94cea969825b75bc`):** exact-Q/integer verification.
