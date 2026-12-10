# Sweep #28917 — On Weyl divisors on blow-ups of products of projective spaces (`arXiv:2612.08319`, Cycle #3346)

- **Date:** 2026-12-10
- **Paper:** *On Weyl divisors on blow-ups of products of projective spaces*, `arXiv:2612.08319` (`Algebraic Geometry (math.AG)`)
- **Contribution:** [#25931 — `contributions/2026-12-10_weyl_divisors_product_blowups/NOTE.md`](../contributions/2026-12-10_weyl_divisors_product_blowups/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-28822` | **Verifier SHA-256:** `f71837cd151213ccc9b2a829fc306a599db346a1e7091c297fc2762d1bca3205`
- **Verification:** **CLEAN PASS** — `python -W error verify_weyl_divisors_product_blowups.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true WeylDivisorsProductBlowups.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q birational-geometry suites confirming Max Noether identities on Bl_6(P^2 x P^2), anticanonical weights, and Cremona shifts
- Formalized 20 Init-only Lean 4.36.0 theorems including cremona_difference_invariant, cremona_self_sum_preservation, and product_two_noether_expand (ALL_ZERO_BAD)
