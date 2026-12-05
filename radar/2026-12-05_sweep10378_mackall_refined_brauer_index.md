# Sweep #10378 — Steenrod-Refined Period-Index Obstructions for Brauer Classes & Integral Hodge Counterexamples (`arXiv:2605.26407`, Cycle #826)

- **Date:** 2026-12-05
- **Paper:** *Refined index obstructions for Brauer classes on an abelian variety*, `arXiv:2605.26407` (`Brauer Groups, Period-Index Obstructions & Integral Hodge Conjecture`)
- **Contribution:** [#9916 — `contributions/2026-12-05_mackall_refined_brauer_index/NOTE.md`](../contributions/2026-12-05_mackall_refined_brauer_index/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-10408` | **Lemma ID:** `LEM-2026-12-05-333316185`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_mackall_refined_brauer_index.py`, `-W error`, 282 exact Fraction-Chern/Steenrod-congruence checks, sha256 `ebb0c5c3d530f6c19cc53b6959fc7b7f27020ac17d14b70b88c9d9e895266078`) + Lean 4.36.0 (`MackallRefinedBrauerIndex.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `ebb0c5c3d530f6c19cc53b6959fc7b7f27020ac17d14b70b88c9d9e895266078`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Severi-Brauer Steenrod refinement (Theorem intro: thm): strengthens de Jong-Perry integrality with mod-2 Sq^{2l} and mod-p P^l polynomial constraints on C_i.
- Strict separation on abelian varieties (Example ex: obsdjp): explicitly rules out divisors d that survive de Jong-Perry alone.
- New integral Hodge counterexamples: algorithmically constructs fresh failures of the integral Hodge conjecture via parametrizing rational Hodge tuples (c_j).
