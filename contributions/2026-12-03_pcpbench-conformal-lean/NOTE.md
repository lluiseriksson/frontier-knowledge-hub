# pcpbench: A Benchmark for Per-Class Conformal Coverage under Distribution Shift: Constructive Lean 4 Universal per-class conformal sample partition proving empirical covered count `cov <= nCls` satisfies exact complement conservation `cov + (nCls - cov) = nCls` with `nCls - cov <= nCls`

- **Original Paper:** Weijia Han, Lisha Qu, [arXiv:2612.00905](https://arxiv.org/abs/2612.00905)
- **Date (UTC):** 2026-12-04T07:17:21Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`8a10619a84f38fa1`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_pcpbench_conformal.py`](src/verify_pcpbench_conformal.py), [`lean/PcpbenchConformal.lean`](lean/PcpbenchConformal.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Weijia Han, Lisha Qu ([arXiv:2612.00905](https://arxiv.org/abs/2612.00905), *pcpbench: A Benchmark for Per-Class Conformal Coverage under Distribution Shift*) study pcpbench: A Benchmark for Per-Class Conformal Coverage under Distribution Shift.

## Our Verified Contribution

1. **Universal per-class conformal sample partition proving empirical covered count `cov <= nCls` satisfies exact complement conservation `cov + (nCls - cov) = nCls` with `nCls - cov <= nCls` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Per-Class Conformal Coverage-Miscoverage Exact Partition Law) (Python `0/0/0`, `8a10619a84f38fa1`):** exact-Q/integer verification.
