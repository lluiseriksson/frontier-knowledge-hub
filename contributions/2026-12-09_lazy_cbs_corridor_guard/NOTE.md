# Symmetry Reasoning for Lazy Conflict-Based Search in Multi-Agent Path Finding (`arXiv:2612.10429`)

- **Cycle:** `#2578` | **Contrib:** `#21468` | **Sweep:** `#23699`
- **Opportunity ID:** `OPP-2026-12-09-23604`
- **Domain:** `Multi-Agent Path Finding, Symmetry Reasoning & Lazy CBS Soundness (cs.AI, cs.MA)`
- **Python Verifier (`-W error`):** [`verify_lazy_cbs_corridor_guard.py`](./verify_lazy_cbs_corridor_guard.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=32219209edfebb94ddc87a3a78d884c6b6949c8325209fa0befd1d7def77dd6e`
- **Lean 4.36.0 Module:** [`lean/LazyCbsCorridorGuard.lean`](./lean/LazyCbsCorridorGuard.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies corridor exit gap separation >= L + 1 in both disjunctive branches, monotone target barrier suffix blocking, and rectangle barrier geometry.

- Verified 3 exact corridor disjunctive separation, monotone target guard suffix, and 2D rectangle barrier grid checks
- Formalized 20 Init-only Lean 4.36.0 theorems including corridor_branch1_sep, corridor_branch2_sep, and target_suffix_monotone (ALL_ZERO_BAD)
