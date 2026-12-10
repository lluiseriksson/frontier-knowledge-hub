# Upper bound on the protected zero-mode degeneracy in chirally stacked multilayer graphene (`arXiv:2612.08403`)

- **Cycle:** `#3329` | **Contrib:** `#25914` | **Sweep:** `#28900`
- **Opportunity ID:** `OPP-2026-12-10-28805`
- **Domain:** `Mesoscale & Nanoscale Physics / Mathematical Physics (cond-mat.mes-hall; math-ph)`
- **Python Verifier (`-W error`):** [`verify_chiral_graphene_zero_mode_cap.py`](./verify_chiral_graphene_zero_mode_cap.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=512a096fb85c1f930aa716244b2765d5766b3160d9e76783c29ff18e6ec058c0`
- **Lean 4.36.0 Module:** [`ChiralGrapheneZeroModeCap.lean`](./ChiralGrapheneZeroModeCap.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact chiral graphene zero-mode degeneracy D_k = k*N - k*(k-1)/2 <= N*(N+1)/2 across N=1..9 with residual (N-k)(N-k+1)/2 (cota_modos_cero2), 2D Weyl-Dirac anticommutation H^2 = 25 I_2 (eq:H1), and discrete magnetic Peierls flux conservation -1/4 (eq:mag).

- Verified 3 exact-Q condensed-matter suites confirming triangular degeneracy cap residual across N=1..9, Dirac anticommutation 25*I_2, and Peierls flux -1/4
- Formalized 20 Init-only Lean 4.36.0 theorems including chiral_zero_mode_triangular_cap, zero_mode_cap_residual, and vector_potential_gauge_shift (ALL_ZERO_BAD)
