# Sweep #9829 — Higher Kazhdan K_0-Classes for One-Relator Groups & Baum-Connes Euler Classes (`arXiv:2609.00493`, Cycle #722)

- **Date:** 2026-12-05
- **Paper:** *Higher Kazhdan projections for one relator groups*, `arXiv:2609.00493` (`Noncommutative Geometry, Operator K-Theory & Geometric Group Theory`)
- **Contribution:** [#9445 — `contributions/2026-12-05_higher_kazhdan_one_relator/NOTE.md`](../contributions/2026-12-05_higher_kazhdan_one_relator/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-9859` | **Lemma ID:** `LEM-2026-12-05-333316081`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_higher_kazhdan_one_relator.py`, `-W error`, 75 exact Baum-Connes/SL2Z-amalgam/one-relator-L2-Betti checks, sha256 `b31d588337d74a0255e5e690448712417fe585492bba63104fa5a0488adcfd0c`) + Lean 4.36.0 (`HigherKazhdanOneRelator.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `b31d588337d74a0255e5e690448712417fe585492bba63104fa5a0488adcfd0c`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Baum-Connes combinatorial Euler formula (`Theorem main thm1`): identifies `(-1)^n [p_n] = mu^G([Eul^{cmb}]) = sum_{sigma in G \ SX} (-1)^{|sigma|} [rho_sigma]`, recovering `beta^{(2)}_1(SL(2,Z)) = 1/12` via `Z_4 *_{Z_2} Z_6`.
- Explicit one-relator class (`Theorem theorem: one relator groups`): under spectral gap of `Delta_1`, proves `[p_1] = (|X| - 1)[1] - [e] in K_0(C^*_r(G))` from the proper-power decomposition of `r = w^m`.
- Hyperbolic delocalized `L^2`-Betti invariants (`Corollary corollary: l2 Betti numbers...`): pairs `[p_1]` with delocalized traces `tau_{<g>}` for explicit non-vanishing formulas on hyperbolic one-relator groups.
