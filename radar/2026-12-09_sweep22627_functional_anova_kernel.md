# Sweep #22627 — Additive Gaussian processes for two-way functional ANOVA: Application to a mineral flotation experiment (`arXiv:2612.10838`, Cycle #2395)

- **Date:** 2026-12-09
- **Paper:** *Additive Gaussian processes for two-way functional ANOVA: Application to a mineral flotation experiment*, `arXiv:2612.10838` (`Additive Gaussian Processes & Two-Way Functional ANOVA (stat.ME, stat.AP)`)
- **Contribution:** [#20521 — `contributions/2026-12-09_functional_anova_kernel/NOTE.md`](../contributions/2026-12-09_functional_anova_kernel/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-22217` | **Verifier SHA-256:** `c175ea2c56836e6282e9213213913ec42c0946f4f4e97729f3e5192c3f1fe81c`
- **Verification:** **CLEAN PASS** — `python -W error verify_functional_anova_kernel.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true FunctionalAnovaKernel.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q two-way ANOVA identifiability decomposition, categorical Gram PSD, and tensor-product kernel bounds checks
- Formalized 20 Init-only Lean 4.36.0 theorems including ssOrth4_nonneg, gram2_unit_nonneg, and prodKern_le_cont (ALL_ZERO_BAD)
