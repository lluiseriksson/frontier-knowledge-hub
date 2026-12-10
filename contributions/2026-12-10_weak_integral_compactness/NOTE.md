# Compactness of operators via weak-integral representations (`arXiv:2612.08647`)

- **Cycle:** `#3252` | **Contrib:** `#25507` | **Sweep:** `#28378`
- **Opportunity ID:** `OPP-2026-12-10-28283`
- **Domain:** `Classical & Functional Analysis (math.CA; math.FA)`
- **Python Verifier (`-W error`):** [`verify_weak_integral_compactness.py`](./verify_weak_integral_compactness.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=ec20f5339d3731334dfedbfe9bea093b36beb7577646c2a02ec8638961e3513f`
- **Lean 4.36.0 Module:** [`WeakIntegralCompactness.lean`](./WeakIntegralCompactness.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies weak-integral operator norm bound |<Tx, y*>| <= int ||S_w|| d mu (eq:simple_argument), Bloom two-weight conjugate exponent identity 1/p + 1/q' = 5/6 (eq:BloomWeight) with zero-mean BMO oscillation 3/2 (eq:SharpMaxNu), and CZO kernel smoothness (eq:kernel:smoothness).

- Verified 3 exact-Q harmonic/functional analysis suites confirming weak-integral representation norm domination, Bloom conjugate exponent symmetry, and BMO oscillation L1 mean 3/2
- Formalized 20 Init-only Lean 4.36.0 theorems including bmo_zero_mean_cube, conjugate_holder_identity, and kernel_smoothness_symmetric (ALL_ZERO_BAD)
