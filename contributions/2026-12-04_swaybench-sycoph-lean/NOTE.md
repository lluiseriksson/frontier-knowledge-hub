# SwayBench: A Two-Way Benchmark for Sycophancy Across Multi-Turn Conversations: Constructive Lean 4 Universal two-way sway reconstruction proving total stance flips `T = fPos + fNeg` and signed directional bias `B = fPos - fNeg` uniquely recover both flip directions (`T + B = 2 * fPos ∧ T - B = 2 * fNeg`) on `Int`

- **Original Paper:** Tanish Taneja, Ritvik Rastogi, Anshuman Mishra, Abhishek Sagar, [arXiv:2612.02296](https://arxiv.org/abs/2612.02296)
- **Date (UTC):** 2026-12-04T09:44:18Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`78160051fe3c254b`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_swaybench_sycoph.py`](src/verify_swaybench_sycoph.py), [`lean/SwaybenchSycoph.lean`](lean/SwaybenchSycoph.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Tanish Taneja, Ritvik Rastogi, Anshuman Mishra, Abhishek Sagar ([arXiv:2612.02296](https://arxiv.org/abs/2612.02296), *SwayBench: A Two-Way Benchmark for Sycophancy Across Multi-Turn Conversations*) study SwayBench: A Two-Way Benchmark for Sycophancy Across Multi-Turn Conversations.

## Our Verified Contribution

1. **Universal two-way sway reconstruction proving total stance flips `T = fPos + fNeg` and signed directional bias `B = fPos - fNeg` uniquely recover both flip directions (`T + B = 2 * fPos ∧ T - B = 2 * fNeg`) on `Int` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (SwayBench Two-Way Multi-Turn Sycophancy Directional-Bias Decomposition) (Python `0/0/0`, `78160051fe3c254b`):** exact-Q/integer verification.
