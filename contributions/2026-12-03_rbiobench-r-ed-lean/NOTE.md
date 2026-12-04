# RBioBench: an execution-based benchmark for biomedical R code generation: Constructive Lean 4 Universal biomedical-code reliability criterion proving under `nRef + nSilent + nCrash = N`, all `N` generated R analyses match reference outputs (`nRef = N`) IFF both silent numerical errors and execution crashes vanish (`nSilent = 0 /\ nCrash = 0`)

- **Original Paper:** Xihao Piao, Dong Wang, Ziwei Yang, Zhenyu He, Zhao Tian, Yilong Zhang, [arXiv:2612.02482](https://arxiv.org/abs/2612.02482)
- **Date (UTC):** 2026-12-04T04:51:44Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`20e9338885c77ce6`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_rbiobench_r_ed.py`](src/verify_rbiobench_r_ed.py), [`lean/RbiobenchREd.lean`](lean/RbiobenchREd.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Xihao Piao, Dong Wang, Ziwei Yang, Zhenyu He, Zhao Tian, Yilong Zhang ([arXiv:2612.02482](https://arxiv.org/abs/2612.02482), *RBioBench: an execution-based benchmark for biomedical R code generation*) study RBioBench: an execution-based benchmark for biomedical R code generation.

## Our Verified Contribution

1. **Universal biomedical-code reliability criterion proving under `nRef + nSilent + nCrash = N`, all `N` generated R analyses match reference outputs (`nRef = N`) IFF both silent numerical errors and execution crashes vanish (`nSilent = 0 /\ nCrash = 0`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (RBioBench Biomedical-R Reference-Match vs Silent-Error-and-Crash Equivalence) (Python `0/0/0`, `20e9338885c77ce6`):** exact-Q/integer verification.
