# Sharp source thresholds and higher-order Sobolev regularity for degenerate elliptic equations (`arXiv:2612.09698`)

- **Cycle:** `#2851` | **Contrib:** `#23241` | **Sweep:** `#25752`
- **Opportunity ID:** `OPP-2026-12-10-25657`
- **Domain:** `Analysis of PDEs & Harmonic Analysis, Degenerate Elliptic Besov Thresholds (math.AP)`
- **Python Verifier (`-W error`):** [`verify_besov_thresholds.py`](./verify_besov_thresholds.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=3751eb0da0268249fd45bf1ae0a8bf28cf1c7bb8fcc36f41a039e871a3f32159`
- **Lean 4.36.0 Module:** [`SharpBesovDegenerateElliptic.lean`](./SharpBesovDegenerateElliptic.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies planar Besov critical dichotomy d_crit(p)=min(2,(p^2+1)/(p-1)^2) phase transition at p^2-4p+1=0 (17/9 at p=4, 13/8 at p=5), conical gap identity, and beta+a=1.

- Verified 3 exact-Q suites covering planar Besov transition around p = 2 + sqrt(3), 1 + 2p/(p-1)^2 strict antitonicity, and Holder thresholds
- Formalized 20 Init-only Lean 4.36.0 theorems including phase_transition_identity, nontrivial_below_two_for_p_ge_four, and besov_beta_plus_a_one (ALL_ZERO_BAD)
