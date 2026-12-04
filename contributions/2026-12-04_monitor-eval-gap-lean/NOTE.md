# Implementation Matters in Monitorability Evaluations: Constructive Lean 4 Universal Monitorability Implementation-Gap Symmetry proving score discrepancy `(mA - mB).natAbs` between evaluation harnesses is symmetric (`(mA - mB).natAbs = (mB - mA).natAbs`)

- **Original Paper:** Matan Shtepel, Keertana Chidambaram, Vasilis Syrgkanis, Andrew Ilyas, [arXiv:2612.00347](https://arxiv.org/abs/2612.00347)
- **Date (UTC):** 2026-12-04T12:06:13Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`45df2aa96295b3f5`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_monitor_eval_gap.py`](src/verify_monitor_eval_gap.py), [`lean/MonitorEvalGap.lean`](lean/MonitorEvalGap.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Matan Shtepel, Keertana Chidambaram, Vasilis Syrgkanis, Andrew Ilyas ([arXiv:2612.00347](https://arxiv.org/abs/2612.00347), *Implementation Matters in Monitorability Evaluations*) study Implementation Matters in Monitorability Evaluations.

## Our Verified Contribution

1. **Universal Monitorability Implementation-Gap Symmetry proving score discrepancy `(mA - mB).natAbs` between evaluation harnesses is symmetric (`(mA - mB).natAbs = (mB - mA).natAbs`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Monitorability Evaluation Implementation-Gap Symmetry) (Python `0/0/0`, `45df2aa96295b3f5`):** exact-Q/integer verification.
