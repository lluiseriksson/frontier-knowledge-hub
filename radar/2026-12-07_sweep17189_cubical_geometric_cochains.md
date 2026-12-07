# Sweep #17189 — Geometric vs Cubical Cochains (FMMS) (`arXiv:2612.07649`, Cycle #1407)

- **Date:** 2026-12-07
- **Paper:** *Geometric cochains and cubical cochains: on a conjecture of Friedman, Medina-Mardones and Sinha*, `arXiv:2612.07649` (`math.GT, math.AT`)
- **Contribution:** [#16077 — `contributions/2026-12-07_cubical_geometric_cochains/NOTE.md`](../contributions/2026-12-07_cubical_geometric_cochains/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-07-17219` | **Lemma ID:** `LEM-2026-12-07-333316766`
- **Verification:** **CLEAN PASS** — verify_cubical_geometric_cochains.py verified dyadic subdivision counts 2^(n*d), Euler invariant chi(I^d)=1 under sd^1 for d=1..6, and strict Mayer-Vietoris exactness (SHA-256 `6c8d6921307de050b3b5a07e4aae7f7586db68f821a4cf611cf18ef634203d9a`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Formalized dyadic subdivision multiplicities `sdSubcubes d = 2^d = 1 + complementRank d` and iterated `sdIterCount n d = 2^(n*d)` cleanly in zero-axiom Lean.
- Proved strict Mayer-Vietoris cochain exactness `mvJoin (mvRestrict alpha) = 0` for `0 -> D(U u V) -> D(U) + D(V) -> D(U n V) -> 0`.
- Verified Euler characteristic preservation `chi(I^d) = 1` across `d = 0..5` in Lean and `sd^1` cell complexes for `d = 1..6` in Python.
