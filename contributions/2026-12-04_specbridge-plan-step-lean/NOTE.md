# SpecBridge: Learning Natural-Language Formalization Plans for the Formal Specification Synthesis Task: Constructive Lean 4 Universal formal-specification synthesis conservation proving precondition clauses `p` and postcondition clauses `q` satisfy `p <= p + q` and exact postcondition remainder `(p + q) - p = q`

- **Original Paper:** Wenjie Zhang, Yun Lin, Zining He, Meiqi Wu, Jin Song Dong, [arXiv:2612.01482](https://arxiv.org/abs/2612.01482)
- **Date (UTC):** 2026-12-04T09:45:12Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`8f3323079e054f53`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_specbridge_plan_step.py`](src/verify_specbridge_plan_step.py), [`lean/SpecbridgePlanStep.lean`](lean/SpecbridgePlanStep.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Wenjie Zhang, Yun Lin, Zining He, Meiqi Wu, Jin Song Dong ([arXiv:2612.01482](https://arxiv.org/abs/2612.01482), *SpecBridge: Learning Natural-Language Formalization Plans for the Formal Specification Synthesis Task*) study SpecBridge: Learning Natural-Language Formalization Plans for the Formal Specification Synthesis Task.

## Our Verified Contribution

1. **Universal formal-specification synthesis conservation proving precondition clauses `p` and postcondition clauses `q` satisfy `p <= p + q` and exact postcondition remainder `(p + q) - p = q` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (SpecBridge Natural-Language-to-Formal-Spec Clause Partition) (Python `0/0/0`, `8f3323079e054f53`):** exact-Q/integer verification.
