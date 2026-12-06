# Sweep #13411 — Fima-Troupel (arXiv:2504.00596): Generalized Free Wreath Products, Connes' T-Invariant & K-Theory (`arXiv:2504.00596`, Cycle #1189)

- **Date:** 2026-12-06
- **Paper:** *Generalized free wreath products and their operator algebras*, `arXiv:2504.00596` (`math.OA`)
- **Contribution:** [#12523 — `contributions/2026-12-06_fima_troupel_generalized_free_wreath_products/NOTE.md`](../contributions/2026-12-06_fima_troupel_generalized_free_wreath_products/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-13441` | **Lemma ID:** `LEM-2026-12-06-333316548`
- **Verification:** **CLEAN PASS** — verify_fima_troupel_generalized_free_wreath_products.py PASS 489/489 + FimaTroupelFreeWreathK.lean 20 theorems BAD_AXIOMS=0 on OVH Limburgo (SHA-256 `66c6530969f38d9478fcd55572f0e135bcd615f4c5ac76bdfcec51972c69c58f`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Checked Theorem E K-theory rank/torsion signatures (Z^s(+)Z_N, Z) vs (Z(+)Z_N, Z^{s+1}) across 1 <= s, N <= 14.
Verified Theorem A(4) coamenability dichotomy, Theorem B modular period intersections aZ \cap bZ = lcm(a,b)Z, and Theorem D K-amenability equivalences.
Formalized 20 constructive zero-axiom Lean 4.36.0 theorems proving total K-rank steps, signed K-Euler formulas s-1 and -s, coamenability exclusion of dim(B)>=3, and Kac/K-amenability conjunctions.
