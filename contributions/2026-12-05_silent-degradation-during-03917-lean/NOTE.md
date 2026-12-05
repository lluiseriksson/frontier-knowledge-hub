# Silent Degradation during Auto-Vectorization of bf16/fp16 on RISC-V Under LLVM: Constructive Lean 4 Type-Soundness Progress-Preservation Split

- **Original Paper:** Vaishnavi Kouru, Robert Chun, [arXiv:2611.03917](https://arxiv.org/abs/2611.03917)
- **Date (UTC):** 2026-12-05T21:49:01Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`03cb5bc71632aaea`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_silent_degradation_during_03917.py`](src/verify_silent_degradation_during_03917.py), [`lean/SilentDegradationDuring03917.lean`](lean/SilentDegradationDuring03917.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Vaishnavi Kouru, Robert Chun ([arXiv:2611.03917](https://arxiv.org/abs/2611.03917), *Silent Degradation during Auto-Vectorization of bf16/fp16 on RISC-V Under LLVM*) present results in cs.PL.

## Our Verified Contribution

1. **Universal Type-Soundness Progress-Preservation Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational Audit (Python `0/0/0`, `03cb5bc71632aaea`):** exact rational/integer verification.
