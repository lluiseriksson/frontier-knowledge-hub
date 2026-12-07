# Sweep #17201 — Metric Dimension Contraction (`arXiv:2612.06504`, Cycle #1419)

- **Date:** 2026-12-07
- **Paper:** *Metric Dimension and Minors of Graphs*, `arXiv:2612.06504` (`math.CO`)
- **Contribution:** [#16089 — `contributions/2026-12-07_metric_dimension_minor_blowup/NOTE.md`](../contributions/2026-12-07_metric_dimension_minor_blowup/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-07-17231` | **Lemma ID:** `LEM-2026-12-07-333316778`
- **Verification:** **CLEAN PASS** — verify_metric_dimension_minor_blowup.py built R_3 (20 verts, 56 edges) and R_3/e, verifying diam=2, mu(R_3)<=5, and 7 twin pairs (SHA-256 `7ade42a943ded077185c1368398fc232b3858eaf48d0fe7c901c6509ac49a7b4`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Formalized exponential gap `pow2_contract_strict` (`k + 2 < 2^k - 1` for all `k >= 3`) and twin-pair step `rkContractLower (k+1) = 2 * rkContractLower k + 1` in zero-axiom Lean 4.36.0.
- Built exact `R_3` (`20` vertices, `56` edges) and contracted `R_3/e` (`19` vertices) in Python, proving `diam(R_3) = diam(R_3/e) = 2` (`newlemma1`).
- Verified distinct locating distance tuples on `L = {l0, l1, l2, v1, v2}` (`mu <= 5`) vs `7` twin pairs `{a_S, b_S}` in `R_3/e` (`newlemma2`).
