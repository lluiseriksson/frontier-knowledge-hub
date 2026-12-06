# Sweep #13889 — Gerhardt-Peroux-Sore (arXiv:2503.04897): Coalgebraic K-theory (`arXiv:2503.04897`, Cycle #1222)

- **Date:** 2026-12-06
- **Paper:** *Coalgebraic K-theory*, `arXiv:2503.04897` (`math.KT`)
- **Contribution:** [#12976 — `contributions/2026-12-06_gerhardt_peroux_sore_coalgebraic_k_theory/NOTE.md`](../contributions/2026-12-06_gerhardt_peroux_sore_coalgebraic_k_theory/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-13919` | **Lemma ID:** `LEM-2026-12-06-333316581`
- **Verification:** **CLEAN PASS** — verify_gerhardt_peroux_sore_coalgebraic_k_theory.py PASS 77 + GerhardtPerouxSoreCoalgebraicK.lean 20 theorems BAD_AXIOMS=0 on OVH Limburgo (SHA-256 `fec779803d9a8fd796704ba3651d41dc09f2b03b71a98f72cafd19ab928b9d63`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Verified 77 exact zero-float checks for matrix coalgebra counits, cotrace/trace commutativity, cocommutative tensor multiplicativity, and group coalgebra class counts.
Confirmed dual-coalgebra exact sequence rank additivity and Morita HH_0 rank-one lower bounds.
Formalized 20 constructive zero-axiom Lean 4.36.0 theorems including coTraceDiag_bounded, coTraceDiag_full, and coalgebraic_k0_direct_sum.
