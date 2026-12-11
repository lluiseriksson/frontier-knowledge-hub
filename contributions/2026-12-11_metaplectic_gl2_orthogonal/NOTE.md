# Distinguished self-dual representations of metaplectic GL(2) (`arXiv:2612.15399`)

- **Cycle:** `#3440` | **Contrib:** `#27195` | **Sweep:** `#30346`
- **Opportunity ID:** `OPP-2026-12-11-30251`
- **Domain:** `Representation Theory (math.RT)`
- **Python Verifier (`-W error`):** [`verify_metaplectic_gl2_orthogonal.py`](./verify_metaplectic_gl2_orthogonal.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=ace21122ff320193a36c2c193d517d2bbea18f124be471ded19fd3615ef1c3ec`
- **Lean 4.36.0 Module:** [`MetaplecticGl2Orthogonal.lean`](./MetaplecticGl2Orthogonal.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies local-field square condition -1 in (F^x)^2 on primes p == 1 (mod 4) (5, 13, 17, 29), Frobenius-Schur indicator eps(rho) = +1 orthogonality & dualizing involution pi^sigma ~= pi^v fixing Z~ & U~, and Hilbert-symbol character triviality on squares.

- Verified 3 exact-Q metaplectic-representation suites confirming Legendre(-1, p) == +1 on p == 1 mod 4, symmetric bilinear invariance & sigma^2 = id, and -x^2 squareness on F_5
- Formalized 20 Init-only Lean 4.36.0 theorems including frobenius_schur_sq_one, symplectic_form_alternating, and dualizing_involution_order_two (ALL_ZERO_BAD)
