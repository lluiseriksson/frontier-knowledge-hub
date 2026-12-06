# Sweep #13865 — Hennion-Holstein-Robalo (arXiv:2503.15198): Gluing Matrix Factorizations via Three Orientation Obstructions (`arXiv:2503.15198`, Cycle #1198)

- **Date:** 2026-12-06
- **Paper:** *Gluing invariants of Donaldson--Thomas type -- Part II: Matrix Factorizations*, `arXiv:2503.15198` (`math.AG`)
- **Contribution:** [#12952 — `contributions/2026-12-06_hennion_holstein_robalo_gluing_dt_matrix_factorizations/NOTE.md`](../contributions/2026-12-06_hennion_holstein_robalo_gluing_dt_matrix_factorizations/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-13895` | **Lemma ID:** `LEM-2026-12-06-333316557`
- **Verification:** **CLEAN PASS** — verify_hennion_holstein_robalo_gluing_dt_matrix_factorizations.py PASS 538/538 + HennionHolsteinRobaloGluingMF.lean 20 theorems BAD_AXIOMS=0 on OVH Limburgo (SHA-256 `3f1608295641d0caaabe79de16022d97dbd030ae8234a5ecaa3fd84f28f0c078`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Verified associativity, commutativity, and exponent-4 structure of the mod-2 Stiefel-Whitney 3-jet ring F_2[t]/(t^4) and additive Z/2 x Z/2 splitting on the oriented beta_1=0 subgroup.
Checked Clifford algebra Morita 2-periodicity dim Cl_{2k} = (2^k)^2 and Knorrer stabilization quadrupling across ranks 0 <= k <= 9.
Formalized 20 constructive zero-axiom Lean 4.36.0 theorems proving SW 3-jet commutativity, oriented beta_2/beta_3 linearity, order-2 oriented squaring, and Knorrer rank-parity invariance.
