# Normalized ground states of a Schrodinger equation with Caffarelli--Kohn--Nirenberg weights: well-posedness, uniqueness and stability (`arXiv:2612.15443`)

- **Cycle:** `#3401` | **Contrib:** `#26771` | **Sweep:** `#29862`
- **Opportunity ID:** `OPP-2026-12-10-29767`
- **Domain:** `Analysis of PDEs (math.AP)`
- **Python Verifier (`-W error`):** [`verify_ckn_weighted_nls_ground.py`](./verify_ckn_weighted_nls_ground.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=153f4437dba1458eef03f168f0e7dc6aff7aca480149d59db08cbf9268c83fa1`
- **Lean 4.36.0 Module:** [`CknWeightedNlsGround.lean`](./CknWeightedNlsGround.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies CKN exponent window 2 < q_flat = 2 + 4*(1 + a - b)/(N + 2b) < q* across N = 3..5 (eq:hyp), non-integer effective Bessel cone dimension d_eff = N/(a + 1) in (2, N), and mass-critical dilation exponent identity (N + 2b)*(q_flat - 2) = 4*(1 + a - b).

- Verified 3 exact-Q weighted-NLS suites confirming CKN subcritical/critical exponent ordering, Bessel dimension window 2 < N/(a+1) < N, and critical dilation balance
- Formalized 20 Init-only Lean 4.36.0 theorems including bessel_effective_dim_gt_two, mass_subcritical_above_two, and sobolev_ckn_denom_pos (ALL_ZERO_BAD)
