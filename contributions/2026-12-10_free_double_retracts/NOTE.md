# A Note on Retracts of Doubles of Free Groups (`arXiv:2612.09290`)

- **Cycle:** `#3017` | **Contrib:** `#24532` | **Sweep:** `#27253`
- **Opportunity ID:** `OPP-2026-12-10-27158`
- **Domain:** `Geometric Group Theory (math.GR)`
- **Python Verifier (`-W error`):** [`verify_free_double_retracts.py`](./verify_free_double_retracts.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=dc88b4a78b4a861fcf5eee595573ea531c11408bd8cd9ef0f57199220365f597`
- **Lean 4.36.0 Module:** [`FreeDoubleRetracts.lean`](./FreeDoubleRetracts.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies free-group F_2 retract homomorphism and idempotence r(r(g)) = r(g), root uniqueness x^k = y^k => x = y lem:rootunique & transmission lem:transmission, and Bass-Serre double Euler characteristic 2*(1-n) - (1-rk(H)) = 1 - 2n + rk(H).

- Verified 3 exact free-word/combinatorial suites covering F_2 retraction homomorphisms, distinct-word power separation, and Bass-Serre double rank formulas
- Formalized 20 Init-only Lean 4.36.0 theorems including euler_double_identity, schreier_rank_step, and abelian_conjugate_invariant (ALL_ZERO_BAD)
