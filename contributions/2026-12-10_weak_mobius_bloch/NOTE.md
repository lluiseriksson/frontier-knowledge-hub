# Weak Mobius-Invariant Spaces and Composition Operators (`arXiv:2612.08886`)

- **Cycle:** `#3165` | **Contrib:** `#25420` | **Sweep:** `#28291`
- **Opportunity ID:** `OPP-2026-12-10-28196`
- **Domain:** `Functional Analysis / Complex Variables (math.FA; math.CV)`
- **Python Verifier (`-W error`):** [`verify_weak_mobius_bloch.py`](./verify_weak_mobius_bloch.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=0d1885eec1a06c137efdbc9642dca08d49a3ea857aa08f7c5edf752b1e07c543`
- **Lean 4.36.0 Module:** [`WeakMobiusBloch.lean`](./WeakMobiusBloch.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Mobius Schwarz-Pick invariant weight eq:isometry, radial growth envelope and Bloch seminorm lower bound beta(f) >= 2|c| lem:radial-growth/eq:beta-lower, and boundary test distance 2 eq:dist-two.

- Verified 3 exact-Q Bloch-space suites confirming Schwarz-Pick automorphism weight identity 1, rational log radial envelopes, and b_1 derivative supremum 2
- Formalized 20 Init-only Lean 4.36.0 theorems including mobius_schwarz_pick_denom, bloch_test_function_sup, and bloch_derivative_weight_factor (ALL_ZERO_BAD)
