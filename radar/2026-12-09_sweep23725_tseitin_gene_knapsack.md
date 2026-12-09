# Sweep #23725 — GRGreP: Pruning Gene Modification Strategies for Growth-Coupled Production via Tseitin Transformation and Rank-Guided Greedy Search (`arXiv:2612.10363`, Cycle #2604)

- **Date:** 2026-12-09
- **Paper:** *GRGreP: Pruning Gene Modification Strategies for Growth-Coupled Production via Tseitin Transformation and Rank-Guided Greedy Search*, `arXiv:2612.10363` (`Molecular Networks & Metabolic Gene Pruning (q-bio.MN)`)
- **Contribution:** [#21494 — `contributions/2026-12-09_tseitin_gene_knapsack/NOTE.md`](../contributions/2026-12-09_tseitin_gene_knapsack/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-23630` | **Verifier SHA-256:** `d7230266991d330e2c24a47217a113d61b11436449e705f1f3ec61a86210b042`
- **Verification:** **CLEAN PASS** — `python -W error verify_tseitin_gene_knapsack.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true TseitinGeneKnapsack.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact exhaustive 16-state Tseitin AND3 CNF/ILP equivalence, FBA knockout growth-coupling, and 2-input pruning cardinality checks
- Formalized 20 Init-only Lean 4.36.0 theorems including ilp_and3_one_when_all_one, flux_knockout_growth_coupled, and knockout_forces_zero_flux (ALL_ZERO_BAD)
