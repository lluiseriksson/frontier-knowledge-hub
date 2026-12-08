# Measuring Change in Income Inequality: An Axiomatic Approach with Applications to Europe and US (`arXiv:2612.11318`)

- **Cycle:** `#1869` | **Contrib:** `#18380` | **Sweep:** `#19876`
- **Opportunity ID:** `OPP-2026-12-08-19906`
- **Domain:** `Axiomatic Economics & Inequality Metrics (econ.GN)`
- **Python Verifier (`-W error`):** [`verify_axiomatic_inequality_change_ratio.py`](./verify_axiomatic_inequality_change_ratio.py) — `CHECKS=18`, `OVERALL: ALL PASS`, `CERT_SHA256=ed8be67ba260dbdee13fc0004a6c9c655e1749105af759c1a2a9c0f3803d12d0`
- **Lean 4.36.0 Module:** [`lean/AxiomaticInequalityChangeRatio.lean`](./lean/AxiomaticInequalityChangeRatio.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0 sorry`, `0 omega`, `0 simp`, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Characterizes inequality-change indices I(x,y) = theta(y)/theta(x) via scale/replication invariance, strict Pigou-Dalton transfer drop, and generalized entropy weight w_g.

- Verified exact Q ratio cocycles I(x,y)I(y,z)=I(x,z), scale/k-replication invariance, strict Pigou-Dalton dispersion drop, and alpha=0,1 entropy weight summation = 1
- Formalized 20 Init-only Lean 4.36.0 theorems for exact Pigou-Dalton squared-deviation identity and strict reduction delta < y - x -> drop (ALL_ZERO_BAD)
