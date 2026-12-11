# Sweep #30368 — Two-distance embeddings in R^d with fixed clique covering number (`arXiv:2612.17329`, Cycle #3462)

- **Date:** 2026-12-11
- **Paper:** *Two-distance embeddings in R^d with fixed clique covering number*, `arXiv:2612.17329` (`Combinatorics (math.CO); Metric Geometry (math.MG)`)
- **Contribution:** [#27217 — `contributions/2026-12-11_two_distance_clique_covering/NOTE.md`](../contributions/2026-12-11_two_distance_clique_covering/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-11-30273` | **Verifier SHA-256:** `af5dc8b105fa9807d188143bb54a2f1514f53a582c430466b0b5b3277d1d6a1b`
- **Verification:** **CLEAN PASS** — `python -W error verify_two_distance_clique_covering.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true TwoDistanceCliqueCovering.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q two-distance geometry suites confirming thm:two-point Diophantine factorization, LRS integrality identities, and finite two-distance certificates
- Formalized 20 Init-only Lean 4.36.0 theorems including two_point_eq_rewritten_identity, two_point_n32_s3_k10, and multi_clique_c_ge_4_improves (ALL_ZERO_BAD)
