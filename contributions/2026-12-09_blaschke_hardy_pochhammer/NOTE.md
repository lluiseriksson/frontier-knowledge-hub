# Rigidity of Blaschke multipliers (`arXiv:2612.10486`)

- **Cycle:** `#2558` | **Contrib:** `#21448` | **Sweep:** `#23679`
- **Opportunity ID:** `OPP-2026-12-09-23584`
- **Domain:** `Complex Function Spaces, Blaschke Multipliers & Weighted Hardy Norms (math.CV, math.FA)`
- **Python Verifier (`-W error`):** [`verify_blaschke_hardy_pochhammer.py`](./verify_blaschke_hardy_pochhammer.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=6b0c9f89a50360cc4de09672328170f31764fb1fb40e245e190d553a911917d6`
- **Lean 4.36.0 Module:** [`lean/BlaschkeHardyPochhammer.lean`](./lean/BlaschkeHardyPochhammer.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies weighted Hardy monomial norm ratio (n+1)/(n+lambda) trichotomy across H^2, Bergman, and Dirichlet regimes plus Pochhammer kernel weights.

- Verified 3 exact-Q Hardy/Bergman/Dirichlet norm ratio trichotomy, Pochhammer factorial recurrence, and kernel coefficient growth checks
- Formalized 20 Init-only Lean 4.36.0 theorems including bergman_ratio_gap_pos, hardy_classical_gap_zero, and dirichlet_ratio_excess (ALL_ZERO_BAD)
