# Additive Gaussian processes for two-way functional ANOVA: Application to a mineral flotation experiment (`arXiv:2612.10838`)

- **Cycle:** `#2395` | **Contrib:** `#20521` | **Sweep:** `#22627`
- **Opportunity ID:** `OPP-2026-12-09-22217`
- **Domain:** `Additive Gaussian Processes & Two-Way Functional ANOVA (stat.ME, stat.AP)`
- **Python Verifier (`-W error`):** [`verify_functional_anova_kernel.py`](./verify_functional_anova_kernel.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=c175ea2c56836e6282e9213213913ec42c0946f4f4e97729f3e5192c3f1fe81c`
- **Lean 4.36.0 Module:** [`lean/FunctionalAnovaKernel.lean`](./lean/FunctionalAnovaKernel.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies zero-sum two-way functional ANOVA orthogonal variance split ss_tot = ss_A + ss_B + ss_AB and correlated categorical kernel PSD.

- Verified 3 exact-Q two-way ANOVA identifiability decomposition, categorical Gram PSD, and tensor-product kernel bounds checks
- Formalized 20 Init-only Lean 4.36.0 theorems including ssOrth4_nonneg, gram2_unit_nonneg, and prodKern_le_cont (ALL_ZERO_BAD)
