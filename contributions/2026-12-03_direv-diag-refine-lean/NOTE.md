# DiRev: Learning Diagnosis for Iterative Prompt Refinement in Video Generation: Constructive Lean 4 Universal diagnostic-accuracy equivalence proving total diagnostic errors `fp + fn` vanish IFF reported defects (`tp + fp`) and ground-truth defects (`tp + fn`) both coincide identically with true positives `tp`

- **Original Paper:** Hefei Mei, Longrong Yang, Shanshan Zhao, Lunhao Duan, Qing-Guo Chen, Zhao Xu, [arXiv:2612.03782](https://arxiv.org/abs/2612.03782)
- **Date (UTC):** 2026-12-04T04:50:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`fac67b13bbe93cf6`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_direv_diag_refine.py`](src/verify_direv_diag_refine.py), [`lean/DirevDiagRefine.lean`](lean/DirevDiagRefine.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Hefei Mei, Longrong Yang, Shanshan Zhao, Lunhao Duan, Qing-Guo Chen, Zhao Xu ([arXiv:2612.03782](https://arxiv.org/abs/2612.03782), *DiRev: Learning Diagnosis for Iterative Prompt Refinement in Video Generation*) study DiRev: Learning Diagnosis for Iterative Prompt Refinement in Video Generation.

## Our Verified Contribution

1. **Universal diagnostic-accuracy equivalence proving total diagnostic errors `fp + fn` vanish IFF reported defects (`tp + fp`) and ground-truth defects (`tp + fn`) both coincide identically with true positives `tp` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (DiRev Video-Prompt Diagnosis Zero-Omission & Zero-False-Positive Equivalence) (Python `0/0/0`, `fac67b13bbe93cf6`):** exact-Q/integer verification.
