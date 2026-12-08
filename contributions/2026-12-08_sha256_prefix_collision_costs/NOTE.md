# Exact Prefix Counts and Conditional Collision Costs for 39-Step SHA-256 (`arXiv:2612.11613`)

- **Cycle:** `#1997` | **Contrib:** `#18508` | **Sweep:** `#20004`
- **Opportunity ID:** `OPP-2026-12-08-20034`
- **Domain:** `Cryptanalysis & Hash-Function Collision Algebra (cs.CR)`
- **Python Verifier (`-W error`):** [`verify_sha256_prefix_collision_costs.py`](./verify_sha256_prefix_collision_costs.py) — `CHECKS=32`, `OVERALL: ALL PASS`, `CERT_SHA256=63acac7552ad7862577596d3caedcf131e36104205dacca58bdfcca0bb88d2d5`
- **Lean 4.36.0 Module:** [`lean/Sha256PrefixCollisionCosts.lean`](./lean/Sha256PrefixCollisionCosts.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Proves bitwise MAJ(a,b,z) XOR CH(!(a XOR b),f,z) z-variable cancellation across dense SHA-256 spines and linear Sigma0/Sigma1 identities.

- Verified 32 exact 32-bit/truth-table MAJ-CH cancellations on paper spine vectors, Sigma0/Sigma1 GF(2)-linearity, and |S|/2^96 density factorization
- Formalized 20 Init-only Lean 4.36.0 theorems including sha256_maj_ch_z_cancel, sha256_maj_ch_constant_value, and sigma_xor_assoc (ALL_ZERO_BAD)
