# Sweep #28858 — Completeness and embeddings of free uniform topological vector spaces (`arXiv:2612.08516`, Cycle #3287)

- **Date:** 2026-12-10
- **Paper:** *Completeness and embeddings of free uniform topological vector spaces*, `arXiv:2612.08516` (`General Topology (math.GN)`)
- **Contribution:** [#25872 — `contributions/2026-12-10_free_uniform_tvs/NOTE.md`](../contributions/2026-12-10_free_uniform_tvs/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-28763` | **Verifier SHA-256:** `e5277d19e61301869cb0756ea741586279acc7c9057ea96e384e48661ccaa37b`
- **Verification:** **CLEAN PASS** — `python -W error verify_free_uniform_tvs.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true FreeUniformTvs.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q topological vector space suites confirming bounded F-seminorm subadditivity, McShane-Whitney Lipschitz truncation, and Graev filtration order
- Formalized 20 Init-only Lean 4.36.0 theorems including f_seminorm_subadd_denom, f_seminorm_quotient_le_one, and lipschitz_gap_nonneg (ALL_ZERO_BAD)
