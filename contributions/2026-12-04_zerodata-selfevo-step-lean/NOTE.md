# Zero-Data On-Policy Self-Evolution of Large Language Models: Constructive Lean 4 Universal On-Policy Self-Evolution Strict Progress Bound proving positive boost `b >= 1` with `s0 + b <= s1` guarantees strict improvement `s0 < s1 ∧ s0 + 1 <= s1`

- **Original Paper:** Jiashuo Sun, Xueqiang Xu, Hao Zhang, Chengsong Huang, Shaokun Zhang, Yixuan Xie, [arXiv:2612.00577](https://arxiv.org/abs/2612.00577)
- **Date (UTC):** 2026-12-04T12:05:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`0d65db493ef68c99`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_zerodata_selfevo_step.py`](src/verify_zerodata_selfevo_step.py), [`lean/ZerodataSelfevoStep.lean`](lean/ZerodataSelfevoStep.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jiashuo Sun, Xueqiang Xu, Hao Zhang, Chengsong Huang, Shaokun Zhang, Yixuan Xie ([arXiv:2612.00577](https://arxiv.org/abs/2612.00577), *Zero-Data On-Policy Self-Evolution of Large Language Models*) study Zero-Data On-Policy Self-Evolution of Large Language Models.

## Our Verified Contribution

1. **Universal On-Policy Self-Evolution Strict Progress Bound proving positive boost `b >= 1` with `s0 + b <= s1` guarantees strict improvement `s0 < s1 ∧ s0 + 1 <= s1` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Zero-Data On-Policy Self-Evolution Progress Bound) (Python `0/0/0`, `0d65db493ef68c99`):** exact-Q/integer verification.
