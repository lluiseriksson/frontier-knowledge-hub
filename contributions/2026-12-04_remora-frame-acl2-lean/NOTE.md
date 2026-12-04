# Towards Formalizing the Semantics of Lifting Argument Frames When Evaluating Remora Expressions: Constructive Lean 4 Universal Frame-Cell Factorization Associativity proving splitting a lifted array into outer frame `f1`, inner frame `f2`, and cell volume `c` preserves exact element count `(f1 * f2) * c = f1 * (f2 * c)` and bounds single-cell volume `c <= (f1 * f2) * c` whenever `f1, f2 >= 1`

- **Original Paper:** Ruben Gamboa, [arXiv:2612.05775](https://arxiv.org/abs/2612.05775)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`b93953708fcee8e1`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_remora_frame_acl2.py`](src/verify_remora_frame_acl2.py), [`lean/RemoraFrameAcl2.lean`](lean/RemoraFrameAcl2.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ruben Gamboa ([arXiv:2612.05775](https://arxiv.org/abs/2612.05775), *Towards Formalizing the Semantics of Lifting Argument Frames When Evaluating Remora Expressions*) study Towards Formalizing the Semantics of Lifting Argument Frames When Evaluating Remora Expressions.

## Our Verified Contribution

1. **Universal Frame-Cell Factorization Associativity proving splitting a lifted array into outer frame `f1`, inner frame `f2`, and cell volume `c` preserves exact element count `(f1 * f2) * c = f1 * (f2 * c)` and bounds single-cell volume `c <= (f1 * f2) * c` whenever `f1, f2 >= 1` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Remora Rank-Polymorphic Frame-Lifting Array-Volume Conservation) (Python `0/0/0`, `b93953708fcee8e1`):** exact-Q/integer verification.
