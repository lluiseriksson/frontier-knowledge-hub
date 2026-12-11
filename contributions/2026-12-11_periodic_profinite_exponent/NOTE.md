# Finite exponent for periodic profinite groups (`arXiv:2612.17142`)

- **Cycle:** `#3587` | **Contrib:** `#27702` | **Sweep:** `#30938`
- **Opportunity ID:** `OPP-2026-12-11-30398`
- **Domain:** `Group Theory (math.GR)`
- **Python Verifier (`-W error`):** [`verify_periodic_profinite_exponent.py`](./verify_periodic_profinite_exponent.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=28da7a80b031c4bccddc85d163d6ac1bf8eaeeb3da311f48f4822348b4202b06`
- **Lean 4.36.0 Module:** [`PeriodicProfiniteExponent.lean`](./PeriodicProfiniteExponent.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Zelmanov-style finite-exponent profinite proof components (prop:class, eq:mxJ1, eq:full): F_p norm identity sum_{j=0}^{p-1} x^j = (x - 1)^{p - 1} mod p, E_8 Lie codimension floor max(248, n + 1), and 3x3 Jordan sandwich A^2 = 2B.

- Verified 3 exact-algebra suites confirming Frobenius norm identities mod p in {2,3,5,7}, E_8 codimension bounds >= 248, and 3x3 sandwich relations
- Formalized 20 Init-only Lean 4.36.0 theorems including norm_poly_telescoping, simple_lie_e8_bound_below_247, and support_subset_twice_codim (ALL_ZERO_BAD)
