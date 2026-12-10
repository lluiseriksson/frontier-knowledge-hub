# Sweep #26757 — Line-transitive linear spaces and Suzuki groups Sz(q) (`arXiv:2612.09410`, Cycle #2966)

- **Date:** 2026-12-10
- **Paper:** *Line-transitive linear spaces and Suzuki groups Sz(q)*, `arXiv:2612.09410` (`Group Theory & Finite Geometry (math.GR)`)
- **Contribution:** [#24111 — `contributions/2026-12-10_suzuki_groups_linear_spaces/NOTE.md`](../contributions/2026-12-10_suzuki_groups_linear_spaces/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-26662` | **Verifier SHA-256:** `be8446de02ae2590d368b4397a0045f7d1dc1a4519566dc67aebebc5da67f55e`
- **Verification:** **CLEAN PASS** — `python -W error verify_suzuki_linear_spaces.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true SuzukiGroupsLinearSpaces.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Z/Q suites covering Fano/AG(2,3)/PG(2,4) incidence systems, Sz(8)/Sz(32) cyclotomic factorizations, and subfield involution estimates
- Formalized 20 Init-only Lean 4.36.0 theorems including linear_space_fisher_r_ge_k, suzuki_torus_factorization, and subfield_bound_q0 (ALL_ZERO_BAD)
