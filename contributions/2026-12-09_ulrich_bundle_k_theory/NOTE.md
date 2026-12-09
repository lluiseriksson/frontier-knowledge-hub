# A K-theory obstruction to ranks of Ulrich bundles (`arXiv:2612.10140`)

- **Cycle:** `#2679` | **Contrib:** `#21914` | **Sweep:** `#24245`
- **Opportunity ID:** `OPP-2026-12-09-24150`
- **Domain:** `Algebraic Geometry, Ulrich Bundles & K-Theory Obstructions (math.AG)`
- **Python Verifier (`-W error`):** [`verify_ulrich_bundle_k_theory.py`](./verify_ulrich_bundle_k_theory.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=90d3d6f119e0c4ccfccea3bd4812b8865ce0597ddf90b1dbb1a7947970e20d1e`
- **Lean 4.36.0 Module:** [`lean/UlrichBundleKTheory.lean`](./lean/UlrichBundleKTheory.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Ulrich Hilbert polynomial P_E(t) = r*delta*C(t+m,m), power-of-two divisibility 2^{floor((m-1)/2)} | rk(E), B_D(T) inversion, and M(D,s).

- Verified 3 exact-integer/Q Ulrich rank divisibility obstructions (m=5, delta=6, M=144; m=7, delta=15, M=45) and B_3(T) reciprocal series
- Formalized 20 Init-only Lean 4.36.0 theorems including ulrich_hilbert_linear_in_rank, prime_exp_monotone_in_s, and rank_divisibility_preserves_pos (ALL_ZERO_BAD)
