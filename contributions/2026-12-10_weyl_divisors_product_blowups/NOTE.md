# On Weyl divisors on blow-ups of products of projective spaces (`arXiv:2612.08319`)

- **Cycle:** `#3346` | **Contrib:** `#25931` | **Sweep:** `#28917`
- **Opportunity ID:** `OPP-2026-12-10-28822`
- **Domain:** `Algebraic Geometry (math.AG)`
- **Python Verifier (`-W error`):** [`verify_weyl_divisors_product_blowups.py`](./verify_weyl_divisors_product_blowups.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=f71837cd151213ccc9b2a829fc306a599db346a1e7091c297fc2762d1bca3205`
- **Lean 4.36.0 Module:** [`WeylDivisorsProductBlowups.lean`](./WeylDivisorsProductBlowups.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Generalized Max Noether quadratic and linear system (-1, 1) on X_6^{2,3} (thm:product-noether), anticanonical coefficient ((a-1)(p-1) - 1) for P^2 x P^2 and P^3 x P^3 (eq:canonical), and Cremona shift difference invariance (eq:crem).

- Verified 3 exact-Q birational-geometry suites confirming Max Noether identities on Bl_6(P^2 x P^2), anticanonical weights, and Cremona shifts
- Formalized 20 Init-only Lean 4.36.0 theorems including cremona_difference_invariant, cremona_self_sum_preservation, and product_two_noether_expand (ALL_ZERO_BAD)
