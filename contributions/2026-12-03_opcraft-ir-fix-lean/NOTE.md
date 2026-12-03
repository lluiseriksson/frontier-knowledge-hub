# Separate What from How: Repairing Static Analyzer Summaries with a Typed Repair IR: Constructive Lean 4 Universal counterexample-validated summary-repair theorem (`fp2 < fp1`, `fn2 ≤ fn1`)

- **Original Paper:** Jinbao Chen, Zixiang Zhou, Yu Zhang, [arXiv:2612.02995](https://arxiv.org/abs/2612.02995)
- **Date (UTC):** 2026-12-03T22:41:42Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`4f751f52ce83a32a`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_opcraft_ir_fix.py`](src/verify_opcraft_ir_fix.py), [`lean/OpcraftIrFix.lean`](lean/OpcraftIrFix.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jinbao Chen, Zixiang Zhou, Yu Zhang ([arXiv:2612.02995](https://arxiv.org/abs/2612.02995), *Separate What from How: Repairing Static Analyzer Summaries with a Typed Repair IR*) study Separate What from How: Repairing Static Analyzer Summaries with a Typed Repair IR.

## Our Verified Contribution

1. **Universal counterexample-validated summary-repair theorem (`fp2 < fp1`, `fn2 ≤ fn1`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (`OpCraft` Typed-IR Static-Analyzer Summary Repair: Sound Error-Reduction Law) (Python `0/0/0`, `4f751f52ce83a32a`):** exact-Q/integer verification.
