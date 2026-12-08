# Sweep #20004 — Exact Prefix Counts and Conditional Collision Costs for 39-Step SHA-256 (`arXiv:2612.11613`, Cycle #1997)

- **Date:** 2026-12-08
- **Paper:** *Exact Prefix Counts and Conditional Collision Costs for 39-Step SHA-256*, `arXiv:2612.11613` (`Cryptanalysis & Hash-Function Collision Algebra (cs.CR)`)
- **Contribution:** [#18508 — `contributions/2026-12-08_sha256_prefix_collision_costs/NOTE.md`](../contributions/2026-12-08_sha256_prefix_collision_costs/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20034` | **Verifier SHA-256:** `63acac7552ad7862577596d3caedcf131e36104205dacca58bdfcca0bb88d2d5`
- **Verification:** **CLEAN PASS** — `python -W error verify_sha256_prefix_collision_costs.py` -> `CHECKS=32`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true Sha256PrefixCollisionCosts.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 32 exact 32-bit/truth-table MAJ-CH cancellations on paper spine vectors, Sigma0/Sigma1 GF(2)-linearity, and |S|/2^96 density factorization
- Formalized 20 Init-only Lean 4.36.0 theorems including sha256_maj_ch_z_cancel, sha256_maj_ch_constant_value, and sigma_xor_assoc (ALL_ZERO_BAD)
