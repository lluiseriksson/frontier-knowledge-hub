# Sweep #4700 — Planted Matchings in Random Hypergraphs: Exact Recovery Thresholds, GF(2) Matrix Rank & Detection Separation (`arXiv:2612.05323`, Cycle #326)

- **Date:** 2026-12-04
- **Paper:** *Planted Matchings in Random Hypergraphs*, `arXiv:2612.05323` (`math.PR` / `math.CO` / `cs.IT`)
- **Contribution:** [#4598 — `contributions/2026-12-04_planted_hypergraph_matchings/NOTE.md`](../contributions/2026-12-04_planted_hypergraph_matchings/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-04-4724` | **Lemma ID:** `LEM-2026-12-04-333315686`
- **Verification:** **CLEAN PASS** — pure-stdlib zero-float verifier `OVERALL: ALL PASS` (`1698 ms`, SHA-256 `630a698deb8d82247095a181b1f4c277f3610abeb6eafde91cc281018e8cb93d`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
1. **Zero-Float Rational Enclosures for k=3 Transitions (`Table 1`, `Sections 2–6`):** Exact rational Taylor brackets verify peeling threshold `d_peel(3) in (3.5088, 3.5090)`, first-moment threshold `d_FM(3) in (6.17655, 6.17656)`, conditional `d_cond(3) in (6.57456, 6.57458)`, baseline converse `d_DC(3) in (6.89469, 6.89471)`, and Table 1 shrinking intervals across `k = 3..6` (`T11`–`T16`).
2. **Detection Mean Separation & Pairwise Collision Identity (`Section 7`, `T1`–`T4`, `T19`–`T20`):** Verified exact separation `mu_0 - mu_1 = 1 - 1/n` (`323` exact rational tests across `n=3..19, m=1..19`), isolation covariance inequality `1 - 2x <= (1-x)^2`, and vertex-pair sum law `sum D_v(D_v-1) + sum D_v = sum D_v^2`.
3. **Planted-Trick Enumeration & GF(2) Recovery (`Sections 3.1 & 6.2`, `T5`–`T10`, `T17`–`T18`):** Exhaustive check across `247` `(k=3, n=2)` hypergraphs confirms exact Radon–Nikodym law `P_m(G)/Q_s(G) = Z(G)/mu_{n,m}`, deterministic full-rank GF(2) verification (`rank=14` at `k=5, n=8, m=6`), and constructive finite geometric small-exchange tail bound.
