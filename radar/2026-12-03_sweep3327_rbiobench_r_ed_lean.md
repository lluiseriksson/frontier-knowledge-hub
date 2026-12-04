# Sweep #3327 — RBioBench: an execution-based benchmark for biomedical R code generation: Constructive Lean 4 Universal biomedical-code reliability criterion proving under `nRef + nSilent + nCrash = N`, all `N` generated R analyses match reference outputs (`nRef = N`) IFF both silent numerical errors and execution crashes vanish (`nSilent = 0 /\ nCrash = 0`) (`arXiv:2612.02482`)

- **Date (UTC):** 2026-12-04T04:51:44Z
- **Original author(s):** Xihao Piao, Dong Wang, Ziwei Yang, Zhenyu He, Zhao Tian, Yilong Zhang ([arXiv:2612.02482](https://arxiv.org/abs/2612.02482))
- **Contribution:** `contributions/2026-12-03_rbiobench-r-ed-lean` (#3236)
- **Verification:** Python `0/0/0` (`20e9338885c77ce6`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal biomedical-code reliability criterion proving under `nRef + nSilent + nCrash = N`, all `N` generated R analyses match reference outputs (`nRef = N`) IFF both silent numerical errors and execution crashes vanish (`nSilent = 0 /\ nCrash = 0`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (RBioBench Biomedical-R Reference-Match vs Silent-Error-and-Crash Equivalence) (`0/0/0`):** exact arithmetic audit (`20e9338885c77ce6`).
