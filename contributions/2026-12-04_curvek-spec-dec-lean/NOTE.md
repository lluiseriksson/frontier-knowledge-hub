# CurveK: Throughput-Curve Estimation for Batched Speculative Decoding: Constructive Lean 4 Universal Batched-Throughput Monotonicity proving scaling batch size `b1 <= b2` and accepted tokens per step `a1 <= a2` monotonically boosts emitted tokens per verification pass `b1 * a1 <= b2 * a2`

- **Original Paper:** Guanghui Wang, Ting Ma, Zhiyong Yang, Zitai Wang, Meizhen Liu, Jinfeng Li, Longtao Huang, Hui Xue, Haiwen Hong, Qianqian Xu, Qingming Huang, [arXiv:2612.05252](https://arxiv.org/abs/2612.05252)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`32fc99b2c7cd0c6a`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_curvek_spec_dec.py`](src/verify_curvek_spec_dec.py), [`lean/CurvekSpecDec.lean`](lean/CurvekSpecDec.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Guanghui Wang, Ting Ma, Zhiyong Yang, Zitai Wang, Meizhen Liu, Jinfeng Li, Longtao Huang, Hui Xue, Haiwen Hong, Qianqian Xu, Qingming Huang ([arXiv:2612.05252](https://arxiv.org/abs/2612.05252), *CurveK: Throughput-Curve Estimation for Batched Speculative Decoding*) study CurveK: Throughput-Curve Estimation for Batched Speculative Decoding.

## Our Verified Contribution

1. **Universal Batched-Throughput Monotonicity proving scaling batch size `b1 <= b2` and accepted tokens per step `a1 <= a2` monotonically boosts emitted tokens per verification pass `b1 * a1 <= b2 * a2` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (CurveK Batched Speculative-Decoding Throughput Monotonicity Bound) (Python `0/0/0`, `32fc99b2c7cd0c6a`):** exact-Q/integer verification.
