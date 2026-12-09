# Signed precision graphs and diminishing returns of Gaussian measurements (`arXiv:2612.10331`)

- **Cycle:** `#2612` | **Contrib:** `#21502` | **Sweep:** `#23733`
- **Opportunity ID:** `OPP-2026-12-09-23638`
- **Domain:** `Statistics Theory, Information Theory & Probability (math.ST, cs.IT, math.NA, math.PR)`
- **Python Verifier (`-W error`):** [`verify_signed_precision_diminishing_returns.py`](./verify_signed_precision_diminishing_returns.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=9d4d85644bfb90ed288081f0a9d6ed8c510c14ae0c08253d5865e6c155695d63`
- **Lean 4.36.0 Module:** [`lean/SignedPrecisionDiminishingReturns.lean`](./lean/SignedPrecisionDiminishingReturns.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies 2x2 Schur trace contrast Delta_{1,2} E = c^2(a+b)/(ab(ab-c^2)) >= 0, diagonal dominance margin (1+delta), and noisy diminishing returns.

- Verified 3 exact-Q 2x2 Schur submodularity contrast (7/132), relative diagonal dominance margin (delta=1/2), and noisy precision diminishing returns checks
- Formalized 20 Init-only Lean 4.36.0 theorems including schur_contrast_num, margin_implies_diag_dom, and noisy_marg_monotone_denom (ALL_ZERO_BAD)
