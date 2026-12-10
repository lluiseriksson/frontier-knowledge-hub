# Sweep #29862 — Normalized ground states of a Schrodinger equation with Caffarelli--Kohn--Nirenberg weights: well-posedness, uniqueness and stability (`arXiv:2612.15443`, Cycle #3401)

- **Date:** 2026-12-10
- **Paper:** *Normalized ground states of a Schrodinger equation with Caffarelli--Kohn--Nirenberg weights: well-posedness, uniqueness and stability*, `arXiv:2612.15443` (`Analysis of PDEs (math.AP)`)
- **Contribution:** [#26771 — `contributions/2026-12-10_ckn_weighted_nls_ground/NOTE.md`](../contributions/2026-12-10_ckn_weighted_nls_ground/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-29767` | **Verifier SHA-256:** `153f4437dba1458eef03f168f0e7dc6aff7aca480149d59db08cbf9268c83fa1`
- **Verification:** **CLEAN PASS** — `python -W error verify_ckn_weighted_nls_ground.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true CknWeightedNlsGround.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q weighted-NLS suites confirming CKN subcritical/critical exponent ordering, Bessel dimension window 2 < N/(a+1) < N, and critical dilation balance
- Formalized 20 Init-only Lean 4.36.0 theorems including bessel_effective_dim_gt_two, mass_subcritical_above_two, and sobolev_ckn_denom_pos (ALL_ZERO_BAD)
