# Cyclic Triple Covers of Elliptic Curves and a Hermitian Modular Fourfold II: Theta Constants and Periods (`arXiv:2612.10128`)

- **Cycle:** `#2683` | **Contrib:** `#21918` | **Sweep:** `#24249`
- **Opportunity ID:** `OPP-2026-12-09-24154`
- **Domain:** `Algebraic Geometry & Number Theory, Cyclic Triple Covers & Prym Periods (math.AG, math.NT)`
- **Python Verifier (`-W error`):** [`verify_cyclic_triple_cover_prym.py`](./verify_cyclic_triple_cover_prym.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=366a7c2df733e7c29a045ffaf70e088a21decd431634f4302345d8f3ed027386`
- **Lean 4.36.0 Module:** [`lean/CyclicTripleCoverPrym.lean`](./lean/CyclicTripleCoverPrym.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies polarized symplectic group invariance M J_Delta M^T = J_Delta, Hesse j-invariant ratio, and Prym triple-cover divisor sum = 3a.

- Verified 3 exact-integer/Q checks on polarized symplectic M J_Delta M^T = J_Delta, triple-cover divisor recovery (sum = 0 mod 3), and j(E) at U=2, V=1
- Formalized 20 Init-only Lean 4.36.0 theorems including recovery_divisor_mod3, symp_transvection_preserves, and riemann_hurwitz_prym_genus_bound (ALL_ZERO_BAD)
