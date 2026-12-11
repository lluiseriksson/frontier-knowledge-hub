# Security evaluation framework for integrated photonic components in quantum key distribution (`arXiv:2612.17145`)

- **Cycle:** `#3586` | **Contrib:** `#27701` | **Sweep:** `#30937`
- **Opportunity ID:** `OPP-2026-12-11-30397`
- **Domain:** `Quantum Physics (quant-ph)`
- **Python Verifier (`-W error`):** [`verify_integrated_photonic_qkd_security.py`](./verify_integrated_photonic_qkd_security.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=5e64a44c3f2bf2ad64dc03946a7b30bbbc780bee992c255798d5f1c11b54a54a`
- **Lean 4.36.0 Module:** [`IntegratedPhotonicQkdSecurity.lean`](./IntegratedPhotonicQkdSecurity.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies photonic-chip QKD PDK non-ideality bounds across passive MMI & carrier-depletion modulators (eq:E_z, eq:E_x, eq:E, eq:R): exact E_X denominator factorization 2 - r1 - r2, balanced E = 3/8 error rate, and p_attack * E < e_monitor ceiling 2/25.

- Verified 3 exact-Q QKD-security suites confirming E_X algebraic simplification, balanced MMI error 3/8, and Devetak-Winter key-rate degradation
- Formalized 20 Init-only Lean 4.36.0 theorems including splitting_denom_factor_identity, ex_denominator_simplification, and attack_prob_strictly_reduces_key_rate (ALL_ZERO_BAD)
