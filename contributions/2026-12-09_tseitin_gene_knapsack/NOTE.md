# GRGreP: Pruning Gene Modification Strategies for Growth-Coupled Production via Tseitin Transformation and Rank-Guided Greedy Search (`arXiv:2612.10363`)

- **Cycle:** `#2604` | **Contrib:** `#21494` | **Sweep:** `#23725`
- **Opportunity ID:** `OPP-2026-12-09-23630`
- **Domain:** `Molecular Networks & Metabolic Gene Pruning (q-bio.MN)`
- **Python Verifier (`-W error`):** [`verify_tseitin_gene_knapsack.py`](./verify_tseitin_gene_knapsack.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=d7230266991d330e2c24a47217a113d61b11436449e705f1f3ec61a86210b042`
- **Lean 4.36.0 Module:** [`lean/TseitinGeneKnapsack.lean`](./lean/TseitinGeneKnapsack.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact Tseitin AND CNF-to-ILP Boolean equivalence across all 16 truth vectors, stoichiometric flux knockout x_i=0, and gene pruning bounds.

- Verified 3 exact exhaustive 16-state Tseitin AND3 CNF/ILP equivalence, FBA knockout growth-coupling, and 2-input pruning cardinality checks
- Formalized 20 Init-only Lean 4.36.0 theorems including ilp_and3_one_when_all_one, flux_knockout_growth_coupled, and knockout_forces_zero_flux (ALL_ZERO_BAD)
