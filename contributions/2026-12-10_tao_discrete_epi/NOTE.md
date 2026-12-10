# Quantitative Stability for Tao's Entropy Power Inequality in Z^d (`arXiv:2612.09028`)

- **Cycle:** `#3108` | **Contrib:** `#24998` | **Sweep:** `#27789`
- **Opportunity ID:** `OPP-2026-12-10-27694`
- **Domain:** `Information Theory / Probability (cs.IT; math.PR)`
- **Python Verifier (`-W error`):** [`verify_tao_discrete_epi.py`](./verify_tao_discrete_epi.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=3014584c20a8c2a92b72cfeb64adec38215046d878df77243fcb1e9640e7bf2e`
- **Lean 4.36.0 Module:** [`TaoDiscreteEPI.lean`](./TaoDiscreteEPI.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Madiman-Barron uniform r-cover counting sum |A| = r*n eq:discreteMB, exact discrete convolution variance additivity thm:discrete_estimate, and uniform-smoothing variance shift.

- Verified 3 exact-Q discrete-EPI suites confirming 3-regular 2-subset cover degree counting, exact discrete convolution mean/variance additivity, and Var(X+U) = Var(X) + 1/12
- Formalized 20 Init-only Lean 4.36.0 theorems including cover_size_double_counting, uniform_smoothing_var_add, and madiman_barron_slack_nonneg (ALL_ZERO_BAD)
