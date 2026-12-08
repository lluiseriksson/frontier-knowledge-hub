# Sweep #18166 — Finite-Temp GUE AKNS & sigma-Painleve IV (`arXiv:2612.07346`, Cycle #1494)

- **Date:** 2026-12-08
- **Paper:** *Integro-differential integrable equations for random matrices and directed polymers*, `arXiv:2612.07346` (`Integrable Systems / Random Matrices & Directed Polymers (math-ph, math.PR)`)
- **Contribution:** [#16994 — `contributions/2026-12-08_ftgue_integro_diff_akns_piv/NOTE.md`](../contributions/2026-12-08_ftgue_integro_diff_akns_piv/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18196` | **Lemma ID:** `LEM-2026-12-08-333316853`
- **Verification:** **CLEAN PASS** — python -W error verify_ftgue_integro_diff_akns_piv.py -> CHECKS=233/233, OVERALL: ALL PASS; lean -DwarningAsError=true FtgueIntegroDiffAknsPiv.lean -> 20 theorems, 0 sorry, 0 classical/quotient axioms (SHA-256 `648e439a4d6371c7677f4804c0299f20ec779ec92901615fb1a27e7d775b7b7d`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exact rational Cauchy geometric kernel splitting (lam^n/zeta^n - 1)/(lam - zeta) = sum lam^k / zeta^{k+1} and Hermite Christoffel-Darboux identity through n=6
Exact algebraic degeneration of integro-differential sigma-Painleve IV eq:theo2c under dsigma = delta_0 to classical Jimbo-Miwa-Okamoto eq:PIV via e877 factorization
Exact nonlocal AKNS bilinear flux cancellation and non-abelian Merola-Ragnisco-Tu lattice step invariants
