# Cluster realization of q-Painleve symmetries revisited (`arXiv:2612.17090`)

- **Cycle:** `#3616` | **Contrib:** `#28081` | **Sweep:** `#31412`
- **Opportunity ID:** `OPP-2026-12-11-30427`
- **Domain:** `Algebraic Geometry (math.AG); Combinatorics (math.CO)`
- **Python Verifier (`-W error`):** [`verify_q_painleve_cluster_sarkisov.py`](./verify_q_painleve_cluster_sarkisov.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=398d7a9cfa4286769a2e5019f4661862ae14aa7720d0c9c9504df1ad9c86e0c2`
- **Lean 4.36.0 Module:** [`QPainleveClusterSarkisov.lean`](./QPainleveClusterSarkisov.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Sarkisov-factorization cluster modular groupoid equivalence for Picard lattices with boundary (eq:rank, eq:plane, eq:ruled): Noether K_S^2 + rho = 10 invariance across blowups, quadratic Cremona & cubic de Jonquieres multiplicities, F_1 ruled-surface identities, and Z/4Z cyclic shift involution.

- Verified 3 exact-Q algebraic-surface suites confirming Noether Picard rank conservation, Cremona/de Jonquieres/F_1 multiplicity sums, and order-4 boundary shifts
- Formalized 20 Init-only Lean 4.36.0 theorems including noether_blowup_step, z4_cyclic_half_shift_involution, and cremona_quadratic_noether_check (ALL_ZERO_BAD)
